# Soneo项目助手 · 个人云端模板

通过 ChatGPT Sites 在自己的账号中创建私有插件。先在支持 Sites 的 ChatGPT 或 Codex 环境部署，再用同一 ChatGPT 账号在手机上检查插件是否可用。需要创建 Sites 和 MCP 插件的权限。[OpenAI 托管说明](https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites)

## 交给支持 Sites 的助手

将下面这段话发给你自己的 ChatGPT 或 Codex。如果助手无法读取 GitHub，可附上 [模板 ZIP](https://github.com/pmraymond/soneo-plugin/releases/download/sites-v1.1.0/Soneo-Sites-v1.1.0.zip)。

> 请使用 ChatGPT Sites 技能，在我的账号下全新部署仅我可见的「Soneo项目助手 · 个人云端」。从 https://github.com/pmraymond/soneo-plugin/tree/sites-v1.1.0/sites 读取模板，按照 README 的部署步骤操作。只使用 sites 子目录，不要安装桌面 ZIP，不要修改已有站点。请在工具内安全生成并保存独立的站点密钥，不要向我索取或展示密钥。部署后给出插件安装入口，先确认没有授权时无法查询，不要写入数据。

## 部署步骤

1. 核对当前账号可创建带 MCP 的私有 Sites。使用 Sites 工作流注册一个新的仅本人可见的站点。推荐名为「Soneo项目助手」，与同名桌面插件共存时可附加「个人云端」以便区分。不要开启公开访问或添加协作者。
2. 将本目录中的 `worker/`、`scripts/`、`.gitignore`、`hosting.template.json` 复制到全新的站点源码根目录。将模板配置复制为 `.openai/hosting.json`，用 Sites 的 `set-project-id.mjs --project-id <新站点ID>` 写入新 ID。已有项目更新时保留自己的 ID。
3. 仅首次部署时，用密码学安全随机源生成 32 字节、编码为 64 个小写十六进制字符，通过 Sites 的 `update_environment_variables` 将其存到该站点的 `SONEO_SITE_SEED`，必须设置 `is_secret=true`。在工具内部传递，禁止回显、写入文件、提交到仓库或传到聊天中。更新时保留原值。没有安全的密钥配置能力时请停止。
4. 用 Node.js 22 或更新版本运行 `node --test scripts/test.mjs` 和 `node scripts/build.mjs`。通过 Sites 的源码工作流打包并以仅本人可见方式发布，产物为 `dist/server/index.js` 和 `dist/.openai/hosting.json`，无需 npm 依赖。仅用新站点返回的插件 ID 提供连接入口。不得复用其他用户的站点或凭证。
5. 首次安装后，在全新对话仅使用本插件的 `soneo_personal_list_projects`。尚未授权时应收到拒绝。没有插件创建权限、工具不可用或仅限桌面时如实停止，不要另用同名插件完成测试。

## 用 iPhone 或 Mac 配对

1. 在自己的 ChatGPT 账号中打开插件目录，连接刚部署的「Soneo项目助手 · 个人云端」。确认当前对话仅自己可见。
2. 登录 Soneo。iPhone 在「设置」，Mac 在「设置 → 知识库」，进入「ChatGPT 与 Codex 项目文件 → GPT 访问授权」。点「生成配对码」，核对权限，按提示完成身份验证，点「复制配对指令」。
3. 在 ChatGPT 选中自己的个人云端插件，在 5 分钟内粘贴指令并发送。如有工具确认提示，核对插件和操作再允许。成功后说「只查询我的开放项目」。已有项目需先在 Soneo 中开放，插件新建的项目自动开放。确认无误后可导入 Markdown，每次最多 64 KiB。
4. 配对码仅能使用一次，首个使用它的连接会获得授权。请勿将其转发、发到共享对话或交给其他插件。若尚未使用，可在 Soneo 作废或重新生成。重新生成后旧码失效。
5. 授权默认有效 90 天。可在任一设备的「GPT 访问授权」中取消该连接，已保存文件保留。插件已绑定其他账号时需先在原账号取消授权。

## 从 v1.0.0 升级

在原私有站点更新本版本的 `worker/` 与 `scripts/`，保留站点 ID、可见范围和原来的 `SONEO_SITE_SEED`，重新测试并部署。已配对的用户无需再次输入配对码。需要新配对时请先将 Soneo 更新到显示「生成配对码」的版本，重新打开插件并在新对话中连接。

## 数据边界

仅部署你信任且由你独自控制的代码。模板只接收 Sites 提供的登录身份，按站点和调用者派生独立凭证。调用连接工具时仅向澄言发送一次性配对码与派生凭证。验证成功后该凭证才有项目访问权。请求固定发往 `https://api.terava.cn/soneo/`，不会转发原始 ChatGPT 用户 ID 或邮箱。查询会返回开放项目名和 ID，导入会将项目 ID、文件名及正文提交到澄言服务。模板不提供读取文件正文、会议或录音的工具。

不要使用别人发来的配对码，不要向对话发送 Apple 验证码、登录密码或插件密钥。更换站点密钥会使当前部署需要重新配对，但不会在服务端自动撤销旧连接。
