# Skill Manager

这个仓库用于沉淀个人和团队可复用的 AI Agent Skills。当前结构按两种使用方式设计：

- `plugins/team-skills/skills/`：团队共享的正式 skills，供 Codex、ZCode、Claude Code 和 OpenCode 共用。
- `templates/skill/`：创建新 skill 时复制的模板。

## 当前分发

当前版本见 [team-skills 清单](plugins/team-skills/plugin.json)。[0.1.16 历史发行说明与验证结果](docs/team-skills-slim-report.md)

团队插件提供 8 个入口。单独安装时按下列目录名选择。

- 工程与开发用 `init-smart-plugin`、`smart-frontend-standards`、`smart-backend-standards`。
- 客户定制和版本规划用 `smart-customer-customization`、`smart-project-management`。
- 平台操作和联调登录用 `smart-platform`、`smart-token-login`。
- 提示词改写用 `prompt-optimizer`。

`smart-info` 和 `smart-cicd` 保留兼容资料与脚本，不注册为技能。

## 推荐流程

1. 先把高频、步骤稳定、反复需要解释给 AI 的流程写成候选 skill。
2. 在 `templates/skill/` 的基础上创建目录，放到 `plugins/team-skills/skills/<skill-name>/`。
3. 写清 `SKILL.md` 的 `name` 和 `description`，这是 agent 判断是否加载 skill 的入口。
4. 复杂资料放 `references/`，可重复执行的逻辑放 `scripts/`，模板和素材放 `assets/`。
5. 执行校验：

```bash
python3 scripts/validate-skills.py
```

## smart-cicd MCP 配置

`team-skills` 不会自动安装 smart-cicd MCP。识别到 MCP 未安装时，请先在所用客户端手动添加，再执行依赖平台的操作。本地编码、文档和离线验证无需 MCP：

- MCP 地址固定为 `http://192.168.20.213:3300/api/mcp`。
- 在请求 headers 中填写 `X-CICD-Username`（账号）和 `X-CICD-Password`（密码）。
- 账号密码仅保存在客户端的 headers 配置中，不要写入仓库、命令或聊天内容。

安装后先验证 MCP 可连通；未完成安装和验证前，暂停依赖平台的操作。

## 团队安装

每个客户端选择一种安装方式，避免同时配置同名的个人技能。前三个客户端使用同一个 Git 市场和插件名 `team-skills@skill-manager`。

### Codex

```bash
codex plugin marketplace add https://github.com/zzxalan/skillManager.git
codex plugin add team-skills@skill-manager
```

### ZCode

```bash
zcode plugins marketplace add https://github.com/zzxalan/skillManager.git
zcode plugins install team-skills@skill-manager
zcode skills list
```

也可在插件市场选择「添加插件市场」，输入 `zzxalan/skillManager` 后安装 `team-skills`。

### Claude Code

```bash
claude plugin marketplace add https://github.com/zzxalan/skillManager.git
claude plugin install team-skills@skill-manager
claude plugin list
```

### OpenCode 2.x

使用 OpenCode 2.4.5 的 Git 插件入口，跟踪 main 分支。

```bash
opencode plugin add 'git+https://github.com/zzxalan/skillManager.git#main'
opencode plugin list
```

已有仓库的用户也可在 `~/.config/opencode/opencode.json` 的 `skills` 数组中加入 `/你的绝对路径/skillManager/plugins/team-skills/skills`，无需再安装 Git 插件。

### 使用与更新

安装后新开会话，试用「请用 prompt-optimizer 优化提示词『写一个分页接口』，只输出提示词」。Claude Code 可输入 `/team-skills:prompt-optimizer 写一个分页接口`。OpenCode 使用不带插件前缀的技能 ID。初始化工程需要显式调用 `init-smart-plugin` 并确认预览。

从 0.1.16 升级时，原有 Git 市场名称和插件标识不变。先刷新市场并更新插件。如果之前绑定的是旧版市场 JSON 文件，请改为添加仓库地址。OpenCode 可用 `opencode plugin update` 更新跟踪分支的插件。

## 维护分发文件

版本、作者、说明和 Codex 展示信息统一在 [插件根清单](plugins/team-skills/plugin.json) 中维护。发布时修改一次版本并执行以下命令，将生成的三个 JSON 文件一并提交。

```bash
python3 scripts/sync-manifests.py
python3 scripts/validate-skills.py
python3 scripts/test-team-skills.py
```

## 设计原则

- skill 是流程和专业知识，不是泛泛的提示词合集。
- `SKILL.md` 保持短，详细内容按需拆到 `references/`。
- 脚本必须能独立运行并有清晰错误信息。
- 涉及密钥、生产系统、客户数据的 skill 默认需要人工确认和权限边界。
- 稳定后再共享给团队，避免把一次性经验固化成长期规则。

更多管理建议见 [docs/skill-management.md](docs/skill-management.md)。
