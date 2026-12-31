# 生命科学技能目录

11 个领域技能覆盖 46 项公开只读查询。文献类 3 项，数据库类 44 项，NCBI Entrez 同时承担文献与跨库检索，合计只计一次。下表保留能力标识，方便逐项核对。调用时只需说公开来源和问题。

- 只装 [`$ask-me`](../skills/ask-me/SKILL.md) 即可按需读取内置说明。例如 `$ask-me 比较 PubChem CID 2244 和 CHEMBL25 的完整结构标识。`
- 需要独立指令时，在仓库根目录运行 `python install.py ~/.agents/skills bio-compounds`，或单独复制对应文件夹。把路径换成自己的技能目录。
- 只查公开记录，遵守来源的访问规则。网络受限时保留查询条件并说明未核验项。下表是检索范围，站点可用性和数据覆盖会随版本变化。

| 领域与技能 | 查询内容 |
| --- | --- |
| [文献与版本 · `$bio-literature`](bio-literature/SKILL.md) | NCBI Entrez / PubMed、PMC、bioRxiv |
| [化合物与活性 · `$bio-compounds`](bio-compounds/SKILL.md) | PubChem PUG REST、ChEBI、ChEMBL、BindingDB |
| [蛋白与结构 · `$bio-proteins`](bio-proteins/SKILL.md) | UniProt、RCSB PDB、AlphaFold DB |
| [功能、通路与相互作用 · `$bio-functions`](bio-functions/SKILL.md) | QuickGO、Reactome、Rhea、STRING |
| [基因组与标识 · `$bio-genomes`](bio-genomes/SKILL.md) | Ensembl、NCBI Datasets、European Variation Archive、IPD、RNAcentral |
| [变异频率与临床注释 · `$bio-variants`](bio-variants/SKILL.md) | gnomAD、ClinVar、PharmGKB / ClinPGx |
| [疾病与靶点证据 · `$bio-associations`](bio-associations/SKILL.md) | EFO、GWAS Catalog、Open Targets、EpiGraphDB |
| [人群队列与表型扫描 · `$bio-cohorts`](bio-cohorts/SKILL.md) | BioBank Japan、FinnGen、TPMI、UKB-TOPMed、Genebass |
| [表达与调控 · `$bio-expression`](bio-expression/SKILL.md) | GTEx、eQTL Catalogue、Bgee、Human Protein Atlas、CELLxGENE、ENCODE |
| [公共组学数据集 · `$bio-archives`](bio-archives/SKILL.md) | BioStudies / ArrayExpress、PRIDE、ProteomeXchange、MetaboLights、MGnify |
| [临床与肿瘤证据 · `$bio-clinical`](bio-clinical/SKILL.md) | ClinicalTrials.gov、NLM Clinical Tables、CIViC、cBioPortal |

## 文献与版本

从 PubMed、PMC 和 bioRxiv 核对文献、可见全文、预印本版本与正式发表关系。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `ncbi-entrez-skill` | [NCBI Entrez / PubMed](https://pubmed.ncbi.nlm.nih.gov/) | [bio-literature](bio-literature/SKILL.md) |
| `ncbi-pmc-skill` | [PMC](https://pmc.ncbi.nlm.nih.gov/) | [bio-literature](bio-literature/SKILL.md) |
| `biorxiv-skill` | [bioRxiv](https://api.biorxiv.org/) | [bio-literature](bio-literature/SKILL.md) |

## 化合物与活性

用 PubChem、ChEBI、ChEMBL 和 BindingDB 区分结构、化学类别与实测活性。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `pubchem-pug-skill` | [PubChem PUG REST](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest) | [bio-compounds](bio-compounds/SKILL.md) |
| `chebi-skill` | [ChEBI](https://www.ebi.ac.uk/chebi/) | [bio-compounds](bio-compounds/SKILL.md) |
| `chembl-skill` | [ChEMBL](https://www.ebi.ac.uk/chembl/) | [bio-compounds](bio-compounds/SKILL.md) |
| `bindingdb-skill` | [BindingDB](https://www.bindingdb.org/rwd/bind/BindingDBRESTfulAPI.jsp) | [bio-compounds](bio-compounds/SKILL.md) |

## 蛋白与结构

用 UniProt、RCSB PDB 和 AlphaFold DB 对照蛋白注释、实验结构和预测覆盖。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `uniprot-skill` | [UniProt](https://www.uniprot.org/) | [bio-proteins](bio-proteins/SKILL.md) |
| `rcsb-pdb-skill` | [RCSB PDB](https://www.rcsb.org/) | [bio-proteins](bio-proteins/SKILL.md) |
| `alphafold-skill` | [AlphaFold DB](https://alphafold.ebi.ac.uk/) | [bio-proteins](bio-proteins/SKILL.md) |

## 功能、通路与相互作用

查 QuickGO、Reactome、Rhea 和 STRING 中的功能注释、通路层次、反应及关联来源。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `quickgo-skill` | [QuickGO](https://www.ebi.ac.uk/QuickGO/) | [bio-functions](bio-functions/SKILL.md) |
| `reactome-skill` | [Reactome](https://reactome.org/) | [bio-functions](bio-functions/SKILL.md) |
| `rhea-skill` | [Rhea](https://www.rhea-db.org/) | [bio-functions](bio-functions/SKILL.md) |
| `string-skill` | [STRING](https://string-db.org/) | [bio-functions](bio-functions/SKILL.md) |

## 基因组与标识

核对 Ensembl、NCBI Datasets、EVA、IPD 和 RNAcentral 的参考版本、坐标与实体对应。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `ensembl-skill` | [Ensembl](https://www.ensembl.org/) | [bio-genomes](bio-genomes/SKILL.md) |
| `ncbi-datasets-skill` | [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/) | [bio-genomes](bio-genomes/SKILL.md) |
| `eva-skill` | [European Variation Archive](https://www.ebi.ac.uk/eva/) | [bio-genomes](bio-genomes/SKILL.md) |
| `ipd-skill` | [IPD](https://www.ebi.ac.uk/ipd/) | [bio-genomes](bio-genomes/SKILL.md) |
| `rnacentral-skill` | [RNAcentral](https://rnacentral.org/) | [bio-genomes](bio-genomes/SKILL.md) |

## 变异频率与临床注释

从 gnomAD、ClinVar、PharmGKB 查频率、临床提交意见和药物基因组学证据。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `gnomad-graphql-skill` | [gnomAD](https://gnomad.broadinstitute.org/) | [bio-variants](bio-variants/SKILL.md) |
| `clinvar-variation-skill` | [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/) | [bio-variants](bio-variants/SKILL.md) |
| `pharmgkb-skill` | [PharmGKB / ClinPGx](https://www.clinpgx.org/) | [bio-variants](bio-variants/SKILL.md) |

## 疾病与靶点证据

通过 EFO、GWAS Catalog、Open Targets 和 EpiGraphDB 核对表型、遗传关联与靶点线索。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `efo-ontology-skill` | [EFO](https://www.ebi.ac.uk/ols4/ontologies/efo) | [bio-associations](bio-associations/SKILL.md) |
| `gwas-catalog-skill` | [GWAS Catalog](https://www.ebi.ac.uk/gwas/) | [bio-associations](bio-associations/SKILL.md) |
| `opentargets-skill` | [Open Targets](https://platform.opentargets.org/) | [bio-associations](bio-associations/SKILL.md) |
| `epigraphdb-skill` | [EpiGraphDB](https://docs.epigraphdb.org/) | [bio-associations](bio-associations/SKILL.md) |

## 人群队列与表型扫描

对照 BioBank Japan、FinnGen、TPMI、UKB-TOPMed 的公开表型关联和 Genebass 基因负担结果。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `biobankjapan-phewas-skill` | [BioBank Japan](https://pheweb.jp/) | [bio-cohorts](bio-cohorts/SKILL.md) |
| `finngen-phewas-skill` | [FinnGen](https://www.finngen.fi/en/access_results) | [bio-cohorts](bio-cohorts/SKILL.md) |
| `tpmi-phewas-skill` | [TPMI](https://pheweb.ibms.sinica.edu.tw/) | [bio-cohorts](bio-cohorts/SKILL.md) |
| `ukb-topmed-phewas-skill` | [UKB-TOPMed](https://pheweb.org/UKB-TOPMed/) | [bio-cohorts](bio-cohorts/SKILL.md) |
| `genebass-gene-burden-skill` | [Genebass](https://genebass.org/) | [bio-cohorts](bio-cohorts/SKILL.md) |

## 表达与调控

按组织和细胞类型查 GTEx、eQTL Catalogue、Bgee、Human Protein Atlas、CELLxGENE 与 ENCODE。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `gtex-eqtl-skill` | [GTEx](https://gtexportal.org/home/) | [bio-expression](bio-expression/SKILL.md) |
| `eqtl-catalogue-skill` | [eQTL Catalogue](https://www.ebi.ac.uk/eqtl/) | [bio-expression](bio-expression/SKILL.md) |
| `bgee-skill` | [Bgee](https://www.bgee.org/) | [bio-expression](bio-expression/SKILL.md) |
| `human-protein-atlas-skill` | [Human Protein Atlas](https://www.proteinatlas.org/) | [bio-expression](bio-expression/SKILL.md) |
| `cellxgene-skill` | [CELLxGENE](https://cellxgene.cziscience.com/) | [bio-expression](bio-expression/SKILL.md) |
| `encode-skill` | [ENCODE](https://www.encodeproject.org/) | [bio-expression](bio-expression/SKILL.md) |

## 公共组学数据集

在 BioStudies、ArrayExpress、PRIDE、ProteomeXchange、MetaboLights 和 MGnify 检索公开研究元数据。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `biostudies-arrayexpress-skill` | [BioStudies / ArrayExpress](https://www.ebi.ac.uk/biostudies/arrayexpress) | [bio-archives](bio-archives/SKILL.md) |
| `pride-skill` | [PRIDE](https://www.ebi.ac.uk/pride/) | [bio-archives](bio-archives/SKILL.md) |
| `proteomexchange-skill` | [ProteomeXchange](https://www.proteomexchange.org/) | [bio-archives](bio-archives/SKILL.md) |
| `metabolights-skill` | [MetaboLights](https://www.ebi.ac.uk/metabolights/) | [bio-archives](bio-archives/SKILL.md) |
| `mgnify-skill` | [MGnify](https://www.ebi.ac.uk/metagenomics/) | [bio-archives](bio-archives/SKILL.md) |

## 临床与肿瘤证据

查 ClinicalTrials.gov、NLM Clinical Tables、CIViC 和 cBioPortal 中的试验、术语及肿瘤汇总证据。

| 能力标识 | 公开来源 | 对应技能 |
| --- | --- | --- |
| `clinicaltrials-skill` | [ClinicalTrials.gov](https://clinicaltrials.gov/) | [bio-clinical](bio-clinical/SKILL.md) |
| `ncbi-clinicaltables-skill` | [NLM Clinical Tables](https://clinicaltables.nlm.nih.gov/) | [bio-clinical](bio-clinical/SKILL.md) |
| `civic-skill` | [CIViC](https://civicdb.org/) | [bio-clinical](bio-clinical/SKILL.md) |
| `cbioportal-skill` | [cBioPortal](https://www.cbioportal.org/) | [bio-clinical](bio-clinical/SKILL.md) |
