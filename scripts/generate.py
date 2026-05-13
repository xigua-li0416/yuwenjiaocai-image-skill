#!/usr/bin/env python3
"""
统一生图脚本 - 支持即梦、OpenAI、Gemini 三种 API
用法：python scripts/generate.py <课文名称>
"""

import os
import re
import sys
import base64
import requests
from pathlib import Path
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# OpenAI 图片尺寸映射
OPENAI_SIZE_MAP = {
    "1:1": "1024x1024",
    "16:9": "1792x1024"
}


def parse_prompt_file(prompt_path):
    """解析 prompt.md 文件，返回图片生成任务列表"""
    with open(prompt_path, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = (
        r'\*\*文件名：\*\* (.+?\.png)\n'
        r'\*\*Ratio:\*\* (1:1|16:9)\n'
        r'\*\*Prompt:\*\* (.+?)(?=\n---|\Z)'
    )
    matches = re.findall(pattern, content, re.DOTALL)

    tasks = []
    for filename, ratio, prompt in matches:
        tasks.append({
            "filename": filename.strip(),
            "ratio": ratio.strip(),
            "prompt": prompt.strip()
        })
    return tasks


def generate_with_jimeng(prompt, ratio, output_path):
    """使用即梦 Seedream API 生成图片（火山方舟）"""
    from volcengine.visual.VisualService import VisualService

    ak = os.getenv("JIMENG_AK")
    sk = os.getenv("JIMENG_SK")
    if not ak or not sk:
        raise ValueError("未配置 JIMENG_AK 或 JIMENG_SK")

    size_map = {
        "1:1": (2048, 2048),
        "16:9": (2560, 1440)
    }
    width, height = size_map[ratio]

    visual_service = VisualService()
    visual_service.set_ak(ak)
    visual_service.set_sk(sk)

    form = {
        "req_key": "jimeng_t2i_v40",
        "prompt": prompt,
        "width": width,
        "height": height,
        "force_single": True,
        "return_url": True
    }

    resp = visual_service.cv_process(form)

    if resp.get("code") != 10000:
        raise RuntimeError(f"即梦 API 错误：{resp.get('message')}（request_id: {resp.get('request_id')}）")

    image_url = resp["data"]["image_urls"][0]
    img_response = requests.get(image_url)
    img_response.raise_for_status()
    with open(output_path, "wb") as f:
        f.write(img_response.content)


def generate_with_openai(prompt, ratio, output_path):
    """使用 OpenAI DALL-E 3 生成图片"""
    from openai import OpenAI

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("未配置 OPENAI_API_KEY")

    client = OpenAI(api_key=api_key)
    response = client.images.generate(
        model="gpt-image-2",
        prompt=prompt,
        size=OPENAI_SIZE_MAP[ratio],
        quality="standard",
        n=1
    )

    img_response = requests.get(response.data[0].url)
    img_response.raise_for_status()
    with open(output_path, "wb") as f:
        f.write(img_response.content)


def generate_with_gemini(prompt, ratio, output_path):
    """使用 Gemini API 生成图片"""
    import google.generativeai as genai

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("未配置 GEMINI_API_KEY")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-3.1-flash-image-preview")

    response = model.generate_content(
        prompt,
        generation_config={"response_modalities": ["image"]}
    )

    for part in response.candidates[0].content.parts:
        if part.inline_data:
            image_data = base64.b64decode(part.inline_data.data)
            with open(output_path, "wb") as f:
                f.write(image_data)
            return

    raise RuntimeError("Gemini 未返回图片数据")


GENERATORS = {
    "jimeng": generate_with_jimeng,
    "openai": generate_with_openai,
    "gemini": generate_with_gemini
}


def main():
    if len(sys.argv) < 2:
        print("用法：python scripts/generate.py <课文名称>")
        sys.exit(1)

    lesson_name = sys.argv[1]
    api_type = os.getenv("IMAGE_API", "jimeng").lower()

    if api_type not in GENERATORS:
        print(f"不支持的 API 类型：{api_type}，可选值：jimeng / openai / gemini")
        sys.exit(1)

    prompt_path = Path(f"output/{lesson_name}/prompt.md")
    if not prompt_path.exists():
        print(f"找不到 prompt 文件：{prompt_path}")
        sys.exit(1)

    tasks = parse_prompt_file(prompt_path)
    if not tasks:
        print("未解析到任何图片任务，请检查 prompt.md 格式")
        sys.exit(1)

    output_dir = Path(f"output/{lesson_name}")
    generate_fn = GENERATORS[api_type]
    print(f"使用 {api_type} API，共 {len(tasks)} 张图片")

    for i, task in enumerate(tasks, 1):
        output_path = output_dir / task["filename"]
        print(f"[{i}/{len(tasks)}] 生成：{task['filename']} ({task['ratio']})")
        try:
            generate_fn(task["prompt"], task["ratio"], output_path)
            print(f"  ✓ 已保存：{output_path}")
        except Exception as e:
            print(f"  ✗ 失败：{e}")

    print("\n完成！")


if __name__ == "__main__":
    main()
