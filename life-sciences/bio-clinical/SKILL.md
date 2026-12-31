---
name: bio-clinical
description: 查 ClinicalTrials.gov、NLM Clinical Tables、CIViC 和 cBioPortal 中的试验、术语及肿瘤汇总证据。
---

# 临床与肿瘤证据

仅查公开试验和汇总资料。先限定疾病、干预、队列和观察终点。不检索个人记录，不从分子关联或登记状态给个人诊疗建议。

**示例**　`核对 NCT04280705 的主要终点、试验状态、最后更新和结果是否公布。`

只做公开只读检索。仅用必要的公开标识和检索词，不上传个人信息、私有资料、配置或路径。只要计划时不发请求。禁止联网或无法访问时，给出可复查的检索条件并标明未核验，不能写成零命中。

## [ClinicalTrials.gov](https://clinicaltrials.gov/)

用 NCT 号取[公开试验记录](https://clinicaltrials.gov/api/v2/studies/NCT04280705)。查 protocolSection 中的状态、设计、人群与主要终点，再分别查 hasResults 和 resultsSection。

列最后更新日、结果发布日期和终点时间窗。完成试验不能证明有效，平台未贴结果也不能断言没有论文。

## [NLM Clinical Tables](https://clinicaltables.nlm.nih.gov/)

先选受支持词表，如 ICD-10-CM。按词表文档用 terms 搜索疾病词或编码（如 E11），核对返回编码、显示名、总数与分页。

区分上位类别与具体编码。词表候选只作名称核对，不推断诊断，不提交个人病历。

## [CIViC](https://civicdb.org/)

以公开基因和变异名（如 BRAF V600E）检索分子特征。筛选疾病与药物，核对 Evidence Item 编号、类型、方向、等级、审核状态和论文。

同一变异在不同癌种或治疗情境中的证据不能互换。单条证据与汇总断言分开列。

## [cBioPortal](https://www.cbioportal.org/)

选公开研究与样本集合，按基因查看汇总改变频率。核对研究 ID、分子检测范围、改变类别与实际有检测的分母。

分开突变、扩增和表达异常。重叠队列去重，不导出逐例数据，频率或生存曲线的差异不能证明治疗效应。

## 交付

结论旁列可复查的记录链接、标识、检索日期、版本及证据类型。区分实测、资料整理、统计关联与计算预测。注明筛选范围、冲突和缺失字段，区分未报告与阴性结果。
