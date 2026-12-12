# Demonstrate why projects need separate virtual environments

Project A requires FastAPI 0.118.3. Project B requires FastAPI 0.165.0. Both projects install into whichever Python interpreter `python` currently selects. If you install both projects' requirements into that same interpreter, installing B replaces A's FastAPI version.

To zip the virtual_env folder in the python-material directory:

zip -r virtual_env.zip virtual_env -x "*.shared_venv*" "*__pycache__*"

The asterisk (*) makes sure that content inside the .shared_venv virtual environment folder are also excluded from being zipped.

The asterisk before __pycache__ makes sure that the zip command should begin excluding content starting at __pycache__.

The asterisk after __pycache__ makes sure that the contents inside __pycache__ are excluded from being zipped.

## Reproduce the problem

Open a terminal in the `virtual_env` folder (the folder containing `project_a` and `project_b`). Use the same Python interpreter for all the commands below, and do not activate a virtual environment for this demonstration. If your shell already has one activated, run `deactivate` first.

# Python Virtual Environment Setup with uv

## Linux / macOS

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

Create a virtual environment folder named `.shared_venv`:

```powershell
python3.14 -m venv .shared_venv
```

Activate the virtual environment:

```powershell
.shared_venv\Scripts\Activate.ps1
```

## Install and Run the Projects

Install Project A's dependencies and start Project A:

```bash
python -m pip install -r project_a/requirements.txt
fastapi dev project_a/main.py
```

python -m will ensure that packages are installed in the virtual environment folder that is currently activated.

Project A should start successfully. Stop the server with `Ctrl+C` before continuing.

Install Project B's dependencies into the same interpreter:

```bash
python -m pip install -r project_b/requirements.txt
```

This installs FastAPI 0.165.0, replacing Project A's specified FastAPI 0.118.3. Now start Project A again:

```bash
fastapi dev project_a/main.py
```

Project A fails during startup with a `TypeError` because its code calls `FastAPI(openapi_prefix="/api")`, and FastAPI 0.165.0 no longer accepts the `openapi_prefix` argument. Project B's installation changed the shared interpreter's FastAPI version, breaking Project A.

## Why a virtual environment fixes this

Each project can have its own virtual environment and install its own `requirements.txt` there. Project A then keeps FastAPI 0.118.3 while Project B uses FastAPI 0.165.0; installing one project's dependencies does not replace the other's packages.


# Python Virtual Environment Setup

## Linux / macOS

Create a virtual environment folder named `.venv`:

```bash
python3.14 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Alternatively:

```bash
. .venv/bin/activate
```

## Windows PowerShell

Create a virtual environment folder named `.venv`:

```powershell
python3.14 -m venv .venv
```

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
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

### Register the virtual environment folder as a kernel

**Linux / macOS (Bash):**

```bash
python -m ipykernel install --user --name=.venv --display-name "(.venv)"
```

**Windows (PowerShell):**

```bash
python -m ipykernel install --user --name .venv --display-name "(.venv)"
```

In Jupyter, the kernel is the computational engine that executes code contained in the notebook.
