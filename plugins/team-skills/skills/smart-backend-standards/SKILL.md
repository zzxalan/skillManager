---
name: smart-backend-standards
description: "Smart 插件 Java 后端开发与审查，包括分页、宿主注入、资源权限、Flyway 和 Extract 扩展。"
---

# Smart 后端

先查当前插件与所依赖的 smart-core 版本。宿主 Bean 用 @Autowired 配合 @AutowiredType(AutowiredType.Type.MAIN)，插件本地 Bean 按本地方式注入。跨插件走正式契约，@Caller 参数非 null。仅归属插件写表和迁移。当前时间、日期、时区及偏移统一走 TimeManager。

Controller 使用相对路径。新增或变更鉴权同时核对 resources.json 的 api_path，绑定本插件 GET/POST 的宿主完整路径，禁止绑定公共接口。MyBatis-Flex Model.update() 不自动加主键条件，回写仅更新允许字段并显式限定唯一记录。

按改动选读，分页只需前两项，权限变化再加第三项。

- 响应、分页契约 → references/backend-api-response.md
- 查询、回写、分表与 Flyway → references/backend-data-access.md
- 应用、角色、权限或系统配置 → references/backend-plugin-resource-configuration.md
- 跨域、组织、事件或注入疑难 → references/architecture-boundary.md
- 模块落点 → references/backend-module-structure.md
- 扩展点 → references/backend-extract-extension.md
- 节点树 → references/backend-node-service.md
- 消息投递 → references/backend-message-feature.md
- Quartz → references/backend-scheduler.md
- 联调或打包 → references/integration-build-packaging.md
- 风格争议 → references/coding-style.md
- 专项审查 → references/review-checklist.md

遵循相邻格式并补中文职责说明。区分本地测试与实际插件装载结果。
