"""Exercise independent installs and the entry's complete package, using Python 3.9+."""
import io
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODES = set("""
in-your-own-words sharpen reframe how why architect arena swarm interrogate
correct reflect automate-me no-prose show-me-your-work
""".split())
SCIENCE = {
    "bio-literature": "ncbi-entrez ncbi-pmc biorxiv",
    "bio-compounds": "pubchem-pug chebi chembl bindingdb",
    "bio-proteins": "uniprot rcsb-pdb alphafold",
    "bio-functions": "quickgo reactome rhea string",
    "bio-genomes": "ensembl ncbi-datasets eva ipd rnacentral",
    "bio-variants": "gnomad-graphql clinvar-variation pharmgkb",
    "bio-associations": "efo-ontology gwas-catalog opentargets epigraphdb",
    "bio-cohorts": "biobankjapan-phewas finngen-phewas tpmi-phewas ukb-topmed-phewas genebass-gene-burden",
    "bio-expression": "gtex-eqtl eqtl-catalogue bgee human-protein-atlas cellxgene encode",
    "bio-archives": "biostudies-arrayexpress pride proteomexchange metabolights mgnify",
    "bio-clinical": "clinicaltrials ncbi-clinicaltables civic cbioportal",
}


def install(folder, *names):
    return subprocess.run(
        [sys.executable, str(ROOT / "install.py"), str(folder), *names],
        capture_output=True,
    )


def read(path):
    return path.read_text(encoding="utf-8")


class Packages(unittest.TestCase):
    def setUp(self):
        demo = tempfile.TemporaryDirectory()
        self.addCleanup(demo.cleanup)
        self.root = Path(demo.name)

    def test_entry_alone(self):
        result = install(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.root.iterdir()), [self.root / "ask-me"])
        entry = self.root / "ask-me"
        routes = re.findall(r"\[([\w-]+)\]\(([^)]+)\)", read(entry / "SKILL.md"))
        self.assertIn(("生命科学查证", "references/life-sciences.md"), routes)
        routes.remove(("生命科学查证", "references/life-sciences.md"))
        self.assertEqual(len(routes), len(MODES))
        self.assertEqual({name for name, _ in routes}, MODES)
        for name, path in routes:
            self.assertEqual(path, f"references/{name}.md")
            standalone = read(ROOT / "skills" / name / "SKILL.md")
            self.assertEqual(read(entry / path).strip(), standalone.split("---\n", 2)[2].strip())
        ui = read(entry / "agents" / "openai.yaml")
        self.assertIn('display_name: "$Ask-me"', ui)
        self.assertIn("$ask-me ", ui)

    def test_science_coverage_and_installation(self):
        entry = self.root / "entry"
        self.assertEqual(install(entry).returncode, 0)
        references = entry / "ask-me/references"
        guide = read(references / "life-sciences.md")
        catalog = read(ROOT / "life-sciences/README.md")
        rows = re.findall(
            r"^\| `([\w-]+)-skill` \| (\[[^]]+\]\(https://[^)]+\)) \| \[([\w-]+)\]\(([^)]+)\) \|",
            catalog, re.M,
        )
        self.assertEqual(len(rows), 46)
        self.assertEqual(len({key for key, *_ in rows}), 46)
        self.assertEqual({p.parent.name for p in (ROOT / "life-sciences").glob("*/SKILL.md")}, set(SCIENCE))
        routes = re.findall(r"\]\(life-sciences/([\w-]+)\.md\)", guide)
        self.assertCountEqual(routes, list(SCIENCE))
        self.assertIn("不能把请求失败当作零命中", guide)
        for name, keys in SCIENCE.items():
            with self.subTest(name=name):
                dest = self.root / name
                result = install(dest, name)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(list(dest.iterdir()), [dest / name])
                skill = read(dest / name / "SKILL.md")
                self.assertEqual(skill.splitlines()[1], f"name: {name}")
                body = skill.split("---\n", 2)[2].strip()
                self.assertEqual(body, read(references / "life-sciences" / f"{name}.md").strip())
                for phrase in ("公开只读", "不上传", "未核验", "检索日期", "证据类型", "示例"):
                    self.assertIn(phrase, body)
                matched = [(k, link, path) for k, link, group, path in rows if group == name]
                self.assertCountEqual([key for key, _, _ in matched], keys.split())
                for _, link, path in matched:
                    self.assertEqual(path, f"{name}/SKILL.md")
                    self.assertIn("## " + link, body)
                    self.assertIn(link.split("]")[0][1:], guide)
        mixed = self.root / "mixed"
        self.assertEqual(install(mixed, "why", "bio-clinical", "bio-clinical").returncode, 0)
        self.assertEqual({p.name for p in mixed.iterdir()}, {"why", "bio-clinical"})
        self.assertNotEqual(install(mixed, "bio-cohorts", "bio-clinical").returncode, 0)
        self.assertFalse((mixed / "bio-cohorts").exists())

    def test_offline_and_partial_lookup(self):
        smoke = runpy.run_path(str(ROOT / "tests/public_lookup.py"))

        def offline(url):
            raise TimeoutError()

        def partial(url):
            if "pubchem." in url:
                return {"PropertyTable": {"Properties": [{"CID": 2244, "InChIKey": smoke["KEY"]}]}}
            return offline(url)

        for fetch, passed in [(offline, 0), (partial, 1)]:
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertNotEqual(smoke["main"](fetch), 0)
            lines = output.getvalue().splitlines()
            self.assertEqual(sum(line.startswith("VERIFIED ") for line in lines), passed)
            self.assertEqual(sum(line.startswith("UNVERIFIED ") for line in lines),
                             len(smoke["CHECKS"]) - passed)
            self.assertIn("UNVERIFIED ChEMBL TimeoutError", lines)

    def test_skill_guide(self):
        index = read(ROOT / "README.md").split('<a id="quick-reference"></a>')[0]
        groups = [
            ("总入口", "ask-me"), ("需求对齐", "in-your-own-words sharpen reframe"),
            ("结论阐述", "how why show-me-your-work"), ("Agent 分工", "architect arena swarm interrogate"),
            ("持续改进", "correct reflect automate-me no-prose"),
        ]
        expected = [(label, name) for label, names in groups for name in names.split()]
        rows = [line for line in index.splitlines() if line.startswith("|")]
        self.assertEqual(rows[:2], ["| 分类 | 技能 | 什么时候用、会得到什么 |", "| --- | --- | --- |"])
        self.assertEqual(len(rows[2:]), len(expected))
        for row, (label, name) in zip(rows[2:], expected):
            with self.subTest(skill=name):
                category, link, content = (cell.strip() for cell in row.strip("|").split("|"))
                self.assertEqual(category, label)
                target = f"skills/{name}/SKILL.md"
                self.assertEqual(link, f"[{name}]({target})")
                self.assertTrue((ROOT / target).is_file())
                explanation, example = content.split("<br>")
                self.assertRegex(explanation, r"[一-鿿].+，.+。$")
                prefix = "$ask-me " if name == "ask-me" else f"$ask-me 用 {name} "
                self.assertRegex(example, rf"^`{re.escape(prefix)}[^`]+[。？]`$")

    def test_quick_reference(self):
        top = read(ROOT / "README.md").split("## 安装与共存")[0]
        _, quick = top.split('<a id="quick-reference"></a>')
        general, science = quick.split("### 生命科学常问")
        self.assertEqual(set(re.findall(r"\| `\$([a-z-]+)` \|", general)), MODES | {"ask-me"})
        for source in ("PubMed", "PMC", "bioRxiv", "PubChem", "ChEMBL", "BindingDB", "UniProt",
                       "Open Targets", "ClinicalTrials.gov"):
            self.assertIn(source, science)
        for row in quick.splitlines():
            if row.startswith("| ") and not row.startswith(("| ---", "| 我想")):
                _, goal, prompt, shortcut, result, _ = row.split("|")
                self.assertTrue(goal.strip() and shortcut.strip() and result.strip())
                self.assertRegex(prompt.strip(), r"^`\$ask-me .+`$")

    def test_staged_upgrade_and_rollback(self):
        active = self.root / "skills" / "ask-me"
        active.mkdir(parents=True)
        old = active / "SKILL.md"
        old.write_bytes(b"previous entry")
        stage = self.root / "stage"
        backup = self.root / "backup"
        self.assertNotEqual(install(active.parent).returncode, 0)
        self.assertEqual(install(stage).returncode, 0)
        self.assertEqual(old.read_bytes(), b"previous entry")
        active.rename(backup)
        (stage / "ask-me").rename(active)
        self.assertIn("life-sciences.md", read(old))
        self.assertTrue((active / "references/life-sciences.md").is_file())
        active.rename(stage / "ask-me")
        backup.rename(active)
        self.assertEqual(old.read_bytes(), b"previous entry")
        self.assertEqual(list(active.iterdir()), [old])

    def test_individual_and_full_install(self):
        for name in sorted(MODES):
            dest = self.root / name
            result = install(dest, name)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(list(dest.iterdir()), [dest / name])
            self.assertTrue((dest / name / "SKILL.md").is_file())
        dest = self.root / "full"
        result = install(dest, "all")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in dest.iterdir()}, MODES | {"ask-me"})
        for folder in dest.iterdir():
            skill = read(folder / "SKILL.md")
            self.assertEqual(skill.splitlines()[1], f"name: {folder.name}")
            self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertTrue(skill.split("---\n", 2)[2].strip())

    def test_conflict_and_bad_name(self):
        old = self.root / "how" / "SKILL.md"
        old.parent.mkdir()
        old.write_bytes(b"existing")
        for args in [("all",), ("ask-me", "../outside"), ("Ask-me",)]:
            self.assertNotEqual(install(self.root, *args).returncode, 0)
            self.assertEqual(old.read_bytes(), b"existing")
            self.assertEqual(list(self.root.iterdir()), [old.parent])
        self.assertEqual(install(self.root).returncode, 0)
        self.assertEqual(old.read_bytes(), b"existing")


if __name__ == "__main__":
    unittest.main()
