"""
token-cost-meter: Calculate real-time token costs for popular LLMs with zero dependencies.
"""

from .meter import calculate_cost, list_supported_models

__version__ = "0.1.0"
__all__ = ["calculate_cost", "list_supported_models"]