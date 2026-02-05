# Flower Project

Quick commands to run training with the project's virtual environment:

- Run training directly:

  `E:\sunflowerlab_work\flower_project\.venv\Scripts\python.exe train_model.py`

- Use the helper PowerShell script (Windows PowerShell):

  `./run_train.ps1`

- In VS Code: select the interpreter from the Command Palette -> `Python: Select Interpreter` -> choose `.venv\\Scripts\\python.exe`, or use the Task `Run train_model.py` from the Terminal -> Run Task menu.

That ensures the correct Python interpreter (and TensorFlow installation) is used. ✅

## 🚀 Run the Streamlit App
- Install Streamlit in the project's venv if needed:

  `.
  .venv\Scripts\pip.exe install -r requirements.txt`

- Run the app directly using the helper script (Windows PowerShell):

  `./run_streamlit.ps1`

- Or run with the venv python:

  `${workspaceFolder}\\.venv\\Scripts\\python.exe -m streamlit run app.py`

After starting, Streamlit will print a local URL (e.g., `http://localhost:8501`) — open it in your browser to interact with the app.

## 🐞 Debugging in VS Code (Windows)
- Open the Run and Debug pane (Ctrl+Shift+D) or Command Palette → **Run and Debug**.
- Choose **Python: Debug train_model.py (venv)** then press the green ▶️ or press F5.
- The debugger runs using the `.venv` interpreter and shows output in the Integrated Terminal.

## 🗂️ Workspace file
You can open the workspace file `flower_project.code-workspace` (added to the project) to ensure VS Code loads the recommended settings automatically.

---

If you'd like, I can also add a `launch.json` entry to attach a remote debugger or add breakpoints to the training loop—tell me which you'd prefer.
