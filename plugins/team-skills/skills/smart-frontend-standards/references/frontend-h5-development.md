# 独立 H5

对照 smart-meeting-mixed/frontend 的 h5.html、src/h5.tsx、src/h5_pages/meeting/list 与 vite.config.h5.ts。PC 保持 vite.config.ts 和 qiankun，H5 单独构建，不挂微应用。

- 核对开发 basename /<plugin>/h5、生产 base /child/<plugin>/h5/、hash 或路由模式。pnpm build 顺序构建 PC 与 H5，后一次不得清空前一次产物。核对 dist/h5/ → processResources → web/h5/（宿主另挂插件 ID），实测直达、刷新和静态资源。
- 渲染前同步 token、权限及设置，无宿主缓存先 syncSettings()。AntdConfig 内桥接 token.colorPrimary 到 --adm-color-primary，body 弹层需在 document.documentElement 同步并清理，业务样式用模块变量。
- 请求 effect 仅依赖路由 ID、筛选、分页等参数，排除 useEffectEvent 返回函数。测提交后刷新、切换条件与首屏，区分 StrictMode 双调用和持续请求。移动列表换条件重置页码与累积记录，防旧响应追加。
