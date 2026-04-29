from typing import List, Optional, Dict, Any, Union
from pydantic import BaseModel, Field, HttpUrl
from datetime import date

class Address(BaseModel):
    streetAddress: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zipcode: Optional[str] = None
    neighborhood: Optional[str] = None
    community: Optional[str] = None
    subdivision: Optional[str] = None

class School(BaseModel):
    name: str
    rating: Optional[int] = None
    distance: Optional[float] = None
    grades: Optional[str] = None
    type: Optional[str] = None
    level: Optional[str] = None

class PriceHistoryEntry(BaseModel):
    date: Optional[str] = None
    event: Optional[str] = None
    price: Optional[int] = None
    priceChangeRate: Optional[float] = None
    source: Optional[str] = None

class TaxHistoryEntry(BaseModel):
    time: Optional[int] = None
    taxPaid: Optional[float] = None
    taxIncreaseRate: Optional[float] = None
    value: Optional[float] = None
    valueIncreaseRate: Optional[float] = None

class RiskScores(BaseModel):
    floodFactor: Optional[int] = None
    fireFactor: Optional[int] = None
    noiseScore: Optional[int] = None

class WalkScores(BaseModel):
    walkScore: Optional[int] = None
    transitScore: Optional[int] = None
    bikeScore: Optional[int] = None
    description: Optional[str] = None

class Property(BaseModel):
    zpid: Union[int, str]
    url: Optional[str] = None
    status: Optional[str] = None
    price: Optional[int] = None
    zestimate: Optional[int] = None
    rentZestimate: Optional[int] = None
    bedrooms: Optional[float] = None
    bathrooms: Optional[float] = None
    livingArea: Optional[int] = None
    livingAreaUnits: Optional[str] = "sqft"
    lotSize: Optional[float] = None
    lotAreaUnits: Optional[str] = None
    yearBuilt: Optional[int] = None
    address: Address
    description: Optional[str] = None
    photos: List[str] = Field(default_factory=list)
    propertyType: Optional[str] = None
    taxHistory: List[TaxHistoryEntry] = Field(default_factory=list)
    priceHistory: List[PriceHistoryEntry] = Field(default_factory=list)
    schools: List[School] = Field(default_factory=list)
    riskScores: Optional[RiskScores] = None
    walkScores: Optional[WalkScores] = None
    currency: str = "USD"
    daysOnZillow: Optional[int] = None
    is_fsbo: bool = False
    is_foreclosure: bool = False
    motivation_signals: List[str] = Field(default_factory=list)

class SearchResult(BaseModel):
    zpid: Union[int, str]
    address: Optional[str] = None
    price: Optional[int] = None
    bedrooms: Optional[float] = None
    bathrooms: Optional[float] = None
    livingArea: Optional[int] = None
    propertyType: Optional[str] = None
    listingType: Optional[str] = None
    imgSrc: Optional[str] = None
    hasImage: bool = True
    detailUrl: Optional[str] = None
    statusType: Optional[str] = None

class SearchResponse(BaseModel):
    results: List[SearchResult] = Field(default_factory=list)
    total_results: int = 0
    current_page: int = 1
