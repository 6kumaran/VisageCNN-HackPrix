"""VisageCNN — real-time facial expression recognition."""

__version__ = "3.0.0"
__author__ = "Huuffy"

from importlib import import_module

from .config import Config
from .models.hybrid_model import HybridEmotionNet, create_hybrid_model

_UTILITY_EXPORTS = {
    "DatasetAnalyzer",
    "ModelEvaluator",
    "DatabaseManager",
    "Visualizer",
    "setup_logging",
    "create_project_structure",
    "print_system_info",
}

__all__ = [
    "Config",
    "HybridEmotionNet",
    "create_hybrid_model",
    *_UTILITY_EXPORTS,
]


def __getattr__(name):
    """Load visualization and analysis utilities only when requested."""
    if name in _UTILITY_EXPORTS:
        utilities = import_module(".utils", __name__)
        value = getattr(utilities, name)
        globals()[name] = value
        return value

    raise AttributeError(
        f"module {__name__!r} has no attribute {name!r}"
    )