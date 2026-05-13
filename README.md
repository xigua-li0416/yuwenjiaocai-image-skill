# 语文教材配图生成 Skill

一个用于 Claude Code 的 skill，可以根据语文教材需求文件自动生成课文配图和元素图。


## ✨ 功能特点

- 🎨 **多种风格支持**：手绘涂鸦、真实照片、水墨晕染三种基础风格
- 👶 **年龄适配**：支持小学低/中/高年级不同年龄段的人物风格
- 🎭 **画面氛围**：轻松愉快、温馨治愈、充满好奇等多种氛围选择
- 📝 **交互式配置**：全程使用选择题，减少用户打字
- 🔄 **版本管理**：修改图片时自动生成新版本，不覆盖原图
- 📐 **规范化输出**：严格的 prompt 格式，确保生成质量

## 📋 前置要求

### 1. Claude Code
确保已安装 [Claude Code](https://claude.ai/code)

### 2. 生图 API Key（选择其一或多个）

本 skill 支持多种生图 API，你可以根据需求选择：

| API | 获取方式 | 特点 |
|-----|---------|------|
| **即梦 API** | [火山引擎控制台](https://console.volcengine.com/iam/keymanage) | 字节跳动出品，中文友好 |
| **OpenAI Image** | [OpenAI Platform](https://platform.openai.com/api-keys) | DALL-E 3，质量高 |
| **Gemini API** | [Google AI Studio](https://aistudio.google.com/app/apikey) | Google 出品，免费额度大 |

### 3. Python 环境（用于生图脚本）
- Python 3.8+
- 需要安装的包：
  ```bash
  pip install -r requirements.txt
  ```

## 🚀 安装步骤

### 方法一：手动安装

1. 克隆或下载本仓库
   ```bash
   git clone https://github.com/xigua-li0416/yuwenjiaocai-image-skill.git
   cd yuwenjiaocai-image-skill
   ```

2. 复制 skill 文件到 Claude Code 的 skills 目录
   ```bash
   cp yuwenjiaocai-image.md ~/.claude/skills/
   ```

3. 安装 Python 依赖
   ```bash
   pip install -r requirements.txt
   ```

4. 配置 API Key
   ```bash
   cp .env.example .env
   # 编辑 .env 文件，填入你的 API Key 和选择使用的 API
   ```

### 方法二：一键安装（推荐）

```bash
curl -sSL https://raw.githubusercontent.com/xigua-li0416/yuwenjiaocai-image-skill/main/install.sh | bash
```

## 📁 目录结构

使用前需要在项目根目录创建以下结构：

```
your-project/
├── input/              # 存放生图需求文件
│   └── 示例课文.md
├── output/             # 生成的图片和 prompt
│   └── 示例课文/
│       ├── prompt.md
│       └── 图片.png
├── scripts/            # 生图脚本
│   └── generate.py
└── .env               # API 配置
```

## 🎯 使用方法

### 1. 准备需求文件

在 `input/` 文件夹创建课文需求文件，支持 `.md` 和 `.txt` 格式：

```markdown
# 课文名称：《示例课文》

## 课文分句
1. 第一句话的内容
2. 第二句话的内容
3. 第三句话的内容

## 元素图需求
- 元素1：描述
- 元素2：描述
```

### 2. 触发 skill

在 Claude Code 中输入以下任一命令：
- `生成XX的图`
- `开始生图`
- `生图`

### 3. 按照提示选择风格

skill 会通过选择题询问你：
- **课文配图设定**（4道题）：基础风格、人物年龄、画面感觉、背景处理
- **元素图风格**（2道题）：风格选择、背景处理

### 4. 确认并生成

- skill 会生成 `prompt.md` 文件
- 确认后自动调用 Gemini API 生成图片
- 图片保存在 `output/【课文名称】/` 文件夹

### 5. 修改图片（可选）

如需修改某张图片：
- 直接告诉 Claude 你的修改需求
- skill 会自动生成新版本（_v2、_v3...）
- 原图不会被覆盖

## ⚙️ 配置说明

### 环境变量配置

在项目根目录创建 `.env` 文件：

```env
# 选择使用的生图 API：jimeng / openai / gemini
IMAGE_API=jimeng

# 即梦 API 配置（火山方舟 AK/SK）
# 获取方式：https://console.volcengine.com/iam/keymanage
JIMENG_AK=your_access_key_here
JIMENG_SK=your_secret_key_here

# OpenAI API 配置
OPENAI_API_KEY=your_openai_api_key_here

# Gemini API 配置
GEMINI_API_KEY=your_gemini_api_key_here
```

**说明：**
- `IMAGE_API` 指定使用哪个 API，可选值：`jimeng`、`openai`、`gemini`
- 即梦使用火山方舟的 **AK/SK** 认证（Access Key + Secret Key），不是单个 API key
- 只需要配置你使用的 API 对应的 key，其他可以留空

### prompt.md 格式规范

生成的 prompt.md 必须严格遵守以下格式（生图脚本依赖此格式）：

```markdown
**文件名：** 文件名.png
**Ratio:** 1:1
**Prompt:** [英文 prompt 内容]

---

**文件名：** 另一个文件.png
**Ratio:** 16:9
**Prompt:** [英文 prompt 内容]
```

**注意事项：**
- `**文件名：**` 必须使用中文冒号 `：`
- `**Ratio:**` 和 `**Prompt:**` 必须使用英文冒号 `:`
- 每条记录之间用 `---` 分隔
- Ratio 值只能是 `1:1` 或 `16:9`

## 🎨 风格说明

### 基础风格选项

1. **手绘涂鸦儿童绘本风**
   - 粗黑轮廓线，马克笔风格
   - 水彩笔质感，颜色均匀
   - 画面温馨明亮，平涂上色
   - 白色背景，极简儿童绘本插画
   - 🎯 **适用场景**：适合大部分课文配图，是默认推荐风格

2. **真实照片**
   - 真实摄影风格
   - 🎯 **适用场景**：适合自然科普类课文，如《火烧云》《观潮》等需要真实感的场景

3. **水墨晕染**
   - 粗黑轮廓线
   - 水墨晕染质感，颜色均匀
   - 画面温馨明亮，白色背景
   - 🎯 **适用场景**：适合传统文化类课文，如古诗《春晓》《静夜思》等

### 人物规范

- **现代中国人物**：黑头发，不戴眼镜
- **肤色**：温暖米色（warm beige skin tone）
- **服饰**：现代新颖，平涂上色
- **眼睛**：小巧的椭圆形或圆形轮廓，白色眼白+黑色瞳孔（禁止纯黑点眼睛）
- **动作**：有趣好玩

### 物体规范

当画面主要是物体时：
- 给物体加生动的圆圈眼睛或线条表情
- 不添加四肢

## 📝 示例

### 输入示例（input/春晓.md）

```markdown
# 课文名称：《春晓》

## 课文分句
1. 春眠不觉晓，处处闻啼鸟
2. 夜来风雨声，花落知多少

## 元素图需求
- 小鸟：一只可爱的小鸟
- 落花：飘落的花瓣
```

### 输出示例（output/春晓/prompt.md）

```markdown
**文件名：** 春眠.png
**Ratio:** 16:9
**Prompt:** A child sleeping peacefully in bed in the early morning, warm beige skin tone, black hair, modern clothing with colored flat fill, small oval eyes with white sclera and black pupil in center. Birds chirping outside the window. Hand-drawn doodle children's book style with thick black outlines, marker style, watercolor texture, warm and bright atmosphere, flat coloring, white background, minimalist children's book illustration. No text in the image.

---

**文件名：** 小鸟.png
**Ratio:** 1:1
**Prompt:** A cute bird with lively circle eyes and smiling line expression, no limbs added. Hand-drawn doodle children's book style with thick black outlines, marker style, watercolor texture, colored flat fill, white background. No text in the image.
```

## ❓ 常见问题

### Q1: 如何选择使用哪个生图 API？
在 `.env` 文件中设置 `IMAGE_API` 参数：
- `IMAGE_API=jimeng` - 使用即梦 API
- `IMAGE_API=openai` - 使用 OpenAI Image API
- `IMAGE_API=gemini` - 使用 Gemini API

### Q2: 各个 API 有什么区别？
| API | 优点 | 缺点 | 适用场景 |
|-----|------|------|---------|
| 即梦 | 中文友好，速度快 | 需要火山引擎账号（AK/SK） | 中文内容生成 |
| OpenAI | 质量高，DALL-E 3 | 价格较贵 | 高质量需求 |
| Gemini | 免费额度大 | 可能需要科学上网 | 预算有限 |

### Q3: 生图失败怎么办？
检查以下几点：
- API key 是否正确配置
- `IMAGE_API` 参数是否设置正确
- 网络连接是否正常（部分 API 需要科学上网）
- prompt.md 格式是否符合规范
- API 配额是否用完

### Q4: 可以修改生成的图片吗？
可以。直接告诉 Claude 你的修改需求，skill 会自动生成新版本（_v2、_v3...），原图不会被覆盖。

### Q5: 支持哪些图片比例？
- 课文配图：16:9
- 元素图：根据内容决定，可以是 16:9 或 1:1

### Q6: 为什么眼睛规定这么严格？
为了确保生成的人物形象符合儿童绘本风格，避免出现不自然的纯黑点眼睛或过大的眼睛。

### Q7: 可以自定义风格吗？
目前提供三种基础风格。如需自定义，可以在生成 prompt.md 后手动修改 prompt 内容。

### Q8: 可以同时配置多个 API 吗？
可以。你可以在 `.env` 中配置多个 API key，然后通过修改 `IMAGE_API` 参数随时切换使用哪个 API。

## 🔧 技术细节

### 生图脚本工作原理

1. 读取 `.env` 配置，确定使用哪个 API
2. 读取 `output/【课文名称】/prompt.md`
3. 使用正则表达式解析每条记录
4. 根据配置调用对应的 API（即梦/OpenAI/Gemini）
5. 保存图片到同一文件夹

### 统一脚本架构

```python
# scripts/generate.py 的核心结构
class ImageGenerator:
    def __init__(self, api_type):
        self.api_type = api_type
        self.client = self._init_client()

    def _init_client(self):
        """根据 api_type 初始化对应的客户端"""
        if self.api_type == 'jimeng':
            return JimengClient()
        elif self.api_type == 'openai':
            return OpenAIClient()
        elif self.api_type == 'gemini':
            return GeminiClient()

    def generate(self, prompt, ratio):
        """统一的生图接口"""
        return self.client.generate_image(prompt, ratio)
```

### Prompt 格式解析

脚本使用以下正则表达式解析 prompt.md：
```python
pattern = r'\*\*文件名：\*\* (.+?\.png)\n\*\*Ratio:\*\* (1:1|16:9)\n\*\*Prompt:\*\* (.+?)(?=\n---|$)'
```

因此 prompt.md 的格式必须严格遵守规范，否则脚本无法正确解析。

### API 适配器

每个 API 都有对应的适配器类，负责：
- API 认证
- 参数转换（将统一的 ratio 转换为各 API 的格式）
- 错误处理
- 返回统一格式的图片数据

## 🤝 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

### 贡献方向

- 新增风格选项
- 优化 prompt 模板
- 改进生图脚本性能
- 完善文档和示例
- 修复 bug

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

- [Claude Code](https://claude.ai/code) - AI 驱动的开发工具
- [Google Gemini](https://ai.google.dev/) - 图片生成 API
- 所有贡献者

## 📮 联系方式

如有问题或建议，请：
- 提交 [Issue](https://github.com/xigua-li0416/yuwenjiaocai-image-skill/issues)
- 发起 [Discussion](https://github.com/xigua-li0416/yuwenjiaocai-image-skill/discussions)

## 🔗 相关链接

- [Claude Code 文档](https://docs.claude.ai/code)
- [Gemini API 文档](https://ai.google.dev/docs)
- [Skill 开发指南](https://docs.claude.ai/code/skills)

---

**⭐ 如果这个项目对你有帮助，请给个 Star！**
