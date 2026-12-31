---
name: bio-compounds
description: 用 PubChem、ChEBI、ChEMBL 和 BindingDB 区分结构、化学类别与实测活性。
---

# 化合物与活性

先定结构和靶标。比较测量时要求物种、蛋白形式、指标和实验体系可比。按文献和测定编号去重。

**示例**　`对照 PubChem CID 2244 和 CHEMBL25，再说明这些记录能否证明结合强度。`

只做公开只读检索。仅用必要的公开标识和检索词，不上传个人信息、私有资料、配置或路径。只要计划时不发请求。禁止联网或无法访问时，给出可复查的检索条件并标明未核验，不能写成零命中。

## [PubChem PUG REST](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest)

先用名称定位 CID，再查[结构属性示例](https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/2244/property/MolecularFormula,InChIKey/JSON)，核对 CID、分子式和完整 InChIKey。

分别列盐型、母体与立体异构体。名称命中或仅键值前段相同都不足以确认同一结构。

## [ChEBI](https://www.ebi.ac.uk/chebi/)

以 CHEBI:15365 或 aspirin 检索，读取首选名、定义、结构与本体树，分别列出 is a 和 has role。

区分具体分子和化学类别。角色注释不能充当针对某靶点的活性测量。

## [ChEMBL](https://www.ebi.ac.uk/chembl/)

取 [CHEMBL25 分子记录](https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL25.json)，核对母体与结构。查活性时按分子 ID 及目标物种筛选 Activities，再查 assay 与 target 明细。

保留分子、靶点、测定 ID 和文献。报告 standard_type、relation、数值、单位及有效性备注，分开细胞结果与直接结合。

## [BindingDB](https://www.bindingdb.org/rwd/bind/BindingDBRESTfulAPI.jsp)

按 UniProt 登录号或配体编号检索。如以 P35355 查靶点测量，核对返回的蛋白、配体 monomerid 和论文 DOI。

分列 Ki、Kd、IC50 和 EC50，保留不等号。接口缺单位时回查记录，仍缺失就不换算、不排序。模型预测另列。

## 交付

结论旁列可复查的记录链接、标识、检索日期、版本及证据类型。区分实测、资料整理、统计关联与计算预测。注明筛选范围、冲突和缺失字段，区分未报告与阴性结果。
