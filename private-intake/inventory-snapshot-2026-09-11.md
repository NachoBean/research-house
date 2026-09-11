# Filesystem Inventory Snapshot

_Inventory date: 2026-09-11_

## Coverage

The read-only inventory recorded **7,277 files** from the eight approved source locations. It hashed **1,140 document-like files** for exact duplicate detection and found **208 duplicate-content groups**. No source file was moved, renamed, edited, or deleted.

The path supplied as `D:\JY\_Research` did not exist. The existing `D:\JY_Research` archive was inventoried instead.

## Source scale

| Source | Files | Approximate size | Initial interpretation |
|---|---:|---:|---|
| `D:\JY_Research` | 107 | 232 MB | Concentrated research library; highest first-pass value |
| `D:\LexarMemoryStick` | 785 | 15.9 GB | Experimental data, media, code, and legacy project material |
| `D:\NET` | 3,370 | 15.0 GB | Thesis materials plus many generated or software-support files |
| `D:\New project` | 1,014 | 768 MB | Current organized academic and research workspace |
| `D:\ProfessorYost` | 34 | 258 MB | Teaching materials |
| `D:\ResearchWorkbook` | 131 | 3.8 MB | Existing methods/application website source |
| `D:\Thesis_Data_All` | 1,809 | 46.2 GB | Primarily participant and experimental data |
| `D:\z_DONOTTOUCH` | 27 | 226 MB | Protected thesis reference set |

Counts and sizes are snapshots and will change as the external archive changes.

## Literature findings

- 304 PDF copies were found across the archive.
- Hashing reduced those copies to 143 unique PDF contents.
- 90 PDF-content groups occur in more than one location; 251 PDF copies belong to those repeated groups.
- The conservative literature queue currently contains 215 PDF copies representing 123 unique contents.
- `D:\JY_Research\Lit_Rev` contains 104 PDFs: 63 behavioral, 29 fractal, 9 human-factors, 2 neuroscience, and 1 methods paper.
- Existing named researcher folders include Esther Thelen, Mark Shelhamer, Bruce West, Korosh Mahmoodi, Nicola Piccinini, Guy Van Orden, Nicholas Stergiou, and Eric-Jan Wagenmakers.

Exact duplication does not imply that redundant files should be deleted. It is used only to prevent repeated analysis and to identify possible canonical versions.

## Privacy classification

The inventory conservatively classified material before content inspection:

- participant, raw-data, tracking, media, and instrument files remain private research data;
- the entire `z_DONOTTOUCH` location remains protected reference material;
- teaching files require private review before adaptation;
- generated websites, software assets, and caches are not knowledge sources merely because they contain text; and
- every potential public item remains `private-review-required` until deliberately curated.

## Local working indexes

Detailed path-level inventories, content hashes, duplicate groups, and the literature review queue are stored under `private-intake/generated/`. This directory is intentionally excluded from Git and from the public website because paths and filenames may contain sensitive context.

## Next active batch

Begin with the 104 PDFs in `D:\JY_Research\Lit_Rev`. Analyze each unique content once, starting with already named researcher folders, then classify the unassigned papers by broad question and perspective. Article-level records should be created privately before any public synthesis is written.
