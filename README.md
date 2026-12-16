# BCI Group Project — T6 Cognitive-State Monitoring

Group workspace for a university **Brain–Computer Interaction (BCI)** course, Semester 2026/2027-1.

- **Assignment 1** — Technical Research Report (literature review), due **Week 8**: [`assignment-1/`](assignment-1/)
- **Assignment 2** — explain and implement EEG signal processing on the PhysioNet EEG dataset and establish baseline results: [`assignment-2/`](assignment-2/)
- **Final PMA** — improve on the baseline with alternative methods and compare: [`final-pma/`](final-pma/)

**Topic:** T6 – Cognitive-State Monitoring (attention, mental workload, fatigue, concentration, vigilance)
**Approval status:** ☐ pending  ☐ approved by lecturer on ____

**Review papers:**
[1] Zhou et al. 2022 (IEEE TCDS) ·
[2] Borghini et al. 2014 (Neurosci. Biobehav. Rev.) ·
[3] Kingphai & Moshfeghi 2025 (IEEE TCDS). Full citations: [`assignment-1/literature/references.md`](assignment-1/literature/references.md)

## Team

| # | Name | GitHub username | Assignment 1 | Assignment 2 |
|---|------|-----------------|--------------|--------------|
| 1 | | | Lead / editor — Abstract, I, II, VII, references | Lead — dataset, loading, visualisation, report assembly |
| 2 | | | III Taxonomy + neurophysiological markers | Preprocessing — detrend, notch, band-pass, spectra |
| 3 | | | IV Technical mapping (pipeline, classical ML, evaluation) | Epochs + features — band power, CSP |
| 4 | | | IV Deep learning + V Comparison + VI Challenges | Classification + evaluation — LDA, CV, chance level |

Full role splits, timelines and meeting logs: [`assignment-1/team-plan.md`](assignment-1/team-plan.md), [`assignment-2/team-plan.md`](assignment-2/team-plan.md)

## Repository map

```
TASKS.md                       who does what (M1–M4), all assignments on one page
tools/md_to_docx.py            turns a Markdown draft into an article-style Word file
assignment-1/
├── README.md                  brief summary, marks, submission checklist
├── team-plan.md               roles, timeline, meeting log
├── part-A-progress-draft.md   Part A checkpoint (topic, papers, why, first taxonomy)
├── literature/
│   ├── references.md          full citations (IEEE style), BibTeX, Q1 verification
│   ├── zhou2022-notes.md      reading notes with page numbers
│   ├── borghini2014-notes.md  reading notes with page numbers
│   └── kingphai2025-notes.md  reading notes with section numbers
├── taxonomy/taxonomy-v1.md    research map (diagram + evidence for each branch)
├── analysis/
│   ├── comparison-matrix.md   paper-level and approach-level comparison
│   └── challenges-and-gaps.md evidence-based challenges + candidate research questions
├── report/
│   ├── outline.md             Part B skeleton (sections I–VII, owners, marks)
│   ├── report-draft.md        Part B full first draft (to be checked + rewritten by owners)
│   └── figures/               Fig. 1 pipeline, Fig. 2 taxonomy + make_figures.py
├── presentation/
│   ├── plan.md                Part C slide plan and speaking roles
│   └── build_slides.py        builds the draft deck (14 slides, speaker notes)
└── reflections/TEMPLATE.md    Part D headings only (reflections stay OFF this repo)
assignment-2/
├── README.md                  what was asked, pipeline, headline results, how to run
├── dataset.md                 PhysioNet EEGMMIDB facts, runs/labels, citation
├── team-plan.md               roles, tasks, timeline
├── methods/pipeline-explained.md  every processing step explained (+ oral questions)
├── report/m1-sections.md      report draft: intro, dataset, raw signals, conclusion (M2–M4 add theirs)
├── code/                      Python pipeline (MNE + scikit-learn)
├── results/                   baseline tables + figures
└── data/                      EEG files (NOT committed; see assignment-2/README.md)
final-pma/README.md            ideas + fair-comparison rules for the final project
```

## Ground rules (this repository is PUBLIC)

1. **No personal data.** Do not commit matric numbers, phone numbers, IC numbers or private emails. Names in the submitted documents go only in the copies we hand in.
2. **No copyrighted PDFs.** Papers and lecture notes are blocked by `.gitignore`. Share them on the group drive. The repo only holds citations and DOIs. (Exception: [3]'s accepted manuscript is CC BY 4.0 and can be linked freely.)
3. **No lecturer materials.** Do not upload the assignment brief, slides or marking schemes. Our own summary is enough.
4. **Individual work stays private.** Part D reflections are individual and graded, so keep them in your own drive, not here (blocked by `.gitignore`).
5. **Every claim needs a source and a page/section number** in the notes, e.g. `[1, p.807]`. Made-up references, uncited copying and unsupported claims are penalised.
6. **AI-tool use:** the starter notes, code and explanations here were drafted with AI assistance (from the papers and the lecturer's examples). Treat them as learning aids: check each statement, make sure you can run and explain every line of code, rewrite in your own words, and follow the course AI-use policy.
7. **Academic integrity:** this repo is public to show our process. Students from other groups must not copy it; cite it if you use it.
8. **No EEG data in git.** Recordings and processed arrays are blocked by `.gitignore`. Everyone keeps their own copy under `assignment-2/data/`. The lecturer's example programs stay on the group drive too (rule 3).

## How to contribute

**Option A — browser only (no install):** open a file on GitHub → pencil icon → edit → *Commit changes* → choose *Create a new branch* → *Propose changes* → open a Pull Request and ask a teammate to review.

**Option B — git on your laptop:**

```powershell
git clone https://github.com/<owner>/BCI-Group-Project.git
cd BCI-Group-Project
git switch -c m3-feature-section      # one branch per task
# ...edit files...
git add -A
git commit -m "Add feature-extraction notes (#5)"
git push -u origin m3-feature-section  # then open a Pull Request on GitHub
```

Pull before you start each session (`git pull`) to avoid conflicts. Open one Issue per task and mention it in commits (`#3`).
