# BCI Group Project — T6 Cognitive-State Monitoring

Group workspace for the **Brain–Computer Interaction (BCI)** course, Semester 2026/2027-1 (UTM KL).

- **Assignment 1** — Technical Research Report (literature review), due **Week 8**: [`assignment-1/`](assignment-1/)
- **Assignment 2** — continues from Assignment 1 (brief not released yet): [`assignment-2/`](assignment-2/)

**Topic:** T6 – Cognitive-State Monitoring (attention, mental workload, fatigue, concentration, vigilance)
**Approval status:** ☐ pending  ☐ approved by lecturer on ____

## Team

| # | Name | Matric no. | GitHub username | Main responsibility (Assignment 1) |
|---|------|-----------|-----------------|------------------------------------|
| 1 | | | | Lead / editor — Abstract, I, II, VII, references |
| 2 | | | | III Taxonomy + neurophysiological markers |
| 3 | | | | IV Technical mapping (pipeline, classical ML, evaluation) |
| 4 | | | | IV Deep learning + V Comparison + VI Challenges |

Full role split, timeline and meeting log: [`assignment-1/team-plan.md`](assignment-1/team-plan.md)

## Repository map

```
assignment-1/
├── README.md                  brief summary, rubric, submission checklist
├── team-plan.md               roles, timeline, meeting log
├── part-A-progress-draft.md   Part A checkpoint (topic, 2 papers, why, first taxonomy)
├── literature/
│   ├── references.md          full citations (IEEE style), BibTeX, Q1 verification
│   ├── zhou2022-notes.md      reading notes with page numbers
│   └── borghini2014-notes.md  reading notes with page numbers
├── taxonomy/taxonomy-v1.md    research map (diagram + evidence for each branch)
├── analysis/
│   ├── comparison-matrix.md   paper-level and approach-level comparison
│   └── challenges-and-gaps.md evidence-based challenges + candidate research questions
├── report/outline.md          Part B skeleton (sections I–VII, owners, marks)
├── presentation/plan.md       Part C slide plan and speaking roles
└── reflections/TEMPLATE.md    Part D 2-page reflection headings (each member writes their own)
assignment-2/                  placeholder until the brief is released
```

## Ground rules

1. **Repo stays PRIVATE.** It holds our unsubmitted work; other groups must not be able to copy it.
2. **No PDFs of papers or lecture notes in the repo** (blocked by `.gitignore`). The IEEE and Elsevier PDFs are licensed to UTM for personal use only — share them through the group drive instead. The repo only holds citations and DOIs.
3. **Every claim needs a source and a page number** in the notes (`[Zhou, p.807]`). Made-up references, uncited copying and unsupported claims are penalised (brief §9).
4. **AI-tool use:** the starter notes in this repo were drafted with AI assistance from the two PDFs. Treat them as reading aids: check each statement against the paper, rewrite in your own words, and follow the course AI-use policy before anything goes into a submission.
5. **One owner per file section**, everyone reviews. Open an Issue for each task; reference it in commits (`#3`).

## How to contribute

**Option A — browser only (no install):** open a file on GitHub → pencil icon → edit → *Commit changes* → choose *Create a new branch* → *Propose changes* → open a Pull Request and ask a teammate to review.

**Option B — git on your laptop:**

```powershell
git clone <repo-url>
cd BCI-Group-Project
git switch -c m3-feature-section      # one branch per task
# ...edit files...
git add -A
git commit -m "Add feature-extraction notes (#5)"
git push -u origin m3-feature-section  # then open a Pull Request on GitHub
```

Pull before you start each session (`git pull`) to avoid conflicts.
