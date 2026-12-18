import pytest
from token_cost_meter import calculate_cost, list_supported_models

def test_list_supported_models():
    models = list_supported_models()
    assert "gpt-4o" in models
    assert "claude-3-5-sonnet" in models
    assert "gemini-1.5-pro" in models

def test_calculate_cost_standard():
    # 1,000,000 input tokens on gpt-4o ($2.50) + 1,000,000 output tokens ($10.00) = $12.50
    result = calculate_cost("gpt-4o", prompt_tokens=1_000_000, completion_tokens=1_000_000)
    assert result["total_cost_usd"] == 12.50
    assert result["total_tokens"] == 2_000_000
    assert result["provider"] == "openai"

def test_calculate_cost_custom():
    custom_pricing = {"input_cost_per_m": 1.0, "output_cost_per_m": 2.0}
    result = calculate_cost(
        "my-private-model",
        prompt_tokens=500_000,
        completion_tokens=500_000,
        custom_pricing=custom_pricing
    )
    assert result["total_cost_usd"] == 1.50
    assert result["provider"] == "custom"

def test_unknown_model_raises_error():
    with pytest.raises(ValueError):
        calculate_cost("non-existent-model", prompt_tokens=100, completion_tokens=100)