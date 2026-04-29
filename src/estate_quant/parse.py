from html import unescape
from json import loads
from typing import Any, List, Dict, Optional

from bs4 import BeautifulSoup  # type: ignore

from estate_quant.utils import remove_space, get_nested_value
from estate_quant.models import (
    Property, Address, School, PriceHistoryEntry, 
    TaxHistoryEntry, RiskScores, WalkScores
)

def parse_body_home(body: bytes) -> Property:
    """parse HTML content to retrieve Property model"""
    componentProps = parse_body(body)
    if not componentProps:
        return None
        
    data_raw = get_nested_value(componentProps, "gdpClientCache")
    if not data_raw:
        return None
    
    try:
        property_json = loads(data_raw)
    except Exception:
        return None
        
    raw_prop = {}
    for data in property_json.values():
        if isinstance(data, dict) and "property" in data:
            raw_prop = data.get("property")
            break
            
    if not raw_prop:
        return None

    # Motivation signals
    description = raw_prop.get("description", "")
    motivation_signals = []
    keywords = ["motivated seller", "cash only", "needs tlc", "as-is", "handyman special", "investor special"]
    if description:
        desc_lower = description.lower()
        for kw in keywords:
            if kw in desc_lower:
                motivation_signals.append(kw.title())

    # Address
    raw_addr = raw_prop.get("address", {})
    address = Address(
        streetAddress=raw_addr.get("streetAddress"),
        city=raw_addr.get("city"),
        state=raw_addr.get("state"),
        zipcode=raw_addr.get("zipcode"),
        neighborhood=raw_addr.get("neighborhood"),
        community=raw_addr.get("community"),
        subdivision=raw_addr.get("subdivision")
    )

    # Schools
    schools = []
    for s in raw_prop.get("schools", []):
        schools.append(School(
            name=s.get("name"),
            rating=s.get("rating"),
            distance=s.get("distance"),
            grades=s.get("grades"),
            level=s.get("level"),
            type=s.get("type")
        ))
    
    # Also check resoFacts for schools
    reso = raw_prop.get("resoFacts", {})
    if not schools:
        for level in ["elementary", "middleOrJunior", "high"]:
            name = reso.get(f"{level}School")
            if name:
                schools.append(School(name=name, level=level.capitalize()))

    # Price History
    price_history = []
    for ph in raw_prop.get("priceHistory", []):
        price_history.append(PriceHistoryEntry(
            date=ph.get("date"),
            event=ph.get("event"),
            price=ph.get("price"),
            priceChangeRate=ph.get("priceChangeRate"),
            source=ph.get("source")
        ))

    # Tax History
    tax_history = []
    for th in raw_prop.get("taxHistory", []):
        tax_history.append(TaxHistoryEntry(
            time=th.get("time"),
            taxPaid=th.get("taxPaid"),
            taxIncreaseRate=th.get("taxIncreaseRate"),
            value=th.get("value"),
            valueIncreaseRate=th.get("valueIncreaseRate")
        ))

    # Risk Scores
    risk = RiskScores(
        floodFactor=raw_prop.get("floodFactor"),
        fireFactor=raw_prop.get("fireFactor"),
        noiseScore=raw_prop.get("noiseScore")
    )

    # Walk Scores
    walk = WalkScores(
        walkScore=raw_prop.get("walkScore", {}).get("walkscore") if isinstance(raw_prop.get("walkScore"), dict) else None,
        transitScore=raw_prop.get("transitScore", {}).get("transit_score") if isinstance(raw_prop.get("transitScore"), dict) else None,
        bikeScore=raw_prop.get("bikeScore", {}).get("bikescore") if isinstance(raw_prop.get("bikeScore"), dict) else None,
        description=raw_prop.get("walkScore", {}).get("description") if isinstance(raw_prop.get("walkScore"), dict) else None
    )

    # Photos
    photos = []
    for photo in raw_prop.get("responsivePhotos", []):
        if "url" in photo:
            photos.append(photo["url"])

    return Property(
        zpid=raw_prop.get("zpid"),
        url=raw_prop.get("hdpUrl"),
        status=raw_prop.get("homeStatus"),
        price=raw_prop.get("price"),
        zestimate=raw_prop.get("zestimate"),
        rentZestimate=raw_prop.get("rentZestimate"),
        bedrooms=raw_prop.get("bedrooms"),
        bathrooms=raw_prop.get("bathrooms"),
        livingArea=raw_prop.get("livingArea"),
        yearBuilt=raw_prop.get("yearBuilt"),
        address=address,
        description=description,
        photos=photos,
        propertyType=raw_prop.get("homeType"),
        taxHistory=tax_history,
        priceHistory=price_history,
        schools=schools,
        riskScores=risk,
        walkScores=walk,
        currency=raw_prop.get("currency", "USD"),
        daysOnZillow=raw_prop.get("daysOnZillow"),
        is_fsbo=raw_prop.get("listing_sub_type", {}).get("is_FSBO", False),
        is_foreclosure=raw_prop.get("listing_sub_type", {}).get("is_foreclosure", False),
        motivation_signals=motivation_signals
    )

def parse_body_departments(body: bytes) -> dict[str, Any]:
    """parse HTML content to retrieve JSON data (Keeping dict for now as it's complex)"""
    componentProps = parse_body(body)
    if not componentProps:
        return {}
    department_json = get_nested_value(componentProps, "initialReduxState.gdp")
    return department_json if department_json else {}

def parse_body(body: bytes) -> dict[str, Any]:
    soup = BeautifulSoup(body, "html.parser")
    selection = soup.select_one("#__NEXT_DATA__")
    if selection:
        try:
            htmlData = selection.getText()
            htmlData = remove_space(unescape(htmlData))
            data = loads(htmlData)
            return get_nested_value(data, "props.pageProps.componentProps")
        except Exception:
            return None
    return None
