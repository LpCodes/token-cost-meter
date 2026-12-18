import json
from pathlib import Path
from typing import Dict, Any, List, Optional

DATA_PATH = Path(__file__).parent / "models.json"

def _load_models() -> Dict[str, Any]:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def list_supported_models() -> List[str]:
    """Returns a list of all built-in model names."""
    return list(_load_models().keys())

def calculate_cost(
    model: str,
    prompt_tokens: int,
    completion_tokens: int,
    custom_pricing: Optional[Dict[str, float]] = None
) -> Dict[str, Any]:
    """
    Calculate the cost of an LLM API call.

    Args:
        model: Model name (e.g. 'gpt-4o', 'claude-3-5-sonnet')
        prompt_tokens: Number of input/prompt tokens
        completion_tokens: Number of output/completion tokens
        custom_pricing: Optional dict with keys 'input_cost_per_m' and 'output_cost_per_m'

    Returns:
        dict: Breakdown of input cost, output cost, and total cost in USD.
    """
    model_key = model.lower().strip()

    if custom_pricing:
        in_cost_per_m = custom_pricing.get("input_cost_per_m", 0.0)
        out_cost_per_m = custom_pricing.get("output_cost_per_m", 0.0)
        provider = "custom"
    else:
        models = _load_models()
        if model_key not in models:
            available = ", ".join(models.keys())
            raise ValueError(
                f"Model '{model}' not found. Supported models: {available}. "
                "Or provide custom_pricing={'input_cost_per_m': ..., 'output_cost_per_m': ...}"
            )
        data = models[model_key]
        in_cost_per_m = data["input_cost_per_m"]
        out_cost_per_m = data["output_cost_per_m"]
        provider = data["provider"]

    input_cost = (prompt_tokens / 1_000_000) * in_cost_per_m
    output_cost = (completion_tokens / 1_000_000) * out_cost_per_m
    total_cost = input_cost + output_cost

    return {
        "model": model_key,
        "provider": provider,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": prompt_tokens + completion_tokens,
        "input_cost_usd": round(input_cost, 6),
        "output_cost_usd": round(output_cost, 6),
        "total_cost_usd": round(total_cost, 6),
    }