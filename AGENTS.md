# Agent guide

- Before you plan or build anything, look for what already does the same job: formulae, casks, scripts and open pull requests. Improve that where you can, instead of adding a second one next to it. In the pull request, say what exists today and what changes.
- Formulae go in `Formula/`, casks in `Casks/`, and the scripts that update them in `.github/scripts/`.
- Put only test files in `test/`, and only end-to-end tests in `test/e2e/`. Run them with `python3 -m unittest discover -s test`.
- Do not store ADRs (architecture decision records) in the repository. Put what contributors need to know in the normal docs.
