---
name: smart-token-login
description: "Smart 非生产联调中明确需要登录、获取 token 或注入浏览器会话时使用，排除普通接口开发。"
---

# Smart 联调登录

仅在获授权的本地、开发或测试环境使用。生产、客户现场或性质不明时暂停，确认授权与隔离测试目标。核对前后端地址、账号角色，已有可用会话先复用。只在需要认证时读 references/smart-auth-facts.md。

使用 scripts/get_smart_token.py --backend-url <地址> --username <账号>，密码由安全环境变量 SMART_PASSWORD 提供。数据库模式另需授权。默认输出脱敏，--json --show-token 仅供受保护的进程内消费，禁止打印或落盘。检查 data.token 和重置标志，用受限页面或接口确认角色与登录结果。报告环境、注入方式和验证结论，隐藏账号、凭据及连接信息。
