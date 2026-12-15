# MyBatis-Flex 数据访问

复用 BaseMapper、IFlexService、QueryBuilder 和 QueryWrapper，不在 Controller 或 Service 拼 SQL。会议列表查 MeetingServiceImpl 的 Page.of(pageNum, pageSize)。缺失或非法页码、页长取项目默认值。非空 keyword 去首尾空白后对名称和主题做分组 OR，再与权限范围及其他筛选 AND。过滤先于分页，稳定排序，total 和 records 同条件。测空白、组合、跨页和无权数据，关联信息按本页 ID 批量加载。

## 更新

业务键或预赋主键先查存在再分别 save/saveBatch 或更新，不能按主键有值直接 saveOrUpdate/Batch。Model.update() 的 queryWrapper 默认只有表信息，即使 getById 后仍有整表风险。用 UpdateChain 或 updateByQuery 显式 where 限唯一行，或确认语义的 updateById。仅设获准字段，验证受影响行与旁路记录。

按月、租户或业务日期分表走模块 Service 或处理器，检查目标表存在。新增字段覆盖模板、当前及实际访问的历史和未来表。

## Flyway

所属插件 db/migration 下 DDL 用 V<秒级 Unix 时间戳>__描述.sql，创建时 date +%s，避免日期、序号和同秒冲突。种子数据用幂等 R__描述.sql。已提交迁移不可改名、改内容或删除，只新增修复。禁止存储过程、触发器和过程化 SQL，复杂初始化进 Java。验证空库重建、存量升级和重复执行。
