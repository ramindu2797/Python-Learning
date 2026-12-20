# Setup (do this once — about 20 minutes)

You have Anaconda with Python 3.13 and VS Code. You'll create one dedicated environment for the course so nothing you install here interferes with work projects.

## 1. Unzip and open the folder

1. Unzip `python-zero-to-fluent.zip` somewhere permanent, e.g. `Documents/python-zero-to-fluent`.
2. In VS Code: **File → Open Folder…** and choose the unzipped folder. Opening the *folder* (not single files) matters — it activates `.vscode/settings.json`, which turns AI inline suggestions off here only.
3. Install these VS Code extensions if you don't have them: **Python** and **Jupyter** (both by Microsoft).

## 2. Create the course environment

Open **Anaconda Prompt** (Windows) or a terminal (macOS/Linux), `cd` into the course folder, then:

```bash
conda env create -f environment.yml
conda activate pyfluent
python --version        # should say 3.13.x
```

Later phases add packages. Install each when you reach that phase (always with `pyfluent` activated):

| Phase | Command |
|---|---|
| 6 — data stack | `pip install -r requirements/phase06_data.txt` |
| 7 — machine learning | `pip install -r requirements/phase07_ml.txt` |
| 8 — deep learning | `pip install -r requirements/phase08_dl.txt` |
| 9 — AI agents | `pip install -r requirements/phase09_agents.txt` |

## 3. Point VS Code at the environment

- **Notebooks:** open any `.ipynb`, click **Select Kernel** (top right) → *Python Environments* → `pyfluent`.
- **Scripts and terminal:** `Ctrl+Shift+P` → *Python: Select Interpreter* → `pyfluent`. New terminals in VS Code will then activate it automatically.

Test it: open `phase00_setup/0.01_notebooks_scripts_terminal/0.01_notebooks_scripts_terminal_practice.ipynb` and run the first two cells.

## 4. Switch off AI help while you practise

`.vscode/settings.json` disables inline suggestions and GitHub Copilot in this folder. If you use another AI extension (Claude Code, Codeium, Cursor-style tools…), disable it for this workspace: Extensions panel → the extension's gear icon → **Disable (Workspace)**. Keep it enabled in your work projects.

You can still *ask* an AI for help — through the hint ladder in the main README — but it shouldn't be finishing your lines.

## 5. Git (recommended)

```bash
git init
git add .
git commit -m "Start Python course"
```

Commit at the end of every session. If you'd like a backup, create a **private** GitHub repository and push to it.

## 6. API keys (Phase 9 only)

Phase 9 calls an LLM API. You'll copy `phase09_ai_agents/.env.example` to `.env` and put your key there. The provided `.gitignore` keeps `.env` out of git. Everything in Phase 9 also has an offline mode with a fake LLM, so you can learn the mechanics before spending anything.

## Troubleshooting

| Symptom | Fix |
|---|---|
| `conda` not recognised | Use **Anaconda Prompt**, not the plain Windows terminal, or run `conda init` once and restart the terminal |
| Notebook can't find `pyfluent` kernel | With the env active: `python -m ipykernel install --user --name pyfluent`, then reload VS Code |
| `ModuleNotFoundError` in a notebook | The notebook is on the wrong kernel — check the kernel name in the top right |
| `DATA` path not found | Open the whole course folder in VS Code (not a single file), so notebooks run from inside it |
| Package won't install on Python 3.13 | Upgrade pip first: `python -m pip install --upgrade pip`, then retry |
