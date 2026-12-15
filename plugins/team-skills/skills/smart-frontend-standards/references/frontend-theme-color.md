# 前端主题色规范

## 主题来源与链路

- 系统主题色配置键是 `colorPrimary`，当前默认值是 `#01d0bb`。
- `@va/core/store` 将系统设置保存到共享的 `setting` 缓存；`@va/ui` 的 `AntdConfig` 从该缓存读取 `colorPrimary`，再注入 Ant Design `ConfigProvider`。
- `AntdConfig` 默认开启 Ant Design CSS Variables，并根据当前主题色生成 `colorPrimaryBg`、`colorPrimaryBorder`、`colorPrimaryHover`、`colorPrimaryActive` 等派生 token。
- smart-core PC 入口使用自定义 CSS 变量前缀 `outbook`，插件侧 `AntdConfig` 默认使用 Ant Design 前缀；业务代码不能假定全局变量一定叫 `--ant-color-primary` 或 `--outbook-color-primary`。
- 系统设置变化后，`AntdConfig` 会重新读取 `setting` 缓存并刷新 token；业务组件只要消费 token 或由 token 映射出的局部变量，就应跟随主题变化。

## 强制规则

- React 组件内优先使用 `const { token } = theme.useToken()` 获取当前主题，不导入或复制默认主题色常量。
- 主操作、链接、选中态、焦点态等主题语义使用 `colorPrimary` 系列；成功、警告、失败、信息状态分别使用 `colorSuccess*`、`colorWarning*`、`colorError*`、`colorInfo*`，不要用主题色代替业务状态色。
- hover、active、浅色背景和边框必须优先使用 Ant Design 已生成的对应 token，不手写颜色，不通过字符串拼接透明度自行推导主题色。
- Ant Design 和 Pro Components 自带的主题行为优先交给组件 token；只有组件 API 无法表达设计时，才增加局部样式映射或局部 `ConfigProvider` 覆盖。
- CSS Modules 或普通 CSS 需要使用主题值时，在组件根节点把 token 映射为业务作用域 CSS 变量，例如 `--door-h5-primary`、`--message-primary`；CSS 文件只消费这些局部变量。
- 不在业务 CSS 中直接依赖 `--ant-color-*`、`--outbook-color-*` 等全局前缀变量。确需兼容纯 CSS 首屏或 Provider 挂载前状态时，可以把全局变量作为回退值，但组件挂载后仍由 token 显式注入局部变量。
- antd-mobile 页面必须把 Ant Design token 桥接到 antd-mobile CSS 变量，至少同步 `--adm-color-primary`；业务自定义 CSS 同时使用页面或模块专属变量，避免污染其他 H5 页面。
- 独立 H5 若不能保证由 smart-core 先完成系统设置初始化，必须在渲染 `AntdConfig` 前调用现有 `syncSettings()`，或沿用当前项目的 `SettingsController.getDefinitionsConfigMap()` + `setSettingInfo()` 模式。
- qiankun PC 插件入口继续由 `AntdConfig` 包裹；默认读取宿主已写入的共享 `setting` 缓存，不在插件内再创建另一套主题上下文或硬编码主题色。
- 新增主题实现时同时检查亮色、暗色和动态修改 `colorPrimary` 后的表现；不能只验证默认色。

## Token 选择

| 视觉语义 | 优先 token |
| --- | --- |
| 主按钮、主链接、关键图标、选中态 | `colorPrimary` |
| 悬浮态 | `colorPrimaryHover` |
| 按下或激活态 | `colorPrimaryActive` |
| 浅色主题背景 | `colorPrimaryBg` |
| 浅色背景悬浮态 | `colorPrimaryBgHover` |
| 主题边框 | `colorPrimaryBorder` |
| 主题边框悬浮态 | `colorPrimaryBorderHover` |
| 正文与次级文字 | `colorText`、`colorTextSecondary` |
| 容器与页面背景 | `colorBgContainer`、`colorBgLayout` |
| 普通边框 | `colorBorder`、`colorBorderSecondary` |
| 成功、警告、失败、信息 | 对应的 `colorSuccess*`、`colorWarning*`、`colorError*`、`colorInfo*` |
