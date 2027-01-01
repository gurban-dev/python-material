# 10-Minute Python Lesson: Introduction to `uv`

**Level:** Beginner  
**Duration:** Approximately 10 minutes  
**Format:** Short explanation, live demonstration, and knowledge check

## Lesson objective

By the end of this lesson, the student should understand:

- What `uv` is.
- Why developers may use it instead of relying only on `pip`.
- How to create a Python project with `uv`.
- How to add dependencies and run Python code.
- What `pyproject.toml` and `uv.lock` are for.

---

## 1. What is `uv`? (2 minutes)

Start by asking:

> When we want to use an external Python library, such as FastAPI or Requests, how do we install it?

The expected answer is usually `pip install`.

Python comes with a tool called **pip**, which allows us to install external packages:

```bash
pip install requests
```

However, Python developers need to do more than install packages. They also need to:

- Create virtual environments.
- Install and update dependencies.
- Keep track of which packages a project uses.
- Help other developers install the same dependencies.
- Sometimes manage different Python versions.

This is where **uv** comes in.

`uv` is a modern Python package and project manager developed by Astral. It is written in Rust and designed to be very fast.

Think of it as a tool that brings several Python development tasks together under one command-line interface.

It can handle:

- Package installation.
- Dependency management.
- Virtual environment creation.
- Python version management.
- Project configuration.

**Important clarification:** `uv` does not make `pip` obsolete. Pip is still widely used. Rather, `uv` offers a more comprehensive alternative that can replace pip in many everyday workflows.

## 2. Why use `uv` instead of just `pip`? (2 minutes)

| Feature | pip | uv |
|---|---|---|
| Install packages | Yes | Yes |
| Create virtual environments | Use `venv` separately | Yes |
| Manage dependencies | Basic installation workflow | Yes |
| Dependency locking | No built-in lockfile workflow | Yes |
| Manage Python versions | No | Yes |
| Speed | Standard | Designed to be very fast |
| Project management | Limited | Built in |

Explain the most important differences.

### 1. Speed

`uv` is designed to install and resolve packages much faster than traditional pip workflows.

### 2. Several tools in one place

With pip, we commonly use multiple commands and tools:

```bash
python -m venv .venv

# Activate the virtual environment.

pip install fastapi
pip freeze > requirements.txt
```

With uv, we can accomplish similar tasks with fewer commands.

### 3. Reproducibility

Imagine you build a FastAPI application on your computer. You install five different packages, and everything works perfectly.

Now another developer downloads your project. How do they know which packages and versions they need?

A uv-managed project uses:

- `pyproject.toml` to describe the project and its dependencies.
- `uv.lock` to record the resolved dependency versions.

This makes it easier to reproduce the same dependency environment on another computer.

---

## 3. Let's use `uv`! (4 minutes)

This is the practical part. Have the student follow along.

We'll create a small Python project that uses the `requests` package.

### Step 1: Install uv

On Windows, macOS, or Linux, follow the official installation instructions:

<https://docs.astral.sh/uv/getting-started/installation/>

For example, on Windows using PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify the installation:

```bash
uv --version
```

Explain that this confirms uv is installed and available from the terminal.

### Step 2: Create a project

Run:

```bash
uv init my_project
```

This creates a new project directory.

Navigate into it:

```bash
cd my_project
```

Explain that uv has generated some files. The important ones include:

```text
my_project/
├── .python-version
├── main.py
├── pyproject.toml
└── README.md
```

Explain each:

- `main.py`: Our Python application.
- `pyproject.toml`: Contains project configuration and dependencies.
- `.python-version`: Specifies the Python version for the project.
- `README.md`: Documentation about the project.

A `.venv` directory and `uv.lock` may appear after running project commands that create or synchronize the environment.

### Step 3: Install a package

Let's install Requests.

With pip, we would normally write:

```bash
pip install requests
```

With uv, we write:

```bash
uv add requests
```

Explain what happens:

1. uv adds Requests to the project's dependencies.
2. It creates a virtual environment if necessary.
3. It installs the package.
4. It updates `pyproject.toml`.
5. It creates or updates `uv.lock`.

This is one of the biggest advantages of uv: installing a dependency and recording it as part of the project happen together.

### Step 4: Run our application

Open `main.py` and write:

```python
import requests

response = requests.get("https://httpbin.org/get")

print(response.status_code)
print(response.json())
```

Now run:

```bash
uv run main.py
```

Explain that `uv run` runs the application in the project's environment. You do not need to manually activate the virtual environment first.

The program sends an HTTP GET request to a test endpoint and prints the response status code and JSON data. An internet connection is required.

### Step 5: Look at the project dependencies

Open `pyproject.toml`.

You should see something similar to:

```toml
[project]
name = "my-project"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.32.0",
]
```

Explain:

This file tells uv which dependencies our project needs. The exact Python requirement and Requests version may differ depending on the environment and when the project was created.

Now imagine another developer downloads our project. They can run:

```bash
uv sync
```

uv reads the project configuration and lockfile, then installs the required dependencies into the project's environment.

This is particularly useful when working in teams.

---

## 4. Quick knowledge check (2 minutes)

Ask the student these five questions.

### Question 1

**What is `uv`?**

A. A Python web framework  
B. A Python package and project manager  
C. A database

**Correct answer:** B

`uv` manages packages, dependencies, virtual environments, and Python versions.

### Question 2

**Which command creates a new uv project?**

A. `uv init`  
B. `uv install`  
C. `uv create`

**Correct answer:** A

`uv init` initializes a new project.

### Question 3

**Which command adds Requests to our project?**

A. `pip freeze requests`  
B. `uv add requests`  
C. `uv create requests`

**Correct answer:** B

`uv add` installs the dependency and records it in the project configuration.

### Question 4

**What is the purpose of `uv.lock`?**

A. It stores Python source code.  
B. It records resolved dependency versions.  
C. It activates Python.

**Correct answer:** B

The lockfile helps reproduce the project's dependency environment.

### Question 5

**Do we need to manually activate the virtual environment before using `uv run`?**

A. Yes, always.  
B. No, uv run handles the project environment.  
C. Only when using Requests.

**Correct answer:** B

`uv run` executes the command in the project's environment.

---

## 5. Final recap

Finish the lesson by explaining:

Think of `pip` as a tool primarily designed to install Python packages.

Think of `uv` as a broader tool that can manage the entire Python project environment.

You can still use pip if you want, but uv gives you a more integrated workflow.

One additional thing worth knowing: uv also supports pip-compatible commands through its `uv pip` interface.

For example:

```bash
uv pip install requests
```

This is useful when working with existing projects that already use traditional pip workflows.

### Cheat sheet: Commands to remember

| Command | Purpose |
|---|---|
| `uv --version` | Check uv installation |
| `uv init my_project` | Create a project |
| `uv add requests` | Add a dependency |
| `uv remove requests` | Remove a dependency |
| `uv run main.py` | Run Python code |
| `uv sync` | Synchronize dependencies |
| `uv lock` | Update the lockfile |
| `uv python list` | List available Python versions |

**Official documentation:** <https://docs.astral.sh/uv/>

## Teaching recommendation

Do not spend too much time explaining every command or configuration file today.

The student should leave understanding three fundamental concepts:

1. **Package management:** How we install and manage external libraries.
2. **Environment management:** How we isolate project dependencies so different projects do not interfere with one another.
3. **Dependency management:** How we help other developers reproduce our project's environment.

A good closing question:

> If you were building two different Python applications, one using FastAPI and another using Django, why might you want each application to have its own virtual environment?

This tests whether the student understands the actual problem uv helps solve.

**Suggested next lesson:** Build a small FastAPI project using uv. This connects the introduction to something practical and helps the student see why professional Python developers use project and dependency management tools.
