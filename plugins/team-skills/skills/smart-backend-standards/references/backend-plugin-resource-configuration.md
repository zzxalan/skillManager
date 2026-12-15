# 权限资源与设置

两个协议都位于 backend/src/main/resources。先解析 JSON，再查最终类路径、启动同步、停用与重启。对照 smart-meeting-mixed 的资源和 smart-core-mixed 的 PluginResourceListener、ConfigDefinitionListener。

## resources.json

对象用 snake_case。roles 声明 role_name 和全局唯一 role_code。apps 带 name、带前缀的 app_code、path、permission，按需 group_name、icon。图标检查包内相对路径。应用 permission 指向 permissions 中 app 根的 permission_code。根 parent_id 为 0，子用 parent_code，类型仅 app、menu、button。角色必须存在，宿主警告不会补齐错误编码。

- api_path 仅绑定本插件 Controller。按方法与宿主挂载路径逐项核对，如 POST:/api/meeting/meeting/page。多个英文逗号分隔。仅 GET/POST，路径参数按既有 /* 匹配。禁止绑定 /node/init、/node/search、/node/children 或其他公共接口，以免权限缓存误拦其他插件。
- resource_path 对应前端消费路由，sort_order 保持相邻顺序。需范围的按钮声明 data_type，多值英文逗号。核对角色可见、后端拒绝和数据范围三层。停用隐藏资源，已有用户修改可能受保护，分测新装与升级。

## config/config-definition.json

顶层数组用 camelCase，分组含 groupCode、groupName 和非空 items。项含 configKey、label、valueType、非空 required。核对 ConfigValueTypeEnum、前端 formType、默认值、options、上下限与上传约束。数值用 number，多选用数组，开关两端与默认值同型。

定义按 pluginId + groupCode + configKey 同步，缺失或停用移除定义。值只按 configKey 存储，跨组也可能冲突。默认值只填未设置项。重命名、删除或改变默认值先评估监听与存量迁移。
