# 茶具精修 Skill 使用说明

## 📦 文件结构

```
teaware-retouch/
├── skill.md                    # Skill主文件
├── config.json.example         # API配置模板
├── config.json                 # 实际的API配置（需要用户填写）
├── README.md                   # 本说明文件
├── prompts/
│   └── 茶具精修V4.md          # 完整的提示工程文件
└── scripts/
    └── gemini_api_client.py   # Gemini API调用脚本
```

## 🚀 快速开始

### 1. 配置 API Key

首次使用前，需要配置 Gemini API Key：

```bash
# 进入skill目录
cd ~/.claude/skills/teaware-retouch

# 复制配置模板
cp config.json.example config.json

# 编辑config.json，填入你的API Key
```

**config.json 内容示例：**
```json
{
  "gemini_api_key": "你的_API_KEY",
  "gemini_analyze_model": "gemini-3-pro-preview",
  "gemini_retouch_model": "gemini-3-pro-image-preview"
}
```

### 2. 安装 Python 依赖

```bash
pip install google-generativeai
```

### 3. 使用 Skill

在 Claude Code 中：

```bash
/teaware-retouch
# 或者
/精修
# 或者
/茶具精修
```

然后提供图片路径，skill会自动执行完整的分析和精修流程。

## 🔧 工作流程

1. **阶段一**：加载提示工程文件（自动）
2. **阶段二**：调用 Gemini 分析图片
3. **阶段三**：展示分析结果，等待用户确认
4. **阶段四**：生成精修指令
5. **阶段五**：调用 Gemini 执行精修
6. **阶段六**：保存结果文件

## 📁 输出文件

所有结果文件保存在原图同目录下：

- `<原图名>_retouched.jpg` - 精修后的图片
- `<原图名>_retouch_prompt.txt` - 使用的精修指令
- `<原图名>_metadata.json` - 处理参数和元数据

## ⚠️ 注意事项

1. **不要将 config.json 提交到版本控制**（已在 .gitignore 中）
2. **确保 API Key 有足够的额度**
3. **首次使用需要安装 Python 依赖**
4. **提示工程文件不要随意修改**，它定义了所有的处理规范

## 🔐 安全性

- ✅ API Key 存储在本地 config.json，不会泄露
- ✅ 所有文件都在用户本地处理
- ✅ 不会上传任何数据到第三方服务器（除了 Gemini API）

## 🐛 故障排除

### API 调用失败
- 检查 config.json 中的 API Key 是否正确
- 检查网络连接
- 检查 API 额度是否用尽

### Python 脚本报错
- 确认已安装 `google-generativeai`：`pip install google-generativeai`
- 检查 Python 版本（建议 3.8+）

### 配置文件不存在
- 复制 config.json.example 为 config.json
- 填写正确的 API Key

## 📝 更新日志

- **2026-02-12**: 初始版本，实现完整的茶具精修工作流
