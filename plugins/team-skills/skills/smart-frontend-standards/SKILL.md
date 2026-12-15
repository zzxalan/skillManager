---
name: smart-frontend-standards
description: "Smart 插件前端开发与审查，包括 PC/H5 页面、VAObkTable 列表、主题和 qiankun 接入。"
---

# Smart 前端

以当前仓库、锁定依赖及相邻页面为准。PC 沿用 qiankun，独立 H5 单独构建。两端都用 AntdConfig 和 theme.useToken()，不固定品牌色。页面权限不能代替服务端鉴权。复用现有请求封装，effect 只依赖真正影响参数的值，排除 useEffectEvent 返回函数。

按改动选读，普通列表只需第一项。

- 表格、搜索、CRUD 或分页 → references/frontend-table-list.md
- 页面组织、请求生命周期 → references/frontend-page-structure.md
- 面包屑 → references/frontend-navigation.md
- 布局、错误反馈 → references/frontend-design-guidelines.md
- 换肤、弹层、移动主题桥接 → references/frontend-theme-color.md
- 独立入口 → references/frontend-h5-development.md
- 宿主挂载、API 前缀 → references/frontend-microfrontend.md
- 跨模块归属 → references/architecture-boundary.md
- 联调或打包 → references/integration-build-packaging.md
- 风格争议 → references/coding-style.md
- 专项审查 → references/review-checklist.md

遵循邻近格式，中文说明新增职责与非显然约束。报告实际验证与宿主待验项。
