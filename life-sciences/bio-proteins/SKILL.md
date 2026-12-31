---
name: bio-proteins
description: 用 UniProt、RCSB PDB 和 AlphaFold DB 对照蛋白注释、实验结构和预测覆盖。
---

# 蛋白与结构

先确认物种、登录号、异构体和残基编号。只核对数据库已有记录，不推演实验操作。

**示例**　`比较人血红蛋白 α 链 P69905 与 4HHB 的链映射，再查预测覆盖。`

只做公开只读检索。仅用必要的公开标识和检索词，不上传个人信息、私有资料、配置或路径。只要计划时不发请求。禁止联网或无法访问时，给出可复查的检索条件并标明未核验，不能写成零命中。

## [UniProt](https://www.uniprot.org/)

直接取 [P05067](https://rest.uniprot.org/uniprotkb/P05067.json) 或按基因、物种过滤 UniProtKB，核对 primaryAccession、基因、物种和序列版本。

按具体注释追踪证据代码与文献。人工审阅状态不能替代逐条实验依据，同名异构体分开。

## [RCSB PDB](https://www.rcsb.org/)

按 PDB ID（如 [4HHB](https://www.rcsb.org/structure/4HHB)）或 UniProt 号找条目，查实验方法、对应链、组装体和残基覆盖。

给出适用的质量指标，如衍射分辨率。未解析区、构建体差异和作者编号需注明，链存在不代表每个残基可见。

## [AlphaFold DB](https://alphafold.ebi.ac.uk/)

用同一 UniProt 号检索模型，核对所用序列和版本，查看局部 pLDDT 与可用的 PAE 图，再与实验覆盖并列。

标明计算预测。局部高置信度不能验证跨结构域排布或物理结合，缺少 PAE 时不估读。

## 交付

结论旁列可复查的记录链接、标识、检索日期、版本及证据类型。区分实测、资料整理、统计关联与计算预测。注明筛选范围、冲突和缺失字段，区分未报告与阴性结果。
