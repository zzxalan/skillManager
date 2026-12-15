# ZNMZDX 定位线索

在 smart-znmzdx-mixed/backend/src 的 com.outbook.smart.znmzdx 下查找下列实现。客户名称、路径、应用和分组常量仅适用于该项目。

- config/AppListInterceptorRegister.java 映射 /api/apps 和 /api/third-party/apps。第三方链使用 Servlet 请求属性标识内部转发。对照 controller/ZnmzdxAppController.java 查目标账号和签名边界。
- service/ZnmzdxAppService.java 通过 MAIN AppGroupService 先按权限取列表，再由 customizeH5Apps 过滤组名、插件 ID 和应用名，仅改 H5 路径。
- AppListInterceptorRegisterTest 与 ZnmzdxAppServiceTest 覆盖路由、转发标志、空响应和路径变换。另在宿主停用后复查两接口，单测不能证明拦截器已注销。
