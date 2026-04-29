#!/bin/bash
# Zillow Scraper - Run Script
# ===========================

echo "🏠 Zillow Scraper Setup & Run"
echo "=============================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run the setup first:"
    echo "python3.11 -m venv venv"
    echo "source venv/bin/activate"
    echo "pip install -e ."
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if estate_quant is installed
if ! python -c "import estate_quant" 2>/dev/null; then
    echo "❌ estate_quant not installed in virtual environment!"
    echo "Installing estate_quant..."
    pip install -e .
fi

echo "✓ Virtual environment activated"
echo "✓ estate_quant package ready"
echo ""

# Check which script to run
if [ "$1" = "test" ]; then
    echo "Running original test script..."
    python test.py
elif [ "$1" = "demo" ]; then
    echo "Running demo script..."
    python demo.py  
elif [ "$1" = "example" ] || [ "$1" = "" ]; then
    echo "Running complete example script..."
    python example_complete.py
elif [ "$1" = "property-test" ]; then
    echo "Running property test script with examples..."
    python test_property.py
elif [ "$1" = "get" ]; then
    if [ -z "$2" ]; then
        echo "❌ Property URL or ID required!"
        echo "Usage: ./run.sh get <property_url_or_id>"
        echo "Example: ./run.sh get 'https://www.zillow.com/homedetails/123-Main-St/12345_zpid/'"
        exit 1
    fi
    echo "Getting specific property: $2"
    python get_property.py "$2"
else
    echo "Usage: ./run.sh [test|demo|example|property-test|get <url_or_id>]"
    echo "  test         - Run original test.py (requires proxy)"
    echo "  demo         - Run simple demo (no network calls)"
    echo "  example      - Run complete example with all features (default)"
    echo "  property-test - Test getting specific properties with examples"
    echo "  get <url/id> - Get specific property by URL or ID"
    echo ""
    echo "Examples:"
    echo "  ./run.sh get 'https://www.zillow.com/homedetails/123-Main-St/12345_zpid/'"
    echo "  ./run.sh get 12345678"
fi
