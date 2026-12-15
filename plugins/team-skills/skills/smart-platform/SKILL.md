---
name: smart-platform
description: "Smart 平台操作，仅用于 smart-cicd MCP 目录归属查询、环境诊断、平台构建、部署或重启。"
---

# Smart 平台

本地编码、离线打包无需平台。平台事实以 smart-cicd MCP 为准。未安装时提示在客户端添加 http://192.168.20.213:3300/api/mcp，X-CICD-Username 和 X-CICD-Password 仅填客户端 headers。连通前暂停平台操作。不得经 MCP 跑任意 shell、SQL 或读凭据。错误脱敏，权限、连接、依赖或制品异常停止后续写入。

- viewer 可用 catalog_list、resolve_plugin、resolve_environment 核对标识、仓库和环境，歧义先确认。inspect_environment、diagnose_environment、service_status 查询环境与日志。
- 采集 collect_environment、构建、部署和重启需 developer 或 admin 且有用户授权。构建先 build_preview，用户确认后 build_start，再 build_status。
- 正式制品先 deploy_preview，展示环境、版本组合和影响，用户确认后将本次 confirmToken 原样私下传给 deploy_start，以 deploy_status 核实。范围变化重新预览。
- 开发更新、本地 JAR 或仅重启才看 references/service-update.md。不要用部署替代重启。
