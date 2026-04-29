#!/usr/bin/env python3
"""
Test Specific Property - Zillow Scraper
=======================================

This script demonstrates how to get specific property details using different methods:
1. By Zillow property URL
2. By property ID (zpid)
3. By apartment/rental URL
4. By apartment ID

You can run this without proxies for testing, but may get rate-limited quickly.
"""

import estate_quant
import json
import sys
from datetime import datetime

def save_property_data(data, filename_prefix):
    """Save property data to JSON file with timestamp"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{filename_prefix}.json"
    
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    
    print(f"✅ Property data saved to: {filename}")
    return filename

def test_property_by_url(property_url, use_proxy=False):
    """Test getting property details by URL"""
    print(f"\n{'='*60}")
    print("TESTING PROPERTY BY URL")
    print(f"{'='*60}")
    print(f"URL: {property_url}")
    
    # Setup proxy (optional)
    proxy_url = None
    if use_proxy:
        # You can uncomment and configure these if you have proxy credentials
        # proxy_url = estate_quant.parse_proxy("your-host", "port", "username", "password")
        print("⚠️  Proxy not configured - may get rate limited")
    
    try:
        # Get property details
        data = estate_quant.get_from_home_url(property_url, proxy_url)
        
        # Extract key information
        if data and isinstance(data, dict):
            print(f"✅ Successfully retrieved property details!")
            
            # Try to extract basic info (structure may vary)
            try:
                # The library returns the property dict directly or wrapped in a 'property' key
                prop = data.get('property', data) if isinstance(data, dict) else {}
                
                if prop and isinstance(prop, dict) and ('address' in prop or 'zpid' in prop):
                    address = prop.get('address', {})
                    street = address.get('streetAddress', 'N/A') if isinstance(address, dict) else 'N/A'
                    print(f"   Address: {street}")
                    
                    price = prop.get('price')
                    if price:
                        print(f"   Price: ${price:,}")
                    else:
                        print(f"   Price: N/A")
                        
                    print(f"   Beds: {prop.get('bedrooms', 'N/A')}")
                    print(f"   Baths: {prop.get('bathrooms', 'N/A')}")
                    
                    sqft = prop.get('livingArea')
                    if sqft:
                        print(f"   Sq Ft: {sqft:,}")
                    else:
                        print(f"   Sq Ft: N/A")
            except Exception as e:
                print(f"   (Could not extract details: {e})")
            
            # Save to file
            filename = save_property_data(data, "property_by_url")
            return data
        else:
            print("❌ No data returned")
            return None
            
    except Exception as e:
        print(f"❌ Failed to get property details: {e}")
        return None

def test_property_by_id(property_id, use_proxy=False):
    """Test getting property details by ID"""
    print(f"\n{'='*60}")
    print("TESTING PROPERTY BY ID")
    print(f"{'='*60}")
    print(f"Property ID: {property_id}")
    
    # Setup proxy (optional)
    proxy_url = None
    if use_proxy:
        print("⚠️  Proxy not configured - may get rate limited")
    
    try:
        # Get property details
        data = estate_quant.get_from_home_id(property_id, proxy_url)
        
        if data and isinstance(data, dict):
            print(f"✅ Successfully retrieved property details!")
            
            # Save to file
            filename = save_property_data(data, "property_by_id")
            return data
        else:
            print("❌ No data returned")
            return None
            
    except Exception as e:
        print(f"❌ Failed to get property details: {e}")
        return None

def test_apartment_by_url(apartment_url, use_proxy=False):
    """Test getting apartment details by URL"""
    print(f"\n{'='*60}")
    print("TESTING APARTMENT BY URL")
    print(f"{'='*60}")
    print(f"URL: {apartment_url}")
    
    # Setup proxy (optional)
    proxy_url = None
    if use_proxy:
        print("⚠️  Proxy not configured - may get rate limited")
    
    try:
        # Get apartment details
        data = estate_quant.get_from_department_url(apartment_url, proxy_url)
        
        if data and isinstance(data, dict):
            print(f"✅ Successfully retrieved apartment details!")
            
            # Save to file
            filename = save_property_data(data, "apartment_by_url")
            return data
        else:
            print("❌ No data returned")
            return None
            
    except Exception as e:
        print(f"❌ Failed to get apartment details: {e}")
        return None

def main():
    """Main function to test different property retrieval methods"""
    print("🏠 ZILLOW PROPERTY TESTER")
    print("=" * 60)
    print("This script tests getting specific property details from Zillow.")
    print("Note: Without proxies, you may get rate-limited after a few requests.\n")
    
    # Example properties to test (you can replace these with your own)
    test_properties = [
        {
            'type': 'home_url',
            'value': 'https://www.zillow.com/homedetails/858-Shady-Grove-Ln-Harrah-OK-73045/339897685_zpid/',
            'description': 'Home in Harrah, OK'
        },
        {
            'type': 'home_id', 
            'value': 339897685,
            'description': 'Same property by ID'
        },
        {
            'type': 'apartment_url',
            'value': 'https://www.zillow.com/apartments/kissimmee-fl/the-nexus-at-overbrook/9DSWrh/',
            'description': 'Apartment complex in Kissimmee, FL'
        }
    ]
    
    # Test each property
    results = []
    successful = 0
    failed = 0
    
    for i, prop in enumerate(test_properties, 1):
        print(f"\n🏡 TEST {i}/3: {prop['description']}")
        print("-" * 40)
        
        try:
            if prop['type'] == 'home_url':
                result = test_property_by_url(prop['value'])
            elif prop['type'] == 'home_id':
                result = test_property_by_id(prop['value'])
            elif prop['type'] == 'apartment_url':
                result = test_apartment_by_url(prop['value'])
            
            if result:
                successful += 1
                results.append({'test': prop['description'], 'status': 'success', 'data_size': len(str(result))})
            else:
                failed += 1
                results.append({'test': prop['description'], 'status': 'failed'})
                
        except Exception as e:
            failed += 1
            results.append({'test': prop['description'], 'status': 'error', 'error': str(e)})
    
    # Summary
    print(f"\n{'='*60}")
    print("TEST SUMMARY")
    print(f"{'='*60}")
    print(f"✅ Successful: {successful}")
    print(f"❌ Failed: {failed}")
    print(f"📊 Total: {len(test_properties)}")
    
    # Show results
    for result in results:
        status_emoji = "✅" if result['status'] == 'success' else "❌"
        print(f"{status_emoji} {result['test']}: {result['status']}")
        if 'data_size' in result:
            print(f"    Data size: {result['data_size']} characters")
    
    if failed > 0:
        print(f"\n💡 TIPS TO IMPROVE SUCCESS RATE:")
        print("1. Set up rotating residential proxies")
        print("2. Try different property URLs/IDs")
        print("3. Add delays between requests")
        print("4. Check if the property URLs are still valid")

if __name__ == "__main__":
    main()