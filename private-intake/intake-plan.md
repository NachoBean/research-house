# Research Archive Intake Plan

_Started: 2026-09-11_

## Source locations

| Source | Initial role | Handling rule |
|---|---|---|
| `D:\JY_Research` | Primary literature, methods, analysis, and research data | Highest-priority knowledge intake; data remains private |
| `D:\LexarMemoryStick` | Experimental data, code, media, and legacy project material | Preserve as private evidence and provenance |
| `D:\NET` | Thesis analyses, outputs, documents, and copied software assets | Separate authored research from generated/vendor files |
| `D:\New project` | Current organized academic and research workspace | Prefer current canonical versions where established |
| `D:\ProfessorYost` | Teaching materials and instructional system | Private review before any adaptation for students |
| `D:\ResearchWorkbook` | Existing public application and method-guide source | Map to Applications; avoid duplicating generated site files |
| `D:\Thesis_Data_All` | Study data, code, articles, and outputs | Participant-level material is never public-facing |
| `D:\z_DONOTTOUCH` | Protected thesis and working-document reference set | Read-only reference; never reorganize or modify |

The originally supplied path `D:\JY\_Research` was not present. The existing archive is `D:\JY_Research` and is used for this intake.

## First-pass routing

| Material | Private destination | Possible public contribution |
|---|---|---|
| Scholarly articles | Expert Library and evidence records | Citations, lawful access links, verified article analyses |
| Researcher collections | Researcher profiles | Questions, intellectual portraits, research programs |
| Methods and analysis code | Private methods evidence | Curated walkthroughs in Applications |
| Thesis prose and synthesis | Private provenance record | Carefully attributed concepts or examples after review |
| Experimental data | Restricted private evidence | Aggregate, de-identified findings only after deliberate approval |
| Teaching materials | Private instructional archive | Newly written student explanations where appropriate |
| Personal, administrative, or protected files | No website destination | None by default |
| Generated websites, caches, and vendor assets | Exclude from knowledge ingestion | None; retain only as implementation dependencies |

## Public release gates

Every public contribution must pass all of the following:

- relevance to a defined question, perspective, researcher, experiment, or application;
- content-level inspection rather than filename inference;
- source and version provenance;
- copyright and lawful-access review;
- separation of source claims, assessment, speculation, and personal thought;
- removal of participant information, private paths, and unpublished working material; and
- an explicit curation step into `public-site/dist`.

## Processing order

1. `D:\JY_Research\Lit_Rev` — build the literature and researcher index.
2. `D:\JY_Research\Method` and relevant Research Workbook sources — build the method map.
3. Current thesis articles and synthesis documents — connect evidence to broad questions.
4. Analysis code and aggregate outputs — identify defensible application examples.
5. Teaching materials — identify explanations that can be rewritten for multiple levels.
6. Raw data, media, administrative, and protected materials — provenance only unless a later task specifically requires them.
