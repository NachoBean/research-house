# Publication Boundary

Research House has two deliberately separate layers.

## Backstage: private by default

Everything outside `public-site/dist/` belongs to the private working system. This includes:

- conversation-derived notes and thought history;
- tentative theoretical connections;
- experimental design drafts;
- researcher source records and unfinished analyses;
- local archive paths; and
- PDFs whose redistribution rights have not been established.

Backstage material may inform a public page, but it is never published automatically.

## Front stage: eligible for public review

Only files deliberately placed in `public-site/dist/` are candidates for publication. Before any public release, they should be reviewed for:

- accuracy and adequate citation;
- clear separation of source claims from independent assessment;
- student-appropriate language without loss of technical precision;
- copyright and redistribution status;
- removal of private paths, conversations, and unpublished design reasoning; and
- accessibility and working links.

## Release rule

A public deployment must use `public-site/dist/` as its entire publishing root. Never publish the repository root. Publishing requires a separate, explicit decision; committing changes to this private repository does not itself authorize publication.
