# Part B — Final Report Outline (50 marks)

**Full first draft: [`report-draft.md`](report-draft.md)** (all sections I–VII, Tables I–VI, Figs. 1–2 in [`figures/`](figures/)). Each owner now checks and rewrites their own sections in that file (owners below), then M1 rebuilds the Word copy:

```powershell
pip install python-docx
python tools/md_to_docx.py assignment-1/report/report-draft.md ..\Drafts\A1-PartB-Report.docx
```

Build the Word copy **outside the repo** (names and matric numbers go only there). No page limit, but the lecturer asked us not to overdo it: keep the final report at about 10–12 pages (the draft is about 11). When rewriting, replace text rather than add to it.

**Working title (draft):** *EEG-Based Cognitive-State Monitoring for Passive Brain–Computer Interfaces: A Review of Neurophysiological Markers and Machine-Learning Methods*

**Keywords (4–6):** passive brain–computer interface; EEG; mental workload; mental fatigue; drowsiness; machine learning

| § | Section | Owner | Rubric link | Must contain | Main sources |
|---|---------|-------|-------------|--------------|--------------|
| – | Title, Abstract, Keywords | M1 | Writing (3) | 150–250-word summary of scope, method, key findings, gaps | all |
| I | Introduction | M1 | Background (5) | What T6 is; passive BCI; why it matters (safety stats); review questions (RQ list below) | [2] pp.59–61; [1] p.799; [3] §I |
| II | Review Scope and Paper Selection | M1 | Background / Writing | The 3 reviews, why chosen, Q1 evidence, citation chain [2] → [1] → [3], narrative vs systematic, scope limits (workload-heavy) | `literature/`, `analysis/comparison-matrix.md` Table A |
| III | Research Taxonomy | M2 | **Taxonomy (12)** | Figure + paragraph per branch in our own words + why this structure | `taxonomy/` |
| IV | Technical Literature Mapping | M3 (+M4 for DL) | **Technical mapping (12)** | Signals and markers; paradigms and datasets; preprocessing; features; selection; models; evaluation measures; applications | notes files |
| V | Comparison and Discussion | M4 | **Comparison (10)** | Comparison table(s); strengths/limits; fairness of reported results; 2012 → 2021 change | `analysis/comparison-matrix.md` |
| VI | Trends, Challenges and Future Work | M4 | **Gaps (8)** | Trends; ≥3 challenges each with citations; ONE research question + study design | `analysis/challenges-and-gaps.md` |
| VII | Conclusion | M1 | Writing | Strongest findings + what remains unsolved | all |
| – | References | M1 | Writing (3) | Numbered IEEE style; every in-text citation matches | `literature/references.md` |

## Review questions for §I (draft — agree as group)

1. Which cognitive states are monitored, and which neurophysiological markers reflect them?
2. What processing pipelines and recognition models are used, and how do they compare?
3. How are results evaluated, and how comparable are the reported accuracies?
4. What challenges prevent real-world deployment, and what research could address them?

## Suggested §IV sub-structure

- IV-A Brain and physiological signals (EEG bands, EOG, HR) — M2 input
- IV-B Experimental paradigms and public datasets
- IV-C Preprocessing
- IV-D Feature extraction and selection
- IV-E Classical machine learning
- IV-F Deep learning — M4
- IV-G Evaluation measures and validation
- IV-H Applications (driving, aviation, ATC, education)

## Figures and tables plan

| No. | Item | Section | Owner |
|-----|------|---------|-------|
| Fig. 1 | Generic passive-BCI monitoring pipeline (our own drawing) | I or IV | M3 |
| Fig. 2 | Final taxonomy | III | M2 |
| Table I | Neurophysiological markers per state (our summary of [2] Table 1, cited) | IV-A | M2 |
| Table II | Public datasets (from [1] Table I, cited) | IV-B | M1 |
| Table III | Paper-level comparison matrix | V | M4 |
| Table IV | Approach-level comparison (features / models / evaluation) | V | M4 |
| Table V | Challenges with supporting evidence | VI | M4 |

Remember: our own drawings only, or cite as "adapted from [x]". Do not paste figures from the PDFs.
