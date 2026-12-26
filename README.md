<img src="plugins/soneo-projects/assets/logo.png" alt="澄言" width="88" height="88">

# 澄言项目助手 · Soneo

在 ChatGPT 桌面端或 Codex 里查询已开放的澄言项目、新建项目、导入 Markdown。打开 iPhone 或 Mac 上的澄言即可接收文件。

[下载完整插件](https://github.com/pmraymond/soneo-plugin/releases/download/v1.1.2/Soneo-ChatGPT-v1.1.2.zip) · [查看 Skill](plugins/soneo-projects/skills/import-markdown/SKILL.md) · [发行包与校验值](https://github.com/pmraymond/soneo-plugin/releases/latest)

> **使用前请确认客户端支持插件和远程 MCP。** 如果 ChatGPT 提示「仅桌面应用可用」，请在桌面应用完成连接。手机端澄言可以收件，手机端 ChatGPT 能否调用工具以插件详情页为准。

## 安装完整插件

### ChatGPT 个人插件

1. 下载 Release 中的 `Soneo-ChatGPT-v1.1.2.zip`，保留压缩包。GitHub 的 Source code 压缩包包含整个仓库，不能作为插件上传。
2. 前往 [ChatGPT 网页版插件页](https://chatgpt.com/plugins)，选择「添加 → 上传插件压缩包」。确认显示「澄言项目助手」。入口取决于账号和工作区权限。
3. 在支持该插件的客户端完成安装，按下方步骤授权。网页上传本身不会赋予文件访问权。

### Codex

在支持插件市场的 Codex CLI 中执行以下命令。安装后打开新会话。

```sh
codex plugin marketplace add pmraymond/soneo-plugin --ref v1.1.2
codex plugin add soneo-projects@soneo-plugins
codex plugin list --marketplace soneo-plugins
```

### 仅安装 Skill

已有澄言 MCP 连接时，可让 Codex 的 Skill Installer 安装 [import-markdown](https://github.com/pmraymond/soneo-plugin/tree/v1.1.2/plugins/soneo-projects/skills/import-markdown)。也可下载 [独立 Skill 压缩包](https://github.com/pmraymond/soneo-plugin/releases/download/v1.1.2/Soneo-Skill-v1.1.2.zip)，将文件解压到个人技能目录下的 `import-markdown/`。完整插件已包含同一份 Skill，无需重复安装。

独立 Skill 提供操作指引。实际查询和导入需要 [MCP 连接](plugins/soneo-projects/mcp.json) 和个人授权。

## 连接自己的澄言账号

- 使用带有「GPT 访问授权」的澄言版本。先登录澄言，再进入 iPhone「设置」或 Mac「设置 → 知识库」中的「ChatGPT 与 Codex 项目文件 → GPT 访问授权」。
- 用 Apple 验证当前账号，点击「生成桌面插件密钥」并确认。密钥只复制到该插件的 API Key 安全输入框。不要发送给聊天助手、贴到项目文件或提交到 GitHub。如果没有凭证输入框，先停止并检查客户端支持情况。
- 本包直连 `https://api.terava.cn/soneo/mcp`，每人使用自己的密钥，有效期 30 天。此版本不使用配对码。任一设备可在授权页取消该连接，已导入的文件会保留。
- 使用已有项目时先在澄言点「开放项目」。通过插件新建的项目自动开放。授权允许查询开放项目名称和 ID、新建项目、导入 Markdown，不提供读取文件正文、会议或录音的工具。
- 澄言文件服务会保存已开放项目的名称、ID 及主动导入的 Markdown。每份文件最大 2,000,000 字节。避免提交无权分享的内容。

## 试用

先查询，确认项目列表属于自己的账号。可在新对话里依次尝试以下请求。

> 列出我在澄言中开放的项目，只查询，不写入。

> 在澄言新建一个叫「读书会」的项目。

> 把刚才的讨论整理成读书笔记.md，导入澄言的「读书会」项目。

服务端返回文件 ID 后，切回澄言查看目标项目。未收件时可在设置里点「立即同步」。同名同内容的重试会返回原文件，内容不同请换名保存。

## 本地打包

运行 `python3 tools/package.py`，产物位于 `dist/`。插件 ZIP 仅含清单、MCP 配置、图标和 Skill。可在下载目录用 `shasum -a 256 -c SHA256SUMS` 校验两个 ZIP。

[ChatGPT 插件说明](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Codex 插件市场](https://developers.openai.com/plugins/build/plugins)
