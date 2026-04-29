#!/usr/bin/env python3
"""
Zillow Scraper Example - Complete Usage Guide
==============================================

This script demonstrates all the features of the estate_quant library.

REQUIREMENTS:
1. Python 3.11+ (installed ✓)
2. Virtual environment activated (run: source venv/bin/activate)
3. Rotating residential proxies (required for production use)

PROXY SETUP:
You need rotating residential proxies to avoid getting blocked by Zillow.
Popular proxy providers:
- ProxyRack (as shown in test.py)
- Bright Data (formerly Luminati)
- SmartProxy
- IPRoyal

Replace the proxy credentials below with your actual proxy details.
"""

import estate_quant
import json
import os
import asyncio
from datetime import datetime

# =============================================================================
# CONFIGURATION - REPLACE WITH YOUR PROXY DETAILS
# =============================================================================

# Example proxy configuration (replace with your actual proxy details)
PROXY_HOST = "your-proxy-host.com"  # e.g., "premium.residential.proxyrack.net"
PROXY_PORT = "9000"                 # e.g., "9000"
PROXY_USERNAME = "your-username"    # e.g., "username-country-US"
PROXY_PASSWORD = "your-password"    # e.g., "your-proxy-password"

# Search coordinates (current example covers a large area of the US)
NE_LAT = 38.602951833355434
NE_LONG = -87.22283859375
SW_LAT = 23.42674607019482
SW_LONG = -112.93084640625

def setup_proxy():
    """Set up proxy configuration"""
    # Option 1: Use proxy (recommended for production)
    if all([PROXY_HOST != "your-proxy-host.com", PROXY_PORT, PROXY_USERNAME, PROXY_PASSWORD]):
        print("✓ Using proxy configuration")
        return estate_quant.parse_proxy(PROXY_HOST, PROXY_PORT, PROXY_USERNAME, PROXY_PASSWORD)
    
    # Option 2: No proxy (may get blocked quickly)
    print("⚠️  WARNING: No proxy configured. You may get blocked by Zillow quickly.")
    print("   For production use, please configure a rotating residential proxy.")
    return None

def save_results(data, filename):
    """Save results to JSON file with timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename_with_timestamp = f"{timestamp}_{filename}"
    
    with open(filename_with_timestamp, "w") as f:
        json.dump(data, f, indent=2)
    
    print(f"✓ Results saved to: {filename_with_timestamp}")
    return filename_with_timestamp

def example_rental_search():
    """Example: Search for rental properties"""
    print("\n" + "="*50)
    print("RENTAL PROPERTY SEARCH")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    try:
        results = estate_quant.for_rent(
            pagination=1, 
            search_value="miami",           # Search location
            is_entire_place=False,          # Include shared spaces
            is_room=True,                   # Include rooms
            min_beds=1,                     # Minimum bedrooms
            max_beds=None,                  # Maximum bedrooms (None = no limit)
            min_bathrooms=None,             # Minimum bathrooms
            max_bathrooms=None,             # Maximum bathrooms
            min_price=1000,                 # Minimum price
            max_price=3000,                 # Maximum price
            ne_lat=NE_LAT, ne_long=NE_LONG,
            sw_lat=SW_LAT, sw_long=SW_LONG,
            zoom_value=15,
            proxy_url=proxy_url
        )
        
        print(f"Found {len(results.get('mapResults', []))} rental properties")
        filename = save_results(results, "rental_search.json")
        return results
        
    except Exception as e:
        print(f"❌ Rental search failed: {e}")
        return None

def example_sale_search():
    """Example: Search for properties for sale"""
    print("\n" + "="*50)
    print("PROPERTIES FOR SALE SEARCH")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    try:
        results = estate_quant.for_sale(
            pagination=1,
            search_value="austin",          # Search location
            min_beds=2,                     # Minimum bedrooms
            max_beds=4,                     # Maximum bedrooms
            min_bathrooms=1,                # Minimum bathrooms
            max_bathrooms=None,             # Maximum bathrooms
            min_price=200000,               # Minimum price
            max_price=500000,               # Maximum price
            ne_lat=NE_LAT, ne_long=NE_LONG,
            sw_lat=SW_LAT, sw_long=SW_LONG,
            zoom_value=10,
            proxy_url=proxy_url
        )
        
        print(f"Found {len(results.get('mapResults', []))} properties for sale")
        filename = save_results(results, "sale_search.json")
        return results
        
    except Exception as e:
        print(f"❌ Sale search failed: {e}")
        return None

def example_sold_search():
    """Example: Search for sold properties"""
    print("\n" + "="*50)
    print("SOLD PROPERTIES SEARCH")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    try:
        results = estate_quant.sold(
            pagination=1,
            search_value="denver",          # Search location
            min_beds=1,                     # Minimum bedrooms
            max_beds=3,                     # Maximum bedrooms
            min_bathrooms=None,             # Minimum bathrooms
            max_bathrooms=None,             # Maximum bathrooms
            min_price=150000,               # Minimum price
            max_price=400000,               # Maximum price
            ne_lat=NE_LAT, ne_long=NE_LONG,
            sw_lat=SW_LAT, sw_long=SW_LONG,
            zoom_value=5,
            proxy_url=proxy_url
        )
        
        print(f"Found {len(results.get('mapResults', []))} sold properties")
        filename = save_results(results, "sold_search.json")
        return results
        
    except Exception as e:
        print(f"❌ Sold search failed: {e}")
        return None

def example_property_details_by_url():
    """Example: Get property details by URL"""
    print("\n" + "="*50)
    print("PROPERTY DETAILS BY URL")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    # Example property URL (replace with actual property URL)
    property_url = "https://www.zillow.com/homedetails/858-Shady-Grove-Ln-Harrah-OK-73045/339897685_zpid/"
    
    try:
        data = estate_quant.get_from_home_url(property_url, proxy_url)
        
        print(f"✓ Retrieved details for property: {property_url}")
        filename = save_results(data, "property_details_url.json")
        return data
        
    except Exception as e:
        print(f"❌ Property details by URL failed: {e}")
        return None

def example_property_details_by_id():
    """Example: Get property details by ID"""
    print("\n" + "="*50)
    print("PROPERTY DETAILS BY ID")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    # Example property ID (replace with actual property ID)
    property_id = 2056016566
    
    try:
        data = estate_quant.get_from_home_id(property_id, proxy_url)
        
        print(f"✓ Retrieved details for property ID: {property_id}")
        filename = save_results(data, "property_details_id.json")
        return data
        
    except Exception as e:
        print(f"❌ Property details by ID failed: {e}")
        return None

def example_apartment_details():
    """Example: Get apartment/department details"""
    print("\n" + "="*50)
    print("APARTMENT DETAILS")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    # Example apartment URL
    apartment_url = "https://www.zillow.com/apartments/kissimmee-fl/the-nexus-at-overbrook/9DSWrh/"
    
    try:
        data = estate_quant.get_from_department_url(apartment_url, proxy_url)
        
        print(f"✓ Retrieved apartment details: {apartment_url}")
        filename = save_results(data, "apartment_details.json")
        return data
        
    except Exception as e:
        print(f"❌ Apartment details failed: {e}")
        return None

async def example_async_search():
    """Example: Using the new asynchronous search"""
    print("\n" + "="*50)
    print("ASYNC PROPERTY SEARCH")
    print("="*50)
    
    proxy_url = setup_proxy()
    
    try:
        # Fetch data for multiple locations concurrently
        locations = ["miami", "austin", "denver"]
        tasks = []
        
        print(f"Starting concurrent search for: {', '.join(locations)}")
        
        for loc in locations:
            tasks.append(estate_quant.async_for_sale(
                pagination=1,
                search_value=loc,
                min_beds=None, max_beds=None,
                min_bathrooms=None, max_bathrooms=None,
                min_price=None, max_price=None,
                ne_lat=NE_LAT, ne_long=NE_LONG,
                sw_lat=SW_LAT, sw_long=SW_LONG,
                zoom_value=5,
                proxy_url=proxy_url
            ))
            
        results = await asyncio.gather(*tasks)
        
        for loc, res in zip(locations, results):
            print(f"✓ Found {len(res.get('mapResults', []))} properties in {loc}")
            
        return results
        
    except Exception as e:
        print(f"❌ Async search failed: {e}")
        return None

def main():
    """Run all examples"""
    print("🏠 ZILLOW SCRAPER - COMPLETE EXAMPLE")
    print("=" * 60)
    print("Virtual environment:", "✓ Active" if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix) else "❌ Not Active")
    
    # Check proxy configuration
    if PROXY_HOST == "your-proxy-host.com":
        print("\n⚠️  PROXY SETUP REQUIRED:")
        print("   1. Sign up for a rotating residential proxy service")
        print("   2. Update the proxy credentials at the top of this file")
        print("   3. Without proxies, you'll likely get blocked after a few requests")
        print("\nRunning examples anyway (may fail due to rate limiting)...")
    
    # Run sync examples
    sync_examples = [
        example_rental_search,
        example_sale_search, 
        example_sold_search,
        example_property_details_by_url,
        example_property_details_by_id,
        example_apartment_details
    ]
    
    successful = 0
    failed = 0
    
    for example_func in sync_examples:
        try:
            result = example_func()
            if result is not None:
                successful += 1
            else:
                failed += 1
        except Exception as e:
            print(f"❌ {example_func.__name__} failed with error: {e}")
            failed += 1
            
    # Run async example
    try:
        async_result = asyncio.run(example_async_search())
        if async_result is not None:
            successful += 1
        else:
            failed += 1
    except Exception as e:
        print(f"❌ example_async_search failed with error: {e}")
        failed += 1
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"✓ Successful examples: {successful}")
    print(f"❌ Failed examples: {failed}")
    
    if failed > 0:
        print("\nMost failures are likely due to:")
        print("1. Missing or invalid proxy configuration")
        print("2. Rate limiting from Zillow")
        print("3. Network connectivity issues")
        
        print("\nTo resolve:")
        print("1. Set up rotating residential proxies")
        print("2. Update proxy credentials in this file")
        print("3. Ensure stable internet connection")

if __name__ == "__main__":
    import sys
    main()