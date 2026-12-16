-- 1. 统一编码映射
WITH mapped_data AS
 (SELECT
  -- 1.1 先将 SUBCOM_CODE 映射为标准的 6 位行政区划代码
   CASE r.SUBCOM_CODE
     WHEN '011' THEN
      '650102' -- 天山区营业大厅
     WHEN '021' THEN
      '650104' -- 新市区营业大厅
     WHEN '031' THEN
      '650105' -- 水区营业大厅
     WHEN '032' THEN
      '650105' -- 水磨河管理站
     WHEN '041' THEN
      '650106' -- 头区营业大厅
     WHEN '051' THEN
      '650103' -- 沙区营业大厅
     WHEN '061' THEN
      '650109' -- 米东区营业大厅
     WHEN '062' THEN
      '650109' -- 米东供水服务站
     ELSE
      '650101' -- 默认值
   END AS region_code,
   
   -- 1.2 行业分类代码映射
   CASE
     WHEN p.price_category = 1 THEN
      '04' -- 生活 (04)
     WHEN p.price_category = 7 THEN
      '03' -- 基建 -> 建筑业 (03)
     WHEN p.price_category IN (6, 10) THEN
      '02' -- 工业、热力 -> 工业 (02)
     WHEN p.price_category IN (2, 3, 8, 9, 11, 12) THEN
      '05' -- 商业、公益、消防、特殊、混合、协议 -> 服务业 (05)
     WHEN p.price_category IN (4, 5) THEN
      '06' -- 绿化、环卫 -> 城乡环境 (06)
     ELSE
      '05' -- 默认归类
   END AS industry_code,
   
   r.card_id,
   r.last_read_date,
   r.read_date,
   r.acc_water
    FROM csm.mr_record r
    LEFT JOIN csm.cm_metercards m
      ON r.card_id = m.card_id
    LEFT JOIN csm.price_info p
      ON m.price_code = p.price_code
     AND p.price_list_id = 10
   WHERE r.record_state = 4
     AND r.subcom_code IN ('011', '021', '031', '032', '041', '051', '061', '062')
     AND r.billing_month =
         TO_NUMBER(TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE, 'MM'), -1), 'YYYYMM'))),

-- 2. 水务局户号的历史最后一条抄表记录（用于当前账期无数据时回填日期）
last_hist_date AS
 (SELECT card_id,
         last_read_date,
         read_date
    FROM (SELECT r.card_id,
                 r.last_read_date,
                 r.read_date,
                 ROW_NUMBER() OVER(PARTITION BY r.card_id ORDER BY r.billing_month DESC NULLS LAST, r.read_date DESC NULLS LAST, r.rowid DESC) AS rn
            FROM csm.mr_record r
           WHERE r.record_state = 4
             AND r.subcom_code IN ('011', '021', '031', '032', '041', '051', '061', '062')
             AND EXISTS (SELECT 1
                    FROM csm.temp_pwding t
                   WHERE t.card_id = r.card_id
                     AND t.type = '水务局'))
   WHERE rn = 1)

-- 3. 获取指定用户（水务局）的水量明细
SELECT NVL(r.region_code,
           CASE m.subcom_code
             WHEN '011' THEN '650102'
             WHEN '021' THEN '650104'
             WHEN '031' THEN '650105'
             WHEN '032' THEN '650105'
             WHEN '041' THEN '650106'
             WHEN '051' THEN '650103'
             WHEN '061' THEN '650109'
             WHEN '062' THEN '650109'
             ELSE '650101'
           END) AS region_code,
       t.card_id,
       TO_CHAR(NVL(r.last_read_date, h.last_read_date),
               'YYYY-MM-DD') AS last_read_date,
       TO_CHAR(NVL(r.read_date, h.read_date),
               'YYYY-MM-DD') AS read_date,
       NVL(r.acc_water, 0) AS acc_water
  FROM csm.temp_pwding t
  LEFT JOIN mapped_data r
    ON t.card_id = r.card_id
  LEFT JOIN csm.cm_metercards m
    ON t.card_id = m.card_id
  LEFT JOIN last_hist_date h
    ON t.card_id = h.card_id
 WHERE t.type = '水务局'
   AND m.subcom_code IN ('011', '021', '031', '032', '041', '051', '061', '062')

UNION ALL

-- 4. 按照编码规则拼接并按打捆维度（区域 + 行业）求和
-- 打包数据的 last_read_date / read_date 取上月10号和本月10号
SELECT r.region_code,
       '10' || r.region_code || r.industry_code AS card_id,
       TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE, 'MM'), -1) + 9, 'YYYY-MM-DD') AS last_read_date,
       TO_CHAR(TRUNC(SYSDATE, 'MM') + 9, 'YYYY-MM-DD') AS read_date,
       SUM(r.acc_water) AS acc_water
  FROM mapped_data r
 WHERE NOT EXISTS (SELECT 1
    FROM csm.temp_pwding t
   WHERE t.card_id = r.card_id
     AND t.type = '水务局')
 GROUP BY r.region_code, r.industry_code