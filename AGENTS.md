# Agent guide

- Formulae go in `Formula/`, casks in `Casks/`, and the scripts that update them in `.github/scripts/`.
- Put only test files in `test/`, and only end-to-end tests in `test/e2e/`. Run them with `python3 -m unittest discover -s test`.
- Do not store ADRs (architecture decision records) in the repository. Put what contributors need to know in the normal docs.
