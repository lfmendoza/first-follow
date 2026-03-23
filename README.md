# FIRST y FOLLOW para gramáticas libres de contexto

**Repositorio:** [github.com/lfmendoza/first-follow](https://github.com/lfmendoza/first-follow)

```bash
git clone https://github.com/lfmendoza/first-follow.git
cd first-follow
```

Implementación del algoritmo de **punto fijo** para calcular los conjuntos **FIRST** y **FOLLOW** de una GLC, según el tratamiento clásico (Aho, Lam, Sethi, Ullman — *Compilers*, §4.4).

## Requisitos

- Python **3.10** o superior (véase `requires-python` en `pyproject.toml`).
- Opcional: la versión en `.python-version` sirve de referencia para **pyenv** o **uv**.

## Entorno virtual (venv)

No incluya la carpeta `.venv/` en el control de versiones.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e ".[dev]"
```

Si la activación falla por la política de ejecución de scripts, ejecute en PowerShell como administrador (o para el usuario actual):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Windows (CMD)

```bat
python -m venv .venv
.\.venv\Scripts\activate.bat
python -m pip install -U pip
pip install -e ".[dev]"
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
pip install -e ".[dev]"
```

### Windows (Git Bash)

En Git Bash, `python` suele ser el **shim de pyenv-win**. Si aparece:

`No global/local python version has been set yet...`

significa que pyenv no tiene ninguna versión activa para esa sesión (o no está instalada la versión indicada en `.python-version`).

**Opción A — Usar pyenv (recomendado si ya lo usa):**

Antes de crear o **recrear** `.venv`, salga del entorno virtual si el prompt muestra `(.venv)`. Si no, `python` puede seguir apuntando a un `.venv` roto y verá errores como `No such file or directory` al invocar `.../.venv/Scripts/python`.

```bash
cd first-follow   # raíz del clon
deactivate 2>/dev/null || true   # si aparece (.venv) en el prompt
rm -rf .venv                     # borre la carpeta si va a recrearla o está corrupta
pyenv versions    # versiones instaladas; debe listar al menos una
pyenv local 3.13.2   # sustituya por una versión que aparezca en la lista
which python
python --version
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -U pip
pip install -e ".[dev]"
```

### Git Bash: `No such file or directory` y `.../.venv/Scripts/python`

Suele ocurrir cuando el **venv anterior sigue activado** (`(.venv)` en el prompt) pero la carpeta `.venv` está incompleta, fue movida o el ejecutable no existe. Bash intenta usar ese `python` inexistente.

1. Cierre el entorno: `deactivate` (repita o abra una terminal nueva si hace falta).
2. Borre la carpeta: `rm -rf .venv`.
3. Compruebe que `python` es el de pyenv: `pyenv local 3.13.2` y `which python` (debería estar bajo `.pyenv`, no bajo el proyecto).
4. Cree el venv de nuevo: `python -m venv .venv`.
5. Active: `source .venv/Scripts/activate` (en Git Bash de Windows use `Scripts`, no `bin`).

Si `deactivate` no existe, en esa sesión puede hacer: `hash -r` y asegurarse de que `PATH` no tenga `.../first-follow/.venv/Scripts` delante, o **abra una terminal nueva**, vaya al repo y ejecute solo los pasos 2–5.

### Windows: salida con caracteres Unicode (tablas, `═`, `Σ`, ε)

Si al ejecutar `python -m first_follow` aparece `UnicodeEncodeError` y menciona `cp1252`, el programa ya intenta poner la salida estándar en **UTF-8** al iniciar. Si aún falla, use una consola en UTF-8 (por ejemplo en CMD: `chcp 65001` antes de ejecutar) o defina `PYTHONUTF8=1` (Windows 10+).

Si `.python-version` pide una versión que no tiene, instálela (ejemplo):

```bash
pyenv install 3.12.8
pyenv local 3.12.8
```

**Opción B — Sin pyenv:** use el ejecutable de Python instalado con el instalador de [python.org](https://www.python.org/downloads/) (o el que añada el Launcher). En Git Bash puede probar:

```bash
/c/Users/SU_USUARIO/AppData/Local/Programs/Python/Python312/python.exe -m venv .venv
```

(sustituya la ruta por la de su equipo), o ejecute los mismos pasos desde **PowerShell** o **CMD**, donde `python` suele apuntar al instalador oficial sin pasar por pyenv.

### Error: `requires a different Python: 3.7.x not in '>=3.10'`

El proyecto exige **Python 3.10 o superior** (`requires-python` en `pyproject.toml`). Si creó `.venv` con **3.7** u **3.8**, pip rechazará `pip install -e ".[dev]"`.

1. Compruebe la versión: `python --version` (con el venv activado o el `python` que usará para el venv).
2. Si es anterior a 3.10, instale una versión nueva con pyenv, por ejemplo: `pyenv install 3.12.8` y `pyenv local 3.12.8` en la carpeta del repo (alineado con `.python-version`).
3. **Borre el entorno antiguo** y créelo de nuevo con el Python correcto:

```bash
deactivate 2>/dev/null || true
rm -rf .venv
python -m venv .venv
source .venv/Scripts/activate   # Git Bash / PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -e ".[dev]"
```

## Comprobar la instalación

```bash
python -c "import first_follow; print(first_follow.__version__)"
pytest -q
```

## Cursor / VS Code: pruebas al guardar

El repositorio incluye configuración de **workspace** en [`.vscode/`](.vscode/):

- **`tasks.json`** — tarea **`pytest`** (`python -m pytest tests -q`).
- **`settings.json`** — integración con pytest y **Trigger Task on Save** para lanzar esa tarea al guardar archivos en `first_follow/` o `tests/` (con debounce de 400 ms).

**Pasos:**

1. Instale las extensiones recomendadas cuando Cursor lo proponga (o instale manualmente [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) y [Trigger Task on Save](https://marketplace.visualstudio.com/items?itemName=Gruntfuggly.triggertaskonsave)).
2. Seleccione el intérprete **`.venv`** del proyecto (**Python: Select Interpreter**).
3. Guarde un `.py` bajo `first_follow/` o `tests/`; la salida de pytest aparecerá en el terminal integrado (panel compartido).

Si la extensión no está instalada, puede ejecutar la tarea a mano: **Terminal → Run Task… → pytest**, o `pytest -q` en la terminal.

## Uso

### Módulo principal

Tras `pip install -e .`:

```bash
python -m first_follow
```

Por defecto se ejecutan los **ejemplos incluidos** (expresiones tipo Dragon Book, ε-producciones, recursión). Opciones útiles:

| Opción | Descripción |
|--------|-------------|
| `-g FILE`, `--grammar FILE` | Archivo con una producción por línea (`A -> α \| β`). |
| `-t`, `--trace` | Traza del algoritmo de punto fijo. |
| `--json` | Salida en JSON (varios ejemplos → lista JSON). |
| `--examples` | Igual que el comportamiento por defecto: solo ejemplos. |
| `-i`, `--interactive` | Introducir producciones por teclado hasta línea vacía. |

Ejemplo con el fichero de ejemplo:

```bash
python -m first_follow --grammar examples/expr.txt
```

### API en código

```python
from first_follow import Grammar, compute_first, compute_follow

g = Grammar(["S -> a S b | ε"])
first = compute_first(g)
follow = compute_follow(g, first)
print(first.of_symbol("S"))
print(follow.of("S"))
```

## Migración desde el script monolítico

El antiguo flujo `python first-follow.py` queda sustituido por el paquete instalado en editable:

- **Antes:** `python first-follow.py`
- **Ahora:** `python -m first_follow` (con el venv activado y el proyecto instalado con `pip install -e .`).

## Estructura del repositorio

- `first_follow/` — Paquete: gramática, `compute_first`, `compute_follow`, CLI.
- `tests/` — Pruebas con `pytest`.
- `examples/` — Gramáticas de ejemplo en texto plano.
- `docs/verificacion.md` — Tablas de referencia y comprobación manual.

## Verificación académica

Véase [docs/verificacion.md](docs/verificacion.md) para tablas esperadas y cómo contrastarlas con la salida del programa.

## Licencia

MIT (metadato en `pyproject.toml`).
