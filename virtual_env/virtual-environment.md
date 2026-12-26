# Demonstrate why projects need separate virtual environments

The old project requires FastAPI 0.118.3. The new project requires FastAPI 0.165.0. Both projects install into whichever Python interpreter `python` currently selects. If you install both projects' requirements into that same interpreter, installing B replaces A's FastAPI version.

To zip the virtual_env folder, run the following command in the python-material directory:

zip -r virtual_env.zip virtual_env/ -x "virtual_env/.shared_venv/*" "virtual_env/.shared_venv/" "virtual_env/old_project/.old_project_venv/*" "virtual_env/old_project/.old_project_venv/" "virtual_env/new_project/.new_project_venv/*" "virtual_env/new_project/.new_project_venv/" "*/__pycache__/*" "*/__pycache__/"

The above command ensures that the virtual environment folders and __pycache__ folders are excluded from the zip.

The asterisk (*) ensures that the contents inside the .shared_venv virtual environment folder are also excluded from the ZIP archive.

The asterisk before __pycache__ ensures that the ZIP command matches paths containing __pycache__.

The asterisk after __pycache__ ensures that the contents inside __pycache__ are excluded from the ZIP archive.

## Reproduce the problem

Open a terminal in the `virtual_env` folder (the folder containing `old_project` and `new_project`). Use the same Python interpreter for all the commands below, and do not activate a virtual environment for this demonstration. If your shell already has one activated, run `deactivate` first.

# Python Virtual Environment Setup

## Linux / macOS

To create a virtural environment folder, use the following template:

```bash
python<python-version> -m venv .<virtual-environment-folder-name>
```

Create a virtual environment folder named `.shared_venv`:

```bash
python3.14 -m venv .shared_venv
```

Activate the virtual environment:

```bash
source .shared_venv/bin/activate
```

Alternatively:

```bash
. .shared_venv/bin/activate
```

## Windows PowerShell

To create a virtural environment folder, use the following template:

```bash
python -m venv .<virtual-environment-folder-name>
```

Create a virtual environment folder named `.shared_venv`:

```powershell
python -m venv .shared_venv
```

Activate the virtual environment:

```powershell
.shared_venv\Scripts\Activate.ps1
```

If Windows is blocking PowerShell scripts, change your execution policy:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Install and Run the Projects

Install the old project's dependencies and start the old project:

```bash
python -m pip install -r old_project/requirements.txt
fastapi dev old_project/main.py
```

python -m pip ensures that packages are installed using the Python interpreter associated with the currently activated virtual environment.

The old project should start successfully. Stop the server with `Ctrl+C` before continuing.

Install the new project's dependencies into the same interpreter:

```bash
python -m pip install -r new_project/requirements.txt
```

This installs FastAPI 0.165.0, replacing the old project's specified FastAPI 0.118.3. Now start the old project again:

```bash
fastapi dev old_project/main.py
```

The old project fails during startup with a `TypeError` because its code calls `FastAPI(openapi_prefix="/api")`, and FastAPI 0.165.0 no longer accepts the `openapi_prefix` argument. The new project's installation changed the shared interpreter's FastAPI version, breaking the old project.

## Why a virtual environment fixes this

Each project can have its own virtual environment folder and install the dependencies specified in its own requirements.txt file. The old project then keeps FastAPI 0.118.3 while the new project uses FastAPI 0.165.0; installing one project's dependencies does not replace the other's packages.

# Python Virtual Environment Setup

## Linux / macOS

Create two virtual environment folders named .old_project_venv and .new_project_venv:

```bash
python3.14 -m venv .old_project_venv
```

```bash
python3.14 -m venv .new_project_venv
```

Activate the virtual environments:

```bash
source .old_project_venv/bin/activate
```

```bash
source .new_project_venv/bin/activate
```

Alternatively:

```bash
. .old_project_venv/bin/activate
```

```bash
. .new_project_venv/bin/activate
```

## Windows PowerShell

Create two virtual environment folders named `.old_project_venv` and `.new_project_venv`:

```powershell
python -m venv .old_project_venv
```

```powershell
python -m venv .new_project_venv
```

Activate the virtual environments:

```powershell
.old_project_venv\Scripts\Activate.ps1
```

```powershell
.new_project_venv\Scripts\Activate.ps1
```

### Command Prompt (CMD)

Activate the virtual environment:

```cmd
.venv\Scripts\activate.bat
```

## Deactivate the Virtual Environment

The following command works on both Linux and Windows:

```bash
deactivate
```

### Register the virtual environment folder as a kernel

A Jupyter kernel is the computational engine that executes the code contained in a Jupyter notebook. Registering your virtual environment as a kernel allows you to select that environment in Jupyter and execute notebook code using its installed packages.

#### 1. Install IPython Kernel (ipykernel)

**Linux / macOS (Bash) / Windows (PowerShell):**

```bash
python -m pip install ipykernel
```

Suppose the virtual environment folder was named `.venv`.

**Linux / macOS (Bash):**

```bash
python -m ipykernel install --user --name=.venv --display-name "(.venv)"
```

**Windows (PowerShell):**

```bash
python -m ipykernel install --user --name .venv --display-name "(.venv)"
```

In Jupyter, the kernel is the computational engine that executes code contained in the notebook.
