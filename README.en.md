# $Ask-me

[简体中文](README.md) · **English**

[Choose a skill](#choosing-among-the-15-skills) · [Quick reference](#quick-reference) · [Life science questions](#life-science-questions) · [All 46 lookups](life-sciences/README.md) · [Installation](#installation-and-upgrades)

The only command you need to remember is `$ask-me`. For simple tasks, just ask “What’s 6 times 7?” To pick a specific approach, copy a prompt below. All the `$ask-me` prompts work with just the `ask-me` folder installed.

Say **plan only** to stop at a proposal without querying databases or assigning tasks. Say **you may delegate and execute** to let the agent split up the work and carry it out. Delegation requires permission and the right tools. Otherwise, one agent works through the tasks in sequence and says so.

## Choosing among the 15 skills

Click a skill to read its instructions. Prices in the examples are in Chinese yuan (¥).

| Category | Skill | When to use it and what you get |
| --- | --- | --- |
| Start here | [ask-me](skills/ask-me/SKILL.md) | Unsure which skill to use? Describe the outcome. The agent picks an approach and delivers the result or flags a critical gap.<br>`$ask-me Make a spending table by category for tea at ¥12 and a book at ¥30.` |
| Clarify requirements | [in-your-own-words](skills/in-your-own-words/SKILL.md) | Check understanding before work starts. Get a restatement of the goal and scope with an example of what would pass.<br>`$ask-me Use in-your-own-words to restate this requirement only. Deduplicate by order ID and keep the latest record.` |
| Clarify requirements | [sharpen](skills/sharpen/SKILL.md) | Turn a vague request into a brief you can hand off, with inputs, deliverables and acceptance criteria.<br>`$ask-me Use sharpen to turn “organize the refund records” into a task I can assign.` |
| Clarify requirements | [reframe](skills/reframe/SKILL.md) | Question a proposed approach. Keep the goal, ask a new question from a specialist’s perspective and get a way to test it.<br>`$ask-me Use reframe to rethink “How can more reminders reduce missed check-ins?” from a UX perspective.` |
| Explain results | [how](skills/how/SKILL.md) | Trace one input through a process. See which conditions apply, what changes at each step and how the result follows.<br>`$ask-me Use how to walk through ¥99 and ¥100 orders. Orders of ¥100 or more get ¥20 off.` |
| Explain results | [why](skills/why/SKILL.md) | Investigate a decision using records from the time. Separate documented reasons, plausible explanations and gaps in the evidence.<br>`$ask-me Use why to assess whether an average order of ¥90 explains the ¥100 discount threshold.` |
| Explain results | [show-me-your-work](skills/show-me-your-work/SKILL.md) | Help someone verify a result. Get the sources, actions taken, checks performed and steps to reproduce them.<br>`$ask-me Use show-me-your-work to check order A. It cost ¥120 before a ¥20 discount on orders of ¥100 or more. I paid ¥100.` |
| Coordinate agents | [architect](skills/architect/SKILL.md) | Design a handoff between components. Identify who can change each record and get a draft interface with failure handling.<br>`$ask-me Use architect to design how orders deduct stock from inventory. Account for retries.` |
| Coordinate agents | [arena](skills/arena/SKILL.md) | Compare independent solutions to the same problem against shared criteria. Get a recommendation with reasons, or learn why none qualify.<br>`$ask-me Use arena to choose delivery within two days. A takes three days for ¥30. B takes one day for ¥40.` |
| Coordinate agents | [swarm](skills/swarm/SKILL.md) | Split one deliverable into tasks. Get dependencies, an owner for the final merge and checks for the combined result.<br>`$ask-me Use swarm to plan how to process 60 comments in batches for one report. Plan only.` |
| Coordinate agents | [interrogate](skills/interrogate/SKILL.md) | Test an existing claim against primary evidence and counterexamples. Get confirmed issues, their impact and steps to verify them.<br>`$ask-me Use interrogate to check “All parcels were signed for.” A was signed for. B is still in transit.` |
| Improve workflows | [correct](skills/correct/SKILL.md) | Stop a recurring error at the earliest point you can catch it. Get a proposed check and regression tests.<br>`$ask-me Use correct to suggest safeguards after two imports dropped leading zeros from IDs. Advice only.` |
| Improve workflows | [reflect](skills/reflect/SKILL.md) | Review a finished task to learn what caused rework. Get a suggested change to a skill, where it belongs and how to test it.<br>`$ask-me Use reflect to review the rework caused by missing the currency. Propose edits only.` |
| Improve workflows | [automate-me](skills/automate-me/SKILL.md) | Turn authorized examples into a reusable draft workflow. Identify exceptions and decisions that need human judgment.<br>`$ask-me Use automate-me to draft a workflow from just these cases. We filed an invoice when the ID matched and returned one when it didn’t.` |
| Improve workflows | [no-prose](skills/no-prose/SKILL.md) | Shorten repetitive rules while keeping thresholds, exceptions and prohibitions intact.<br>`$ask-me Use no-prose to shorten “Amounts over ¥500 need approval. Travel always needs approval. Never sign for someone else.”` |

## Quick reference

Copy the second column to use `$ask-me` alone. The shortcuts in the third column require the corresponding standalone skills. For life science queries, name the sources you want in the prompt.

| Goal | Copy this prompt | Optional shortcut | Expected result |
| --- | --- | --- | --- |
| Get a direct answer | `$ask-me Add 2, 3 and 4. Just the answer.` | `$ask-me` | 9 |
| Confirm understanding | `$ask-me Restate the goal and stop. Deduplicate sign-ups by email and discard phone numbers.` | `$in-your-own-words` | Goal and acceptance criteria, with no data processing |
| Write a brief | `$ask-me Turn “organize the interviews” into a task I can assign. Leave unknowns blank.` | `$sharpen` | Instructions, deliverables and acceptance criteria |
| Change perspective | `$ask-me Rephrase “How can we make the button brighter?” from an accessibility perspective.` | `$reframe` | A question you can test by checking how easily people spot the button |
| Trace a process | `$ask-me Shipping is free from ¥50 and costs ¥5 below that. Walk through orders of ¥49 and ¥50.` | `$how` | The applicable rule and totals of ¥54 and ¥50 |
| Investigate a decision | `$ask-me The record only says the threshold changed to 50. Can we tell why 50 was chosen?` | `$why` | What the record confirms and what remains unknown |
| Define an interface | `$ask-me Design an interface between library loans and inventory that prevents double deductions.` | `$architect` | Who updates stock, how retries work and what to test on failure |
| Compare options | `$ask-me Delivery must take at most two days. Compare ¥80 for three days with ¥90 for one day.` | `$arena` | The second option wins on the deadline |
| Plan the work | `$ask-me Merge two surveys by ID and preserve conflicting answers. Plan only.` | `$swarm` | Work split, one merge owner and checks. No tasks assigned |
| Delegate and deliver | `$ask-me You may delegate and execute. Sum group A (2, 3) and group B (4, 5), then combine the totals.` | `$swarm` | 5, 9 and 14, plus how the work was done |
| Check a claim | `$ask-me Check “All orders are paid.” Order 7 is unpaid and order 8 is paid.` | `$interrogate` | Order 7 as a counterexample |
| Prevent a repeat | `$ask-me We keep treating zero amounts as missing. Suggest a fix and regression tests.` | `$correct` | Separate tests for zero and missing values |
| Review a task | `$ask-me We wrote kilograms instead of grams. Review what happened and only propose changes to the skill.` | `$reflect` | Suggested wording, location and checks. No file edits |
| Extract a workflow | `$ask-me Use only these two examples to draft a process. Archive matching IDs and return mismatches.` | `$automate-me` | Both branches and the limits of the examples |
| Shorten rules | `$ask-me Shorten this rule. Review amounts over ¥100 and all refunds. Never pay automatically.` | `$no-prose` | The cutoff, refund exception and payment restriction |
| Document a check | `$ask-me Sample A contains 2, 3 and 4. Give me a total I can verify.` | `$show-me-your-work` | Source, calculation and total of 9 |

### Life science questions

| Goal | Copy this prompt | Optional scope | Expected result |
| --- | --- | --- | --- |
| Locate a paper | `$ask-me Find the title and DOI for PMID 31452104. Check whether PMC has the full text.` | PubMed and PMC only | Citation, full-text availability and any gaps |
| Compare original studies | `$ask-me Find two human studies on caffeine and sleep from 2023 through 2025. Compare their designs.` | PubMed only | Search scope, PMIDs, designs, findings and limitations |
| Track a preprint | `$ask-me Check the versions of bioRxiv DOI 10.1101/2021.03.31.437664 and look for a journal article.` | bioRxiv only | Dates, versions and publication links without double counting |
| Match a compound | `$ask-me Do PubChem CID 2244 and CHEMBL25 describe the same structure?` | Compare the full InChIKey | Both identifiers, a structure comparison and any differences |
| Check measured activity | `$ask-me Find measurements for aspirin against human PTGS1 in BindingDB and ChEMBL. Group by metric.` | Sourced measurements only | Original values, units, assay details, sources and missing fields |
| Check a disease association | `$ask-me Verify human APP in UniProt, then check Open Targets for evidence linking it to Alzheimer’s disease.` | Separate genetic and drug evidence | Accession, disease ID, evidence and limitations |
| Check predictions | `$ask-me Use human APP annotations in UniProt to illustrate experimental support versus computational predictions.` | P05067 only | Evidence labels, references and explicit gaps |
| Check a trial | `$ask-me Check the status, primary outcomes and last update of NCT04280705. Have results been posted?` | ClinicalTrials.gov only | Separate registration details, completion status and posted results |

The [life sciences directory](life-sciences/README.md) covers 46 public lookups across 11 areas, including literature, molecules, structures, population studies, gene expression and omics datasets. The entry skill reads the [built-in index](skills/ask-me/references/life-sciences.md) and the relevant guides on demand.

Online queries are read-only and use public information. Answers include source links, identifiers, retrieval dates and evidence types. Experimental findings, predictions and associations are reported separately. If a source is unavailable or the agent is offline, it gives the search criteria and flags what it couldn’t verify. Private material stays local.

## Installation and upgrades

Choose **Code → Download ZIP** on GitHub and extract the archive, or clone the repository. Open the repository root. Check which skills your client already loads and where they come from.

- **Install just the entry skill.** Copy the entire [skills/ask-me](skills/ask-me) folder into your client’s skills directory, including `references/`. Ask `$ask-me` to “use why” to select the built-in version.
- **Use standalone commands.** Copy individual folders from [skills](skills) as needed. For example, install `why` to use `$why` directly. Each skill works on its own.
- **Avoid name conflicts.** Don’t overwrite existing skills or load two copies with the same name. If a specialist skill conflicts, install just `ask-me`. If `ask-me` itself conflicts, disable the old copy by source in your client and move it to a backup location outside all scanned directories, or use an isolated environment.

Alternatively, run one of these commands from the repository root with Python 3.9 or later. Replace `~/.agents/skills` with the user-level skills directory for your client. If any requested name already exists at the destination, the installer stops before copying anything. It can’t check other directories your client scans.

```sh
python install.py ~/.agents/skills
python install.py ~/.agents/skills why swarm
python install.py ~/.agents/skills all
python install.py ~/.agents/skills bio-literature bio-compounds
```

The first command installs only `ask-me`. The second installs `why` and `swarm`. The `all` option installs the 15 core skills. The last command adds the optional standalone commands `$bio-literature` and `$bio-compounds`. You can also copy individual folders from [life-sciences](life-sciences/). The entry skill already covers the same sources.

Reload skills or start a new session. Check the names and paths in your client. Try `$ask-me Restate this goal in one sentence. Summarize this week’s spending by category without listing individual purchases.` Expect a single sentence restating the goal.

**To upgrade**, install a test copy outside the directories your client scans. Check the new folder and compare any local customizations before you replace the old version. Move the entire old `ask-me` folder to a backup location outside the scan paths, put the new folder in its place, reload and test. To roll back, move the new copy out and restore the backup. Leave unchanged standalone skills in place. Replacing `SKILL.md` alone can leave the bundled guides out of date.

Your client may display `$Ask-me`. Use lowercase `$ask-me` to invoke it. Installation leaves permissions and disabled-skill settings unchanged.

## Three worked examples

These sample answers illustrate how the skills respond. The skills don’t provide parallel execution tools or grant extra permissions.

### Clarify requirements

> `$ask-me Summarize orders by month. Include only amounts paid. The table has order dates and payment receipt dates. Confirm which date to use first.`

**Sample answer**

You want the total paid each month, excluding unpaid orders. The date matters for payments that cross a month boundary. If someone placed an order for ¥80 in March and the payment arrived in April, should I count it in March or April?

### Explain a decision

> `$ask-me Why did the weekly report move to Monday? Change request A only says “Move to Monday.” Log B shows that data loads on Sunday night.`

**Sample answer**

The reason is still unknown. Request A confirms the change. Log B supports the idea that the team wanted to wait for the data, but the new schedule could also reflect a regular meeting. Approval notes or meeting minutes from the time could distinguish those explanations.

### Coordinate agents

> `$ask-me Turn 20 comments into a list of themes and a count table. Give me the work plan only. Count each comment once.`

**Sample answer**

The lead assigns IDs 01–20 and defines the categories. Reviewer A labels the first ten comments and reviewer B the last ten. Each returns the ID, theme and original text. The lead alone merges the results, resolves disagreements against the text and rules, and marks unresolved cases as pending.

Check that each ID appears exactly once and that all counts, including pending items, add up to 20. A single agent can process both batches in sequence and then merge them. No work has been delegated.

## Verification

Run `python tests/check.py` offline to check entry-only and standalone installations, upgrades, name conflicts, references, coverage and offline behavior. Use the [scenario checklist](tests/scenarios.md) to evaluate responses in your client. The optional `python tests/public_lookup.py` check uses fixed public identifiers to verify live records and requires internet access.
