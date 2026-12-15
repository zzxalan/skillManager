# HTTP 与分页

Controller 只收参、校验、调用 Service 和包装。复用 FlexBaseController 钩子与 CommonResult.success/error、既有错误码。简单读 GET，动作、批量和复杂查询 POST，不新增 PUT/DELETE/PATCH。迁移历史方法同步前端、网关及权限映射。

对照 smart-meeting-mixed 的 MeetingController.page、MeetingQueryVo 和 MeetingServiceImpl。POST /page 是方法路径，类路径 /meeting，宿主另挂 /api/meeting，最终 POST:/api/meeting/meeting/page。不能在 Controller 重复写宿主前缀，也不能按重复单词误删业务段。

沿用 CommonResult<PageVo<MeetingListItemVo>>，PageVo.transform 保留分页元数据。校验空请求、空筛选、越界页、空集和权限拒绝。对照前端 pageNum/pageSize、records 与 total 或 totalRow，确保错误与无数据分开。
