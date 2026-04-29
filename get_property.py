#!/usr/bin/env python3
"""
Interactive Property Getter - Zillow Scraper
============================================

Usage:
  python get_property.py <property_url_or_id>
  
Examples:
  python get_property.py "https://www.zillow.com/homedetails/123-Main-St/12345_zpid/"
  python get_property.py 12345678
  python get_property.py "https://www.zillow.com/apartments/city-state/complex-name/abc123/"

This will attempt to get the property details and save them to a JSON file.
"""

import estate_quant
import json
import sys
import re
from datetime import datetime

def extract_zpid_from_url(url):
    """Extract zpid from Zillow URL"""
    # Pattern to match zpid in URL like: /12345_zpid/
    pattern = r'/(\d+)_zpid/'
    match = re.search(pattern, url)
    if match:
        return int(match.group(1))
    return None

def determine_property_type(input_str):
    """Determine if input is URL, ID, or apartment URL"""
    input_str = str(input_str).strip()
    
    # Check if it's a number (property ID)
    if input_str.isdigit():
        return 'property_id', int(input_str)
    
    # Check if it's a URL
    if input_str.startswith('http'):
        # Check if it's an apartment URL
        if '/apartments/' in input_str:
            return 'apartment_url', input_str
        # Check if it's a regular property URL
        elif '/homedetails/' in input_str:
            return 'property_url', input_str
        else:
            return 'unknown_url', input_str
    
    return 'unknown', input_str

def save_property_data(data, property_identifier):
    """Save property data to JSON file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Create a safe filename from the property identifier
    safe_identifier = str(property_identifier).replace('/', '_').replace(':', '_').replace('?', '_')
    if len(safe_identifier) > 50:
        safe_identifier = safe_identifier[:50] + "..."
    
    filename = f"{timestamp}_property_{safe_identifier}.json"
    
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    
    print(f"✅ Property data saved to: {filename}")
    return filename

def get_property_details(property_input):
    """Get property details based on input type"""
    prop_type, prop_value = determine_property_type(property_input)
    
    print(f"🏠 PROPERTY DETAILS RETRIEVAL")
    print("=" * 50)
    print(f"Input: {property_input}")
    print(f"Detected type: {prop_type}")
    print(f"Processed value: {prop_value}")
    print("-" * 50)
    
    # No proxy for testing (you can add proxy setup here)
    proxy_url = None
    
    try:
        if prop_type == 'property_id':
            print(f"📍 Getting property details by ID: {prop_value}")
            data = estate_quant.get_from_home_id(prop_value, proxy_url)
            
        elif prop_type == 'property_url':
            print(f"📍 Getting property details by URL")
            data = estate_quant.get_from_home_url(prop_value, proxy_url)
            
        elif prop_type == 'apartment_url':
            print(f"📍 Getting apartment details by URL")
            data = estate_quant.get_from_department_url(prop_value, proxy_url)
            
        else:
            print(f"❌ Unknown property type: {prop_type}")
            print("Supported formats:")
            print("- Property ID: 12345678")
            print("- Property URL: https://www.zillow.com/homedetails/address/12345_zpid/")
            print("- Apartment URL: https://www.zillow.com/apartments/city/complex/id/")
            return None
        
        # Check if we got data
        if data and isinstance(data, dict):
            print(f"✅ Successfully retrieved property data!")
            print(f"   Data size: {len(json.dumps(data))} characters")
            
            # Try to extract and display key information
            try:
                display_property_summary(data, prop_type)
            except Exception as e:
                print(f"   (Could not extract summary: {e})")
            
            # Save to file
            filename = save_property_data(data, property_input)
            
            return data
        else:
            print("❌ No data returned or invalid response")
            return None
            
    except Exception as e:
        print(f"❌ Error retrieving property: {e}")
        return None

def display_property_summary(data, prop_type):
    """Display a summary of property information"""
    print("\n📋 PROPERTY SUMMARY:")
    print("-" * 30)
    
    try:
        if prop_type in ['property_id', 'property_url']:
            # Try different possible data structures
            property_data = None
            if 'property' in data:
                property_data = data['property']
            elif 'data' in data and 'property' in data['data']:
                property_data = data['data']['property']
            elif isinstance(data, dict) and 'address' in data:
                property_data = data
                
            if property_data:
                # Address
                address = property_data.get('address', {})
                if isinstance(address, dict):
                    street = address.get('streetAddress', '')
                    city = address.get('city', '')
                    state = address.get('state', '')
                    zip_code = address.get('zipcode', '')
                    full_address = f"{street}, {city}, {state} {zip_code}".strip(', ')
                    print(f"🏠 Address: {full_address}")
                
                # Price
                price = property_data.get('price') or property_data.get('zestimate')
                if price:
                    print(f"💰 Price: ${price:,}")
                
                # Property details
                beds = property_data.get('bedrooms') or property_data.get('beds')
                baths = property_data.get('bathrooms') or property_data.get('baths')
                sqft = property_data.get('livingArea') or property_data.get('sqft')
                
                if beds:
                    print(f"🛏️  Bedrooms: {beds}")
                if baths:
                    print(f"🛁 Bathrooms: {baths}")
                if sqft:
                    print(f"📐 Square Feet: {sqft:,}")
                
                # Property type
                prop_type_desc = property_data.get('propertyType') or property_data.get('homeType')
                if prop_type_desc:
                    print(f"🏘️  Property Type: {prop_type_desc}")
                    
        elif prop_type == 'apartment_url':
            # Handle apartment data structure (may be different)
            print("🏢 Apartment/Rental Complex Data Retrieved")
            if 'name' in data:
                print(f"   Name: {data['name']}")
            if 'address' in data:
                print(f"   Address: {data['address']}")
                
    except Exception as e:
        print(f"   Could not parse property details: {e}")
        print(f"   Available keys: {list(data.keys()) if isinstance(data, dict) else 'Not a dictionary'}")

def main():
    """Main function"""
    if len(sys.argv) != 2:
        print("🏠 Zillow Property Getter")
        print("=" * 40)
        print("\nUsage:")
        print("  python get_property.py <property_url_or_id>")
        print("\nExamples:")
        print('  python get_property.py "https://www.zillow.com/homedetails/123-Main-St/12345_zpid/"')
        print('  python get_property.py 12345678')
        print('  python get_property.py "https://www.zillow.com/apartments/city/complex/abc123/"')
        print("\n⚠️  Note: Without proxies, you may get rate-limited after a few requests.")
        sys.exit(1)
    
    property_input = sys.argv[1]
    
    print("🏠 ZILLOW PROPERTY GETTER")
    print("=" * 40)
    print("⚠️  Running without proxy - may get rate limited")
    print("💡 For production use, set up rotating residential proxies")
    print()
    
    # Get property details
    result = get_property_details(property_input)
    
    if result:
        print(f"\n✅ SUCCESS! Property data retrieved and saved.")
        print("📁 Check the generated JSON file for complete details.")
    else:
        print(f"\n❌ FAILED! Could not retrieve property data.")
        print("💡 Try:")
        print("   - Using a different property URL/ID")
        print("   - Setting up proxies to avoid rate limiting")
        print("   - Checking if the property URL is still valid")

if __name__ == "__main__":
    main()