# 页面布局与反馈

复用邻近 Ant Design / Pro Components 页面壳、工具栏、筛选与内容区。局部样式进 CSS Modules，原子间距沿用 UnoCSS。颜色、字号、间距和阴影优先 theme.useToken()。

用超长名称、标签、卡片和空值检查窄屏。弹性子项允许 min-width: 0，按行数截断，操作区可达。通过提示、展开或详情恢复全文，移动端不要只依赖 hover。

一次失败只提示一次。页面需要自行提示时仅在该请求传 headers: { showMessage: false }，不要在公共 service 默认静默。@va/services flat request 优先取 response.data.msg 或 error.response.data.msg，过滤敏感细节后再回退到通用错误。
