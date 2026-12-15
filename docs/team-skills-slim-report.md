# Team Skills 0.1.16 发行说明与离线验证

本版基于 0.1.15（8d61803），保留 8 个技能，精简默认读取内容，修复建项模板复制缓存及上传认证配置。下线的三个技能见下文。使用市场安装的团队成员可刷新并重装插件，单独复制的技能不会自动更新。

## 数量与成本

| 项目 | 旧 B | 新 B | 估算 token 旧 → 新 | 降幅 |
| --- | ---: | ---: | ---: | ---: |
| 元数据 | 3356 | 1295 | 1119 → 432 | 61.4% |
| 正文 | 35327 | 9553 | 11776 → 3184 | 73.0% |
| 参考资料 | 171545 | 56085 | 57182 → 18695 | 67.3% |
| 全文 | 210228 | 66933 | 70076 → 22311 | 68.2% |
| 前端列表 | 21652 | 2683 | 7217 → 894 | 87.6% |
| 后端分页 | 38563 | 3843 | 12854 → 1281 | 90.0% |
| 客户全栈 | 92319 | 11938 | 30773 → 3979 | 87.1% |

按文件 UTF-8 字节实测。元数据含两行分隔符和换行，正文为其余字节。新旧两侧均限定为当前 8 个入口和两个兼容目录，排除下线内容。引用统计基线 31 份及新增的发行说明、开发更新两份，含地图、历史、两份分发副本，不去重。脚本和模板两版都不计。按 3 B/token 四舍五入估算，全文约省 47,765 token。场景按选读文件整篇求和，未测模型真实上下文、命中率或延迟。

- 前端现读入口及表格专题，后端读入口及响应、数据访问。旧版两者各多架构、编码风格与审查。新增权限映射等任务另读对应专题。
- 客户全栈加客户入口、契约、验证矩阵与联调打包。旧版联调打包两端各读，新版只读一次。按同一范围假设仓库、会话已知。

## 下线与历史记录

移除 smart-docs、smart-testcase-to-playwright 和 team-skill-iteration 三个目录的 23 个专用文件，包括入口、分发配置、专题与测试工程模板。客户定制去除外部文档技能依赖，插件默认提示去除复盘选项。没有向其他技能转移流程。

- 用例转 Playwright 登录、重写交付文档两个场景已下线，不计入节省量或降幅。团队迭代没有单独的场景统计。
- 历史上文档技能在 2026-07-15 完成四项 P1 评审，涉及场景验证点、结构化列表、页面结构和功能依赖，原记录注明校验与静态回放通过。历史细节可查基线提交。建项和后端的独立历史记录仍随包保留。

## 文件与取舍

1. 保留 8 个 SKILL.md，建项保持显式调用。提示词只改写，平台仅查平台事实和执行获准操作，保留预览、确认、回读。README.md 和 docs/skill-management.md 同步本地操作边界。
2. 精简保留范围内的 31 份原参考资料，保留 Smart 特有的注入、TimeManager、数据更新、权限、主题和双入口。客户接管以原鉴权和目标字段为界，去掉缺失的工作流依赖。热修、FFPP 与兼容性留在项目管理入口，发行说明、仅重启分别拆出。历史记录压缩保留来源、日期与结论。
3. 前后端 coding-style、integration-build-packaging 和 get-smart-core-token.sh 以后端为维护源。修改后运行 python3 scripts/sync-standards.py --write 生成前端实体副本。保留单装路径，避免依赖插件外目录。保留可独立使用的 Python 登录脚本。默认隐藏令牌衍生 URL 和 cookie，重置时拒绝临时令牌。显式明文模式和旧 shell 标准输出仍须保护。
4. 建项脚本剪枝缓存、构建输出和符号链接，阻止目标覆盖模板。上传只在发布任务读取 SMART_UPLOAD_NETRC 私有文件。原仓库地址和依赖版本未迁移，实际上传前仍需核实内网 HTTP 传输安全。本次未验证上传。
5. smart-info/scripts/check-project-map.py 依赖地图，smart-cicd 的下载入口动态加载部署脚本。未发现需要删除的证据，原路径保留，外部调用方无法穷举。validate-skills.py 按 8 个真实入口计数并支持中文描述。兼容目录由独立回归检查。

## 可复现检查

在仓库根目录运行以下命令。统计需要本地存在基线提交。会议回放依赖本机会议前端已安装 TypeScript。

```sh
python3 scripts/validate-skills.py
python3 scripts/sync-standards.py
python3 scripts/test-team-skills.py -v
python3 scripts/measure-skills.py
node scripts/replay-meeting.cjs ~/code/outbook/smart/smart-meeting-mixed
git diff --check
```

均通过。6 组 Python 回归覆盖三份清单、单目录复制、故意缺失引用、显式策略与描述正反关键词、关键约束、地图匹配与错配、建项确认和缓存、模拟登录成功与重置拒绝。会议回放提取真实 loadData，模拟接口验证 keyword、翻页、清空、零总数、失败和请求次数，检查真实权限路径。未运行 UI 或数据库查询。

## 初轮隔离构建和场景回放（历史结果）

以下为本机复验步骤，所有临时目录建在工作区内。Gradle 8.8 使用本机已有发行版，GRADLE_USER_HOME 指向临时目录并复制缓存 modules-2，命令均带 --offline --no-daemon。未执行远端更新或发布任务。

- 在临时目录生成 sample-app，参数为 --plugin-name sample-app --display-name 示例 --base-version 5.1.1005 --output-dir "$tmp" --yes。frontend 运行 pnpm install --offline --frozen-lockfile --ignore-scripts 和 pnpm build 通过，有分块体积提示。backend 原打包器 2.1.8 及 plugin 2.2.5 缺离线 JAR。只在生成副本 gradle/libs.versions.toml 换用会议工程的打包器 2.3.1，gradle build 与 gradle 正式环境打包 通过。jar tf 核实 PluginApplication.class、resources.json、web/index.html、web/h5/h5.html。未证明原锁定组合可离线构建。
- 复制 smart-znmzdx-mixed/backend 下 src、gradle、settings.gradle 和 build.gradle 到临时目录。原 core 5.0.1000 缺 plugin 2.2.10 缓存，仅副本改为 5.1.1005。将 scripts/fixtures/LocalLifecycleTest.java 放入副本 src/test/java/com/outbook/smart/znmzdx/config/，执行 gradle --offline --no-daemon test --tests '*AppListInterceptorRegisterTest' --tests '*ZnmzdxAppServiceTest' --tests '*LocalLifecycleTest'。原有 5 例加 1 例通过，覆盖 PC 不变、仅目标 H5 路径替换、空响应、双渠道转发、伪造头和两轮启停。真实注册器与转发逻辑参与，宿主注销用清空模拟列表代替。
- 已下线的 Playwright 模板曾在初轮验证，原依赖离线不齐。仅临时副本用 @playwright/test 1.62.0、@types/node 22.19.21、TypeScript 5.7.3，省略缺缓存的 dotenv。pnpm install --offline --ignore-scripts 与 pnpm typecheck 通过。单编 helpers/smart-auth.ts 后模拟 code=0 成功、重置和非零码拒绝通过。未运行真实测试工程、浏览器、报告产出和原版依赖组合。

未新增代理或做独立盲测。触发、联读、权限和主题检查包含静态断言，无法证明真实代理选择、生产宿主卸载、权限缓存、动态换肤或现场登录行为。未在客户端安装。
