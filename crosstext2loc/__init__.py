"""Importable wrapper around the upstream yejy53/CVG-Text model loader.

Upstream ships research scripts that assume cwd is the repo root and that
`config.yaml` is present; this package exposes the same `load_model` function
as an installable Python library. The library-facing symbols are imported
eagerly below so downstream code can write `from crosstext2loc import load_model`.
"""

from .model_loader import MAX_TEXT_LEN, MODEL_LIST, load_model

__all__ = ["MAX_TEXT_LEN", "MODEL_LIST", "load_model"]
