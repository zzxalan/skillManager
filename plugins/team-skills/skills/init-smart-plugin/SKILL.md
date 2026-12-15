---
name: init-smart-plugin
description: "仅显式调用 $init-smart-plugin 或使用客户端对应的显式技能命令时生成 Smart mixed 插件的 Gradle 与 Vite 工程。"
disable-model-invocation: true
---

# 初始化 Smart 插件

仅当用户显式调用 $init-smart-plugin 或客户端中的同名技能才运行。在本技能目录预览，基座版本优先取目标上下文 backend/gradle/libs.versions.toml 的 outbook-core，缺项再问。

```sh
python3 scripts/init-smart-plugin.py --plugin-name sample-app --display-name 示例 --base-version 5.0.6 --output-dir ./preview --dry-run
```

换成实际输入。展示生成目录、kebab-case ID、中文名、Java 包片段（默认去连字符，可用 --java-package-fragment）、app name（同 ID）和基座版本。资源码用下划线。用户明确确认后才将 --dry-run 换成 --yes。已有目录默认停止，--force 会删除目录，须另获覆盖授权。

仅用 assets/templates/smart-mixed-plugin。维护时对照 smart-meeting-mixed，保留完整依赖、锁文件、路由、主题、认证和 PC/H5 双入口，清除会议业务残留。检查生成路径、入口和资源，验证 frontend 的 pnpm build 与 backend 的 ./gradlew build、web 入包，报告宿主待验。发布另需授权和 SMART_UPLOAD_NETRC 指向私有文件，普通构建无需凭据。
