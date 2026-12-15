# 开发更新与仅重启

先 resolve_environment，再 inspect_environment 核对服务器、服务名、应用和插件目录、现有包。缺信息停止文件操作。service_status 留基线。

- 已上传只重启，跳过构建与传输。指定本地 JAR 则核归属后直接使用。
- 需新包时核对插件、分支，在 frontend 安装缺失依赖并 pnpm build，再在 backend 执行 ./gradlew clean 正式环境打包。检查最终 JAR 和 web 资源，任一步失败即停。
- 仅在获准范围内用已有安全 SSH/SCP 配置传输。基座放应用目录，插件放插件目录。开发环境按约定只替换匹配旧包，不默认备份。传输失败不重启。

已授权更新包含必要重启。service_restart 只传 environmentId，无需部署令牌，不改目标组合。缺工具先刷新客户端并核对服务版本。statusError、超时或断线先查状态，勿重复重启。有限轮询 service_status，collect_environment 回读版本并验证应用访问。同版替换核对文件或功能。restartExecuted 和 active 都不能单独证明生效。分别报告上传、重启、健康和未确认项。
