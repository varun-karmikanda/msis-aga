# ADVANCED GENERATIVE AI AND AGENTIC SYSTEMS

## 1. Initial setup (using uv)

1. **Initialize the project:**
   ```bash
   uv init aga
   cd aga
   ```
   *(Creates `pyproject.toml`, `README.md`, and basic project structure).*

2. **Create a custom virtual environment named `venv`:**
   ```bash
   uv venv venv
   ```

3. **Configure `uv` to target `venv` instead of `.venv`:**
   ```bash
   export UV_PROJECT_ENVIRONMENT=venv
   ```
   *(Tip: Add `export UV_PROJECT_ENVIRONMENT=venv` to your `~/.bashrc` or `~/.zshrc` so you never have to run it manually in new terminal sessions).*

4. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

---

## 2. Installing Dependencies (With Custom Indexes & Timeout)
For large packages like PyTorch with CUDA (`cu134`), increase the HTTP timeout so downloads do not drop:

```bash
UV_HTTP_TIMEOUT=300 uv add torch torchvision --index pytorch-cu134=https://download.pytorch.org/whl/cu134
```

* **What this does automatically:**
  * Adds `torch` and `torchvision` to `[project.dependencies]` in `pyproject.toml`.
  * Writes `[tool.uv.sources]` and `[[tool.uv.index]]` into `pyproject.toml`.
  * Generates/updates `uv.lock`.
  * Installs all dependencies **plus** your local `aga` package in editable mode into `venv`.

---

## 3. Setting Up on a New Machine (After `git clone`)
When cloning this repository onto another machine:


1. **Clone and enter the project:**

   ```bash
   git clone git@github.com:varun-karmikanda/msis-aga.git
   cd msis-aga
   ```

2. **Set the environment target and sync:**
   ```bash
   UV_PROJECT_ENVIRONMENT=venv
   UV_HTTP_TIMEOUT=300 uv sync
   ```
   *(Automatically creates `venv`, installs all 34 locked CUDA/PyTorch dependencies from `uv.lock`, and links `aga==0.1.0`).*

3. **Activate the environment:**
   ```bash
   source venv/bin/activate
   ```

---

## 4. Daily Development Commands

### Adding & Removing Packages
* **Add a standard package:**
  ```bash
  uv add <package-name>
  ```
* **Add a dev-only package (testing/linting):**
  ```bash
  uv add --dev <package-name>
  ```
* **Remove a package:**
  ```bash
  uv remove <package-name>
  ```

### Inspecting Installed Packages
* **View table of installed packages:**
  ```bash
  uv pip list
  ```
* **View installed packages as JSON:**
  ```bash
  uv pip list --format json
  ```

<!-- ### Running Code
* **Run the `aga` CLI script (defined in `[project.scripts]`):**
  ```bash
  uv run aga
  ```
* **Run any Python script or module:**
  ```bash
  uv run python main.py
  uv run python -m folder.module_name
  ```

--- -->

---

## 5. Generating `requirements.txt` (Backup / Deployment)
When an external tool (like Docker or CI/CD) requires a `requirements.txt` file:

* **Recommended (`uv export` — preserves custom PyTorch index URLs and excludes local `aga`):**
  ```bash
  uv export --format requirements-txt --no-emit-project -o requirements.txt
  ```
* **Alternative (`uv pip compile` — standard dependency resolution):**
  ```bash
  uv pip compile pyproject.toml -o requirements.txt
  ```

> **Important Note on `uv pip sync`:**
> Running `uv pip sync requirements.txt` forces `venv` to match `requirements.txt` strictly, which uninstalls your local `aga==0.1.0` package because it is omitted from `requirements.txt`. Always run **`uv sync`** afterward to restore `aga` and keep `venv` aligned with `uv.lock`.

---

