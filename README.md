# Skill Manager

这个仓库用于沉淀个人和团队可复用的 AI Agent Skills。当前结构按两种使用方式设计：

- `plugins/team-skills/skills/`：团队共享的正式 skills，作为 Codex / ZCode plugin 分发。
- `templates/skill/`：创建新 skill 时复制的模板。

## 当前分发

[0.1.16 发行说明与验证结果](docs/team-skills-slim-report.md)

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

## 个人使用

把某个 skill 同步或软链到本机的 skills 目录：

```bash
mkdir -p ~/.agents/skills
ln -s /home/zzx/code/skillManager/plugins/team-skills/skills/<skill-name> ~/.agents/skills/<skill-name>
```

如果某个项目专用，可以放到目标项目的 `.agents/skills/<skill-name>/`，跟随项目代码一起版本化。

## 团队分发

`plugins/team-skills/` 同时按 Codex plugin 和 ZCode plugin 结构初始化：

```text
.
├── marketplace.json                      # ZCode marketplace（仓库根目录）
└── plugins/team-skills/
    ├── .codex-plugin/plugin.json         # Codex plugin manifest
    ├── .zcode-plugin/plugin.json         # ZCode plugin manifest
    └── skills/
```

仓库内的 `.agents/plugins/marketplace.json` 是 Codex 侧的 repo-local marketplace 登记。

### 在 ZCode 中安装

ZCode 添加 marketplace 时只探测 `.claude-plugin/marketplace.json` 和仓库根目录的 `marketplace.json`，并按 `.zcode-plugin/plugin.json`（兜底 `.claude-plugin/`、`.codex-plugin/`）读取插件清单。

团队成员任选一种方式：

1. 打开 **Settings → Plugin Management → Discover**，点 **`+`** 添加 marketplace：
   - 本地目录：选择本仓库根目录；
   - 或填入 GitHub 仓库，例如 `zzxalan/skillManager`。
2. 在 Discover 列表找到 `团队技能`（`team-skills@skill-manager`），点 **Get** 安装，默认启用。
3. 在 **Settings → Skills** 或 `/` 菜单确认技能已出现。

更新 skills 后，在 marketplace 上刷新并重装插件即可拿到新版本；发布前记得把 `marketplace.json` 与 `.zcode-plugin/plugin.json`、`.codex-plugin/plugin.json` 的 `version` 保持一致（校验脚本会检查 ZCode 侧的版本一致性）。

## 设计原则

- skill 是流程和专业知识，不是泛泛的提示词合集。
- `SKILL.md` 保持短，详细内容按需拆到 `references/`。
- 脚本必须能独立运行并有清晰错误信息。
- 涉及密钥、生产系统、客户数据的 skill 默认需要人工确认和权限边界。
- 稳定后再共享给团队，避免把一次性经验固化成长期规则。

更多管理建议见 [docs/skill-management.md](docs/skill-management.md)。
