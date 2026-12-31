---
name: bio-literature
description: 从 PubMed、PMC 和 bioRxiv 核对文献、可见全文、预印本版本与正式发表关系。
---

# 文献与版本

先按题名、作者、年份消歧，写明日期范围、物种、研究类型和筛选条件。只核对一篇时直接查标识。

**示例**　`查 PMID 31452104 的题名与 DOI，再核实是否有可读全文。`

只做公开只读检索。仅用必要的公开标识和检索词，不上传个人信息、私有资料、配置或路径。只要计划时不发请求。禁止联网或无法访问时，给出可复查的检索条件并标明未核验，不能写成零命中。

## [NCBI Entrez / PubMed](https://pubmed.ncbi.nlm.nih.gov/)

按 PMID 取书目，或用 `caffeine[Title/Abstract] AND sleep[Title/Abstract]` 加日期限制。跨库用 [E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/) 的 ESearch 指定 db、term，ESummary 取 UID 摘要，ELink 查关联记录。

保留数据库名、UID、DOI、发表类型及撤稿或更正提示。UID 只在对应库内有意义，索引收录不能保证研究质量。

## [PMC](https://pmc.ncbi.nlm.nih.gov/)

按 PMCID（如 PMC3531190）检索，按题名和 PMID 复核，再定位正文具体章节、表格或补充材料。

交代实际看到的层级。仅见摘要不能写成已读全文，付费墙、未归档与检索零命中分开记录。

## [bioRxiv](https://api.biorxiv.org/)

用 [版本示例](https://api.biorxiv.org/details/biorxiv/10.1101/2021.03.31.437664) 的 details/biorxiv/路径加 DOI，逐版读取 version、date 和 published，再按期刊 DOI 核对题名与作者。

预印本单独标识。发表链接缺失只说明当前记录未提供。预印本与期刊版合并为一项研究，重要结论变动并列。

## 交付

结论旁列可复查的记录链接、标识、检索日期、版本及证据类型。区分实测、资料整理、统计关联与计算预测。注明筛选范围、冲突和缺失字段，区分未报告与阴性结果。
