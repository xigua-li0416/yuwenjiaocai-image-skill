#!/bin/bash
set -e

echo "======================================"
echo "  语文教材配图生成 Skill 安装脚本"
echo "======================================"

# 检查 Claude Code 是否安装
if ! command -v claude &> /dev/null; then
    echo "❌ 未检测到 Claude Code，请先安装：https://claude.ai/code"
    exit 1
fi

# 检查 Python 是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ 未检测到 Python 3，请先安装 Python 3.8+"
    exit 1
fi

SKILLS_DIR="$HOME/.claude/skills"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 1. 安装 skill 文件
echo ""
echo "📦 安装 skill 文件..."
mkdir -p "$SKILLS_DIR"
cp "$SCRIPT_DIR/yuwenjiaocai-image.md" "$SKILLS_DIR/"
echo "  ✓ skill 文件已安装到 $SKILLS_DIR"

# 2. 安装 Python 依赖
echo ""
echo "🐍 安装 Python 依赖..."
pip3 install -r "$SCRIPT_DIR/requirements.txt" -q
echo "  ✓ Python 依赖安装完成"

# 3. 配置环境变量
echo ""
echo "⚙️  配置环境变量..."
if [ ! -f "$SCRIPT_DIR/.env" ]; then
    cp "$SCRIPT_DIR/.env.example" "$SCRIPT_DIR/.env"
    echo "  ✓ 已创建 .env 文件，请编辑并填入你的 API Key"
else
    echo "  ℹ️  .env 文件已存在，跳过"
fi

# 4. 创建项目目录结构
echo ""
echo "📁 创建项目目录结构..."
mkdir -p "$SCRIPT_DIR/input"
mkdir -p "$SCRIPT_DIR/output"
echo "  ✓ input/ 和 output/ 目录已创建"

echo ""
echo "======================================"
echo "  ✅ 安装完成！"
echo "======================================"
echo ""
echo "下一步："
echo "  1. 编辑 .env 文件，填入你的 API Key"
echo "  2. 在 input/ 文件夹创建课文需求文件"
echo "  3. 在 Claude Code 中输入「生图」开始使用"
echo ""
