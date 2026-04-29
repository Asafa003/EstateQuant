#!/usr/bin/env python3

# Simple demo of the estate_quant functionality without the type union syntax
import sys
import os

# Add the src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# For now, let's just show how to use the basic parsing functionality
# without making actual network requests to avoid proxy issues

print("Zillow Scraper Demo")
print("==================")
print()
print("This project scrapes Zillow data for:")
print("- Properties for sale")  
print("- Properties for rent")
print("- Sold properties")
print("- Individual property details")
print()
print("Note: This project requires:")
print("- Python 3.10+ (you have 3.9.6)")
print("- Rotating residential proxies (Zillow blocks repeated requests)")
print()
print("To run the full functionality:")
print("1. Upgrade to Python 3.10+")
print("2. Set up proxy credentials") 
print("3. Run the test.py script")
print()
print("Example usage patterns shown in README.md:")
print("- Search by coordinates and filters")
print("- Get property details by URL or ID")
print("- Export results to JSON files")