# BCI Group Project — T6 Cognitive-State Monitoring

Group workspace for a university **Brain–Computer Interaction (BCI)** course, Semester 2026/2027-1.

- **Assignment 1** — Technical Research Report (literature review), due **Week 8**: [`assignment-1/`](assignment-1/)
- **Assignment 2** — continues from Assignment 1 (brief not released yet): [`assignment-2/`](assignment-2/)

**Topic:** T6 – Cognitive-State Monitoring (attention, mental workload, fatigue, concentration, vigilance)
**Approval status:** ☐ pending  ☐ approved by lecturer on ____

**Review papers:**
[1] Zhou et al. 2022 (IEEE TCDS) ·
[2] Borghini et al. 2014 (Neurosci. Biobehav. Rev.) ·
[3] Kingphai & Moshfeghi 2025 (IEEE TCDS). Full citations: [`assignment-1/literature/references.md`](assignment-1/literature/references.md)

## Team

| # | Name | GitHub username | Main responsibility (Assignment 1) |
|---|------|-----------------|------------------------------------|
| 1 | | | Lead / editor — Abstract, I, II, VII, references |
| 2 | | | III Taxonomy + neurophysiological markers |
| 3 | | | IV Technical mapping (pipeline, classical ML, evaluation) |
| 4 | | | IV Deep learning + V Comparison + VI Challenges |

Full role split, timeline and meeting log: [`assignment-1/team-plan.md`](assignment-1/team-plan.md)

## Repository map

```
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
├── report/outline.md          Part B skeleton (sections I–VII, owners, marks)
├── presentation/plan.md       Part C slide plan and speaking roles
└── reflections/TEMPLATE.md    Part D headings only (reflections stay OFF this repo)
assignment-2/                  placeholder until the brief is released
```

## Ground rules (this repository is PUBLIC)

1. **No personal data.** Do not commit matric numbers, phone numbers, IC numbers or private emails. Names in the submitted documents go only in the copies we hand in.
2. **No copyrighted PDFs.** Papers and lecture notes are blocked by `.gitignore`. Share them on the group drive. The repo only holds citations and DOIs. (Exception: [3]'s accepted manuscript is CC BY 4.0 and can be linked freely.)
3. **No lecturer materials.** Do not upload the assignment brief, slides or marking schemes. Our own summary is enough.
4. **Individual work stays private.** Part D reflections are individual and graded, so keep them in your own drive, not here (blocked by `.gitignore`).
5. **Every claim needs a source and a page/section number** in the notes, e.g. `[1, p.807]`. Made-up references, uncited copying and unsupported claims are penalised.
6. **AI-tool use:** the starter notes here were drafted with AI assistance from the papers. Treat them as reading aids: check each statement against the paper, rewrite in your own words, and follow the course AI-use policy.
7. **Academic integrity:** this repo is public to show our process. Students from other groups must not copy it; cite it if you use it.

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
