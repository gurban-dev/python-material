# Demonstrate why projects need separate virtual environments

Project A requires FastAPI 0.118.3. Project B requires FastAPI 0.165.0. Both projects install into whichever Python interpreter `python` currently selects. If you install both projects' requirements into that same interpreter, installing B replaces A's FastAPI version.

## Reproduce the problem

Open a terminal in the `virtual_env` folder (the folder containing `project_a` and `project_b`). Use the same Python interpreter for all the commands below, and do not activate a virtual environment for this demonstration. If your shell already has one activated, run `deactivate` first.

Install Project A's dependencies and start Project A:

```bash
pip install -r project_a/requirements.txt
fastapi dev project_a/main.py
```

Project A should start successfully. Stop the server with `Ctrl+C` before continuing.

Install Project B's dependencies into the same interpreter:

```bash
pip install -r project_b/requirements.txt
```

This installs FastAPI 0.165.0, replacing Project A's pinned FastAPI 0.118.3. Now start Project A again:

```bash
fastapi dev project_a/main.py
```

Project A fails during startup with a `TypeError` because its code calls `FastAPI(openapi_prefix="/api")`, and FastAPI 0.165.0 no longer accepts the `openapi_prefix` argument. Project B's installation changed the shared interpreter's FastAPI version, breaking Project A.

## Why a virtual environment fixes this

Each project can have its own virtual environment and install its own `requirements.txt` there. Project A then keeps FastAPI 0.118.3 while Project B uses FastAPI 0.165.0; installing one project's dependencies does not replace the other's packages.
