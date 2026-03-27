# VS Code environment setup

These steps make sure VS Code terminals activate the environment you create for this repository.

## 1. Create a virtual environment

Pick **one** of the two options below and run the commands in VS Code's integrated terminal from the repository root.

### Option A: Built-in `venv`
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\\Scripts\\activate
pip install -r requirements.txt
```

### Option B: Conda
```bash
conda create -n complete-python-bootcamp python=3.11
conda activate complete-python-bootcamp
pip install -r requirements.txt
```

## 2. Tell VS Code which interpreter to use
1. Open the Command Palette (**Ctrl/Cmd + Shift + P**) and run **Python: Select Interpreter**.
2. Choose the interpreter inside the environment you just created:
   - `.venv/bin/python` (or `.venv\\Scripts\\python.exe` on Windows) for the `venv` option.
   - `complete-python-bootcamp` for the Conda option.

VS Code will remember this per workspace and use it for running/debugging. When you open a new terminal, VS Code will also run the right activation command once an interpreter is selected.

## 3. Verify activation in the terminal
After opening a new integrated terminal, check that the prompt shows your environment name and that Python resolves from the environment:
```bash
python -c "import sys; print(sys.prefix)"
which python  # On Windows use: where python
```

If you do **not** see the environment name, run **View → Command Palette → Developer: Reload Window** to reload VS Code and open a new terminal.

## 4. Optional: Pin the interpreter in workspace settings
If you want VS Code to always pick the `.venv` interpreter automatically, add the following to `.vscode/settings.json` (create the file if it does not exist):
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.terminal.activateEnvironment": true
}
```

- Change the path to `"${workspaceFolder}\\.venv\\Scripts\\python.exe"` if you are on Windows.
- If you prefer Conda, replace the path with the full path to your Conda environment's `python` executable (e.g., `"/Users/you/miniconda3/envs/complete-python-bootcamp/bin/python"`).

With the interpreter set, every new integrated terminal in VS Code will activate the environment automatically.
