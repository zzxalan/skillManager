---
name: smart-customer-customization
description: "Smart 单客户或学校专属 mixed 插件定制，含 H5 入口接管、跨插件编排和停用恢复。"
---

# Smart 客户定制

先查目标仓 AGENTS.md、工作区改动与当前代码。仅归属不明时用 smart-platform 查目录。单客户差异放客户插件，领域缺口交所属插件。公共变更须证明可复用且获明确确认。缺工程时列出参数，只有用户显式调用 $init-smart-plugin 并确认预览才建项。

1. 接管、权限或数据变化先用 references/boundary-and-contract.md 写清渠道、原契约、数据归属、获批差异和停用恢复条件。先找正式扩展点，保留原鉴权与过滤，仅改目标字段。禁止跨表、影子数据和匿名转发。
2. 按实际改动选 smart-backend-standards 或 smart-frontend-standards 的对应专题。全栈共享联调打包规则读一份。案例定位才查 references/znmzdx-case-study.md。
3. 联调交付按 references/verification-matrix.md 验证启停。真实设备、改密、生产发布或故障注入须分别获授权，否则只做 Mock 或获准的只读验证。

将需求、边界、契约、计划、验证与回滚写入交付摘要或指定 PR 草稿，列出改动与未改仓库、已验、现场待验和不做项。
