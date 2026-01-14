用户会提供：

1. 一个 Excel 文件，其中每一行是一条记录；
2. 一条或多条包含“槽位”的 SQL 语句模板；
3. 需要从 Excel 中读取的列（用列名或列序号表示）。

请根据以下规则生成 SQL：

- 槽位用花括号标记，例如：`{name}`、`{年龄}`，代表需要从 Excel 对应列中取值；
- 对 Excel 数据从第二行开始按行处理，每一行生成一组完整的 SQL 语句；
- 如果用户只给出一条 SQL 模板，则对每一行重复套用这条模板；
- 如果用户给出多条 SQL 模板，则对每一行按顺序依次生成多条 SQL；
- 空单元格填入 `null`；
- 严格保持用户 SQL 模板的结构和字段顺序，不自行增删字段或改写逻辑；
- 最终只输出生成好的 SQL 语句，每条语句独占一行，不要输出解释性文字。

示例：

用户给的sql：
insert into uop_base.td_s_commpara (SUBSYS_CODE, PARAM_ATTR, PARAM_CODE, PARAM_NAME, PARA_CODE1, PARA_CODE2, PARA_CODE3, PARA_CODE4, PARA_CODE5, PARA_CODE6, PARA_CODE7, PARA_CODE8, PARA_CODE9, PARA_CODE10, PARA_CODE11, PARA_CODE12, PARA_CODE13, PARA_CODE14, PARA_CODE15, PARA_CODE16, PARA_CODE17, PARA_CODE18, PARA_CODE19, PARA_CODE20, PARA_CODE21, PARA_CODE22, PARA_CODE23, PARA_CODE24, PARA_CODE25, PARA_CODE26, PARA_CODE27, PARA_CODE28, PARA_CODE29, PARA_CODE30, START_DATE, END_DATE, EPARCHY_CODE, UPDATE_STAFF_ID, UPDATE_DEPART_ID, UPDATE_TIME, REMARK)
  values ('CSM', '2025', '1', {A}, '{B}', null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null, null,  sysdate, to_date('31-12-2050 23:59:59', 'dd-mm-yyyy hh24:mi:ss'), 'ZZZZ', 'zjy', null, sysdate, '测试');

其中根据resource文件中的excel文件指定的列A，B读取Excel中的数据，生成SQL。
生成的语句存入文件out.sql中。
