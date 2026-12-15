# 列表与搜索

复用 VAObkTable 或项目直接使用的 VaTable、useCurd。先从 @va/ui/src/table/index.tsx 确认透传到 @vlian/villianjs 的 PopupTable 或实际版本。不要套用 Curd 的参数。

## 会议列表筛选

沿 smart-meeting-mixed/frontend/src/pages/meeting/index.tsx 的 loadData → services.ts 的 queryMeetingPage 查到后端 MeetingQueryVo。columns 管展示和搜索，只有展示列不会自动生成有效后端条件。新增筛选要同时核对搜索控件、类型、映射与服务端条件。

- 保留初始 params 和搜索值，current 转 pageNum，缺省第 1 页，pageSize 默认 10。keyword 清空传 undefined。枚举 0 和 false 要保留。
- records 对应 data，total ?? totalRow ?? 0 保留零值。失败返回空数组、success=false 和 total=0，不能呈现为正常无记录。
- 封装查询和重置自带刷新，避免额外 reload。测第 2 页改条件回首页、翻页保持筛选、重置清除、无权限和空集。每次提交只请求一次，验证行内容、总数及实际请求体。

## 编辑与操作

formColumns 配弹窗，转换集中在 formatData、formatDetail 或 formatList。查看和编辑可共用 detail。fixedSearch 传容器或函数。

隐藏整列用 operateRender={false}，函数则重写列。单按钮查 showViewBtn、showUpdateBtn、showRemoveBtn，勿猜 showDeleteBtn。批删工具栏 showBatchDeleteBtn 另需 rowSelection.type === "checkbox"、权限校验与成功刷新。
