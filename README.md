# EstateQuant

## Overview
EstateQuant is a professional-grade Python engine for extracting and analyzing North American real estate data from Zillow. It is designed for investors, quants, and developers who need high-fidelity property data that goes beyond basic listings.

## Features
- **Client-Based Architecture**: Modern `ZillowClient` and `AsyncZillowClient` for managed sessions.
- **Pydantic Models**: All data returned as structured, typed Python objects.
- **Advanced Data Extraction**: Includes Tax History, Price History, Schools, Walk Scores, and Risk Factors.
- **Investor Signals**: Automatic detection of "Motivated Seller", "FSBO", and "Needs TLC" properties.
- **Async Support**: High-performance crawling with `asyncio`.
- **Full Search Support**: Robust searching with coordinates and advanced filters.

### Important
- Use rotating residential proxies, Zillow will block if you make multiple requests with the same IP

## Requirements
- **Python 3.10+** (Python 3.11+ recommended)
- **Rotating residential proxies** (required to avoid getting blocked)
- Virtual environment (recommended)

## Quick Setup

### 1. Install Python 3.11+ (if not already installed)
```bash
# macOS with Homebrew
brew install python@3.11
```

### 2. Clone and setup the project
```bash
cd /path/to/estate-quant

# Create virtual environment
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install the project
pip install -e .
```

### Install from PyPI

```bash
$ pip install estate-quant
```

## Advanced Features (Pro-Level)

### 1. ZillowClient & AsyncZillowClient
The library features a modern Client-based architecture for better session management and performance.

```python
from estate_quant import ZillowClient

client = ZillowClient(proxy_url="http://user:pass@host:port")

# Get property details as a structured Pydantic model
prop = client.get_property_by_id(339897685)

print(f"Address: {prop.address.streetAddress}")
print(f"Price: ${prop.price}")
print(f"Motivation: {prop.motivation_signals}") # e.g. ['Motivated Seller']
```

### 2. High-Value Data Points
- **Financial History**: Full tables for `taxHistory` and `priceHistory`.
- **Quality Scores**: `walkScores` (Walk, Transit, Bike) and `riskScores` (Flood, Fire).
- **Education**: Detailed `schools` data including ratings and distance.

### 3. Async Support
High-performance crawling with `AsyncZillowClient`.

```python
import asyncio
from estate_quant import AsyncZillowClient

async def main():
    client = AsyncZillowClient(proxy_url="...")
    prop = await client.get_property_by_id(339897685)
    print(prop.model_dump_json(indent=2))

asyncio.run(main())
```

## Legacy Support (Functional API)

Existing functional calls are still supported for backward compatibility and quick scripts:

```Python
import estate_quant

proxy_url = estate_quant.parse_proxy("host", "port", "user", "pass")
results = estate_quant.for_sale(1, "miami", proxy_url=proxy_url)
data = estate_quant.get_from_home_id(339897685, proxy_url=proxy_url)
```
