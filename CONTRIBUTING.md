# Project guide

## Start small

Pick one question and define the observable result. Use a short lowercase folder name with hyphens. Choose a descriptive title that makes sense without a company name, job posting or date. Keep each lab independent so visitors can run it on its own.

The optional generator uses only the Python standard library. Run `python3 tools/new_lab.py --help` for usage. It creates a draft locally, makes no network calls and never modifies the catalog.

## Evidence to include

- State prerequisites, scope, what changes, test commands and cleanup.
- Distinguish a real local action from a simulation. Explain what the evidence cannot establish.
- Include a positive test and a failure case. Test from a clean directory.
- State how the operator can stop or reverse a change.
- Commit examples made from synthetic content. Review them manually before publication.
- Credit third-party work and explain how any assisted implementation was verified.

## Before publishing

1. Keep private notes, secrets, identifiers, personal documents, raw screenshots, real logs and exports outside the checkout. Never rely on an ignore pattern alone. Only individually reviewed, irreversibly redacted publication PNGs may be added to the [designated Project 000 screenshot folder](published-evidence/project-000/screenshots/); follow its publication gate. All other screenshot locations remain excluded.
2. Re-run the documented commands as an ordinary user. Verify all examples and links.
3. Link the completed lab from the root index. Avoid publishing placeholder work.
4. Stage specific reviewed paths only. Check `git status --short`, `git diff --cached --stat` and `git diff --cached`.
5. If anything looks sensitive, stop before pushing and remove it from the staged change. Follow the relevant response procedure if sensitive material has already been shared.
