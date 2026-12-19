# 🪙 token-cost-meter

[![PyPI version](https://img.shields.io/pypi/v/token-cost-meter?color=blue&cache=1)](https://pypi.org/project/token-cost-meter/)

[![Downloads](https://img.shields.io/pypi/dm/token-cost-meter?color=orange&cache=1)](https://pypi.org/project/token-cost-meter/)

[![Python Versions](https://img.shields.io/pypi/pyversions/token-cost-meter?cache=1)](https://pypi.org/project/token-cost-meter/)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[![GitHub stars](https://img.shields.io/github/stars/LpCodes/token-cost-meter?style=social)](https://github.com/LpCodes/token-cost-meter)


A lightweight, **zero-dependency** Python library to track, calculate, and audit LLM API token expenses in real time. Works offline with up-to-date model pricing for OpenAI, Anthropic Claude, Google Gemini, and DeepSeek.

---

## ⚡ Quickstart

Install the package:

```bash
pip install token-cost-meter
```

Calculate cost in seconds:

```python
from token_cost_meter import calculate_cost

# Calculate cost for Claude 3.5 Sonnet
cost = calculate_cost(
    model="claude-3-5-sonnet",
    prompt_tokens=1500,
    completion_tokens=400
)

print(cost)
```

**Output:**
```python
{
    'model': 'claude-3-5-sonnet',
    'provider': 'anthropic',
    'prompt_tokens': 1500,
    'completion_tokens': 400,
    'total_tokens': 1900,
    'input_cost_usd': 0.0045,
    'output_cost_usd': 0.006,
    'total_cost_usd': 0.0105
}
```

---

## 🚀 Features

- **⚡ Zero Dependencies:** Pure standard library. Instant install, no bloat.
- **🔌 Offline-first:** No API calls required to fetch pricing data.
- **🌐 Multi-Provider:** Supports OpenAI, Anthropic, Google Gemini, and DeepSeek out of the box.
- **🛠️ Custom Pricing Support:** Bring your own fine-tuned models, local Ollama models, or enterprise-negotiated rates.

---

## 📋 List Supported Models

```python
from token_cost_meter import list_supported_models

print(list_supported_models())
# ['gpt-4o', 'gpt-4o-mini', 'claude-3-opus', 'claude-3-5-sonnet', 'claude-3-5-haiku', 'gemini-1.5-pro', 'gemini-1.5-flash', 'deepseek-chat', 'deepseek-reasoner']
```

---

## 🛠️ Custom Models & Private Endpoints

Running private endpoints, local models, or enterprise discounts? Pass `custom_pricing`:

```python
from token_cost_meter import calculate_cost

custom_rates = {
    "input_cost_per_m": 0.50,   # $0.50 per 1M input tokens
    "output_cost_per_m": 1.50   # $1.50 per 1M output tokens
}

cost = calculate_cost(
    model="my-finetuned-llama",
    prompt_tokens=2500,
    completion_tokens=600,
    custom_pricing=custom_rates
)

print(cost["total_cost_usd"])
```

---

## 📄 License

MIT License © 2026[LpCodes](https://github.com/LpCodes)
