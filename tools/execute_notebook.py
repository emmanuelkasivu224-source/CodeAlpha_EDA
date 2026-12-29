"""Run a Jupyter notebook headlessly and store its outputs inside the .ipynb file.

Why this exists
---------------
GitHub shows a notebook's *saved* outputs (tables, charts, printed text). This small,
dependency-free runner executes every code cell in order, captures printed text, tables,
Markdown and matplotlib figures exactly like Jupyter does, and writes them back into the
notebook. It needs only the packages in requirements.txt (no Jupyter installation).

Usage (from the repository root)
--------------------------------
    python tools/execute_notebook.py Task2_EDA_Breast_Cancer.ipynb
    python tools/execute_notebook.py --all

If you prefer the standard tool, ``jupyter nbconvert --execute --inplace <notebook>`` works too.
"""
from __future__ import annotations

import argparse
import ast
import base64
import contextlib
import io
import json
import os
import sys
import time
import traceback
import types
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ["Task2_EDA_Breast_Cancer.ipynb"]


# ----------------------------------------------------------------------------------------
# Output recording
# ----------------------------------------------------------------------------------------
class _Stream:
    """File-like object that collects text written by print()."""

    def __init__(self):
        self.parts = []

    def write(self, text):
        self.parts.append(text)
        return len(text)

    def flush(self):
        pass

    def isatty(self):
        return False

    def take(self):
        text = "".join(self.parts)
        self.parts = []
        return text


class _Recorder:
    def __init__(self):
        self.outputs = []
        self.stdout = _Stream()
        self.stderr = _Stream()

    def flush_streams(self):
        for name, stream in (("stdout", self.stdout), ("stderr", self.stderr)):
            text = stream.take()
            if text:
                self.outputs.append({"output_type": "stream", "name": name,
                                     "text": text.splitlines(keepends=True)})

    @staticmethod
    def mime_bundle(obj):
        data = {}
        if hasattr(obj, "_repr_markdown_"):
            markdown = obj._repr_markdown_()
            if markdown:
                data["text/markdown"] = markdown
        if hasattr(obj, "_repr_html_"):
            html = obj._repr_html_()
            if html:
                data["text/html"] = html
        data["text/plain"] = repr(obj)
        return data

    def display(self, *objects):
        self.flush_streams()
        for obj in objects:
            self.outputs.append({"output_type": "display_data", "data": self.mime_bundle(obj), "metadata": {}})

    def result(self, obj, count):
        self.flush_streams()
        self.outputs.append({"output_type": "execute_result", "execution_count": count,
                             "data": self.mime_bundle(obj), "metadata": {}})

    def figure(self, fig):
        self.flush_streams()
        buffer = io.BytesIO()
        fig.savefig(buffer, format="png", dpi=100, bbox_inches="tight", facecolor="white")
        width, height = fig.get_size_inches()
        encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
        self.outputs.append({
            "output_type": "display_data",
            "data": {"image/png": encoded,
                     "text/plain": f"<Figure size {int(width * 100)}x{int(height * 100)} with {len(fig.axes)} Axes>"},
            "metadata": {},
        })


def _install_ipython_stub(recorder):
    """Provide IPython.display (display, Markdown, HTML) so notebooks import the same way as in Jupyter."""

    class Markdown:
        def __init__(self, data):
            self.data = data

        def _repr_markdown_(self):
            return self.data

        def __repr__(self):
            return "<IPython.core.display.Markdown object>"

    class HTML:
        def __init__(self, data):
            self.data = data

        def _repr_html_(self):
            return self.data

        def __repr__(self):
            return "<IPython.core.display.HTML object>"

    ipython = types.ModuleType("IPython")
    display_module = types.ModuleType("IPython.display")
    display_module.display = recorder.display
    display_module.Markdown = Markdown
    display_module.HTML = HTML
    ipython.display = display_module
    ipython.get_ipython = lambda: None          # matplotlib asks IPython whether it runs inside a shell
    ipython.version_info = (99, 0, 0)
    ipython.__version__ = "99.0.0"
    saved = {name: sys.modules.get(name) for name in ("IPython", "IPython.display")}
    sys.modules["IPython"] = ipython
    sys.modules["IPython.display"] = display_module
    return saved


def _restore_modules(saved):
    for name, module in saved.items():
        if module is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = module


# ----------------------------------------------------------------------------------------
# Notebook execution
# ----------------------------------------------------------------------------------------
def execute_notebook(path, verbose: bool = True) -> bool:
    """Execute all code cells of `path` in order and save the notebook with its outputs."""
    path = Path(path).resolve()
    notebook = json.loads(path.read_text(encoding="utf-8"))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    recorder = _Recorder()
    saved_modules = _install_ipython_stub(recorder)
    original_show = plt.show
    plt.show = lambda *args, **kwargs: _capture_open_figures(plt, recorder)

    old_cwd = os.getcwd()
    old_path = list(sys.path)
    os.chdir(path.parent)                      # Jupyter runs notebooks from their own folder
    namespace = {"__name__": "__main__"}
    count = 0
    ok = True
    started = time.time()
    try:
        for index, cell in enumerate(notebook["cells"]):
            if cell["cell_type"] != "code":
                continue
            source = "".join(cell["source"])
            count += 1
            recorder.outputs = []
            cell["execution_count"] = count
            try:
                with contextlib.redirect_stdout(recorder.stdout), contextlib.redirect_stderr(recorder.stderr):
                    _run_cell(source, namespace, recorder, count, f"cell{index}")
                    _capture_open_figures(plt, recorder)
            except Exception:
                recorder.flush_streams()
                error_text = traceback.format_exc()
                recorder.outputs.append({"output_type": "error", "ename": "Error", "evalue": error_text.strip().splitlines()[-1],
                                         "traceback": error_text.splitlines()})
                cell["outputs"] = recorder.outputs
                ok = False
                if verbose:
                    print(f"[FAILED] {path.name}, cell {index}:\n{error_text}")
                break
            recorder.flush_streams()
            cell["outputs"] = recorder.outputs
    finally:
        os.chdir(old_cwd)
        sys.path[:] = old_path
        plt.show = original_show
        plt.close("all")
        _restore_modules(saved_modules)

    if ok:
        notebook.setdefault("metadata", {})["language_info"] = {"name": "python", "version": "%d.%d" % sys.version_info[:2]}
        path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        if verbose:
            print(f"[OK] {path.relative_to(REPO_ROOT)}: {count} code cells in {time.time() - started:.1f}s")
    return ok


def _capture_open_figures(plt, recorder):
    for number in plt.get_fignums():
        recorder.figure(plt.figure(number))
    plt.close("all")


def _run_cell(source, namespace, recorder, count, filename):
    tree = ast.parse(source, filename=filename)
    last_expression = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last_expression = ast.Expression(tree.body.pop().value)
        ast.fix_missing_locations(last_expression)
    exec(compile(tree, filename, "exec"), namespace)
    if last_expression is not None:
        value = eval(compile(last_expression, filename, "eval"), namespace)
        if value is not None:
            recorder.result(value, count)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Execute notebooks headlessly and embed their outputs.")
    parser.add_argument("notebooks", nargs="*", help="notebook paths (relative to the repository root)")
    parser.add_argument("--all", action="store_true", help="execute every project notebook")
    args = parser.parse_args(argv)
    targets = NOTEBOOKS if args.all or not args.notebooks else args.notebooks
    results = [execute_notebook(REPO_ROOT / target) for target in targets]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
