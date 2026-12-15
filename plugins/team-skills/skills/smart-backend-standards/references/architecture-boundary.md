# 宿主与插件边界

沿实际依赖版本查 smart-core-mixed/backend/src/main/java/com/outbook/smart。先看 PluginApplication 的装载、资源和卸载回调。普通 Spring 测试通过仍需验证插件容器。

- 主程序服务用 @Autowired + @AutowiredType(AutowiredType.Type.MAIN)，勿直接构造器注入。插件 Bean 留在 PLUGIN 上下文。校区、学院、部门通过 OrganizationService 修改基础信息，先有 ob_organization 再按组织 ID 同步 ob_campus，扩展字段才由相应 MAIN Bean 局部补写。
- 跨插件查 @Caller 与 @Supplier 的签名和版本。代理不接收 null，缺省值先约定空集合、DTO 或哨兵。核对提供方未启用、无权限、空结果和超时，禁止跨域改表或新建对方迁移。
- 时间取 component/TimeManager.java 和 config/TimeManagerConfig.java。禁用 LocalDateTime.now()、Instant.now()、System.currentTimeMillis()、ZoneId.systemDefault() 替代宿主时间。测偏移、跨日与时区边界。
- 监听器用 @Service + @Subscribe 由 EventBusManager 管理，发布按语义选 postSync、postAsync、postDelayed。周期任务由 QuartzListener 管理 JobDetail 与 Trigger，已有任务动态补发才用 SchedulerManager。测重新启用不重复注册。
