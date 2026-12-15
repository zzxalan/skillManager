# Smart 联调与打包

## 查接口

默认核对开发服务器上已更新的插件，从 backend/build.gradle 的 outbookPackager.remoteUrl 及实际覆盖值确认目标。对比前端代理与登录源，端口不同不能假定 token 通用。目标不清先澄清。用户指定本地或开发服务器不可达才排查本地，说明切换原因。

Controller 只写插件相对路径，宿主挂载 /api/{pluginId}，核对 GET/POST 和 resources.json 权限。仅在已授权测试环境使用同源登录态。无会话时由安全环境提供 SMART_CORE_USERNAME、SMART_CORE_PASSWORD，捕获技能内 scripts/get-smart-core-token.sh <base-url> 的标准输出到内存，禁止回显、调试日志或写入文件。用 token 请求头或 cookie。验证实际响应、权限拒绝与数据范围，重置或认证异常即停。

## 查制品

- 核对 PluginApplication、app.json（若有）和资源注册。共享库经 mavenLocal 引入时先在获准本地仓库发布对应版本。
- frontend 执行 pnpm build，检查 PC 和 H5 入口、base 与静态资源。对照 backend 的 processResources，确认 dist → web。backend 按项目任务 ./gradlew clean 正式环境打包，用 jar tf 检查最终 JAR 内关键类、资源声明、图标和两端 HTML/JS，任一步失败停止。
- Groovy 依赖核对 runtimeClasspath、BOOT-INF/lib 和 META-INF/RESOURCES.CONF。BeanDefinitionLoader 启动报 GroovyObject 时检查上下文加载器与插件加载器可见性，避免半可见探测，勿改作普通资源。
- 联调不自动授权远端更新。平台操作按 smart-platform 预览和确认。仅明确授权指定开发服务器热更且确认 remoteUrl 时才用 ./gradlew clean 远程更新插件，勿叠加另一套部署。回读版本、服务与业务效果，地址、凭据及日志脱敏。
