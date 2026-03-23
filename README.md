# first-follow

Repo: <https://github.com/lfmendoza/first-follow>

```bash
git clone https://github.com/lfmendoza/first-follow.git
cd first-follow
```

Conjuntos FIRST y FOLLOW para una GLC (punto fijo; Dragon Book §4.4).

## Requisitos

Python ≥ 3.10.

## Instalación

```bash
python -m venv .venv
```

Windows (PowerShell): `.\.venv\Scripts\Activate.ps1`  
Git Bash: `source .venv/Scripts/activate`  
Linux/macOS: `source .venv/bin/activate`

```bash
python -m pip install -U pip
pip install -e ".[dev]"
```

Con **pyenv** en Git Bash: `pyenv local <versión>` con una versión ≥ 3.10 antes de `python -m venv`. Si el prompt muestra `(.venv)` y falla `python`, haga `deactivate`, borre `.venv` y vuelva a crear el entorno.

Si `pip install -e` dice que la versión de Python no cumple `>=3.10`, borre `.venv` y créelo con otro intérprete.

## Comprobar

```bash
python -c "import first_follow; print(first_follow.__version__)"
pytest -q
```

## Uso

```bash
python -m first_follow
python -m first_follow --grammar examples/expr.txt
python -m first_follow --help
```

Opciones: `-g FILE`, `-t` / `--trace`, `--json`, `--examples`, `-i` / `--interactive`.

## VS Code

En `.vscode/` hay tarea `pytest` y ajustes para ejecutarla al guardar (extensión *Trigger Task on Save*). Intérprete: `.venv`.

## Más

Tablas de referencia: [docs/verificacion.md](docs/verificacion.md).

## Licencia

MIT.
