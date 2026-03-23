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

### macOS / Linux / Git Bash

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
pip install -e ".[dev]"
```

## Comprobar la instalación

```bash
python -c "import first_follow; print(first_follow.__version__)"
pytest -q
```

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
