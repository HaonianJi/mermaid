# Mermaid Diagram Generator

自动从技术描述（captions）生成Mermaid图表并渲染为PNG图片。

## 功能

1. 读取 `caption.json` 中的技术描述
2. 使用 GPT-5 和 Claude-4.5-Sonnet 生成 Mermaid 图表代码
3. 使用 Playwright + Mermaid.js 渲染图表为PNG图片
4. 按照PDF名称自动命名文件（pdf名称.png, pdf名称_02.png 等）

## 安装

### 1. 安装Python依赖

```bash
pip install -r requirements.txt
```

### 2. 安装Playwright浏览器

```bash
python -m playwright install chromium
```

## 使用方法

### 完整流程（推荐）

运行主脚本，自动完成生成和渲染：

```bash
python run_pipeline.py
```

### 分步执行

#### 步骤1：生成Mermaid代码

```bash
python generate_mermaid.py
```

这将：
- 读取 `caption.json`
- 调用 GPT-5 和 Claude API 生成 Mermaid 代码
- 保存到 `output/gpt5/` 和 `output/claude/` 目录

#### 步骤2：渲染为图片

```bash
python render_mermaid.py
```

这将：
- 读取生成的 `.mmd` 文件
- 使用 Playwright 渲染为 PNG 图片
- 保存到 `output/images_gpt5/` 和 `output/images_claude/` 目录

## 输出结构

```
output/
├── gpt5/                    # GPT-5生成的Mermaid代码
│   ├── 2005.08100.mmd
│   ├── 2005.08100_02.mmd
│   └── ...
├── claude/                  # Claude生成的Mermaid代码
│   ├── 2005.08100.mmd
│   ├── 2005.08100_02.mmd
│   └── ...
├── images_gpt5/            # GPT-5渲染的图片
│   ├── 2005.08100.png
│   ├── 2005.08100_02.png
│   └── ...
└── images_claude/          # Claude渲染的图片
    ├── 2005.08100.png
    ├── 2005.08100_02.png
    └── ...
```

## API配置

确保以下API服务正在运行：

- **GPT-5**: `http://127.0.0.1:9995/v1`
- **Claude-4.5-Sonnet**: `http://localhost:9950/v1`

API密钥配置在 `generate_mermaid.py` 中。

## 注意事项

- 渲染过程可能需要一些时间，取决于图表的复杂度
- 如果某个图表渲染失败，脚本会继续处理其他图表
- 生成的图片背景为白色，适合用于文档和演示
