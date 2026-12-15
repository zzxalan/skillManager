# 登录契约

核对 smart-core-mixed 的 UserServiceImpl.login、PasswordServiceImpl.verifyPassword 与 sa-token 配置。POST /user/login，网关返回 code=1010 时再试 /api/user/login。成功需 code=0 和 data.token。data.violations.valid=false 是临时令牌，停下处理重置或换测试账号。验证码策略变化时停止。

数据库模式先核对授权范围，--db-url 不带密码，--db-user 配合 SMART_DB_PASSWORD。默认读取 sys_user；空密码按脚本的账号回退约定核实，BCrypt 哈希不能当明文。仅授权的只读来源可用 --password-sql 覆盖。

PC 与 H5 分别查 src/shared/auth/syncUrlToken.ts 的调用点。优先用隔离上下文写同源 token cookie（path=/，SameSite=Lax）。支持 URL 同步的项目会把 token 或 access_token 写入 cookie，避免敏感 URL 留在历史或日志。若另有 @va/core/store，按实际 setStoreToken 同步，不猜存储键。
