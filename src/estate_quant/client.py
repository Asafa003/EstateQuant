from typing import Any, Optional, Dict, Union, List
from curl_cffi import requests
from curl_cffi.requests import AsyncSession
import json

from estate_quant.models import Property, SearchResponse, SearchResult
from estate_quant.parse import parse_body_home, parse_body_departments, parse_body

class BaseZillowClient:
    def __init__(self, proxy_url: Optional[str] = None):
        self.proxy_url = proxy_url
        self.headers = {
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
            "Accept-Language": "en",
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
            "Sec-Ch-Ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
            "Sec-Ch-Ua-Mobile": "?0",
            "Sec-Ch-Ua-Platform": '"Windows"',
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-User": "?1",
            "Upgrade-Insecure-Requests": "1",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
        }
        self.proxies = {"http": proxy_url, "https": proxy_url} if proxy_url else None

    def _prepare_search_data(self, pagination: int, search_value: str, ne_lat: float, ne_long: float, sw_lat: float, sw_long: float, zoom_value: int, filter_state: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        input_data = {
            "searchQueryState": {
                "isMapVisible": True,
                "isListVisible": True,
                "mapBounds": {
                    "north": ne_lat,
                    "east": ne_long,
                    "south": sw_lat,
                    "west": sw_long,
                },
                "filterState": filter_state,
                "mapZoom": zoom_value,
                "pagination": {
                    "currentPage": pagination,
                },
            },
            "wants": {
                "cat1": ["listResults", "mapResults"],
                "cat2": ["total"],
            },
            "requestId": 10,
            "isDebugRequest": False,
        }
        if search_value:
            input_data["searchQueryState"]["usersSearchTerm"] = search_value
        
        # Add additional filters
        for key in ['beds', 'baths', 'price']:
            min_val = kwargs.get(f'min_{key}')
            max_val = kwargs.get(f'max_{key}')
            if min_val is not None or max_val is not None:
                filter_obj = {}
                if min_val is not None: filter_obj["min"] = min_val
                if max_val is not None: filter_obj["max"] = max_val
                input_data["searchQueryState"]["filterState"][key] = filter_obj
        
        return input_data

class ZillowClient(BaseZillowClient):
    def get_property_by_url(self, url: str) -> Property:
        response = requests.get(url=url, headers=self.headers, proxies=self.proxies, impersonate="chrome124")
        response.raise_for_status()
        return parse_body_home(response.content)

    def get_property_by_id(self, zpid: Union[int, str]) -> Property:
        url = f"https://www.zillow.com/homedetails/any-title/{zpid}_zpid/"
        return self.get_property_by_url(url)

    def get_apartment_by_url(self, url: str) -> Dict[str, Any]:
        response = requests.get(url=url, headers=self.headers, proxies=self.proxies, impersonate="chrome124")
        response.raise_for_status()
        return parse_body_departments(response.content)

    def search(self, pagination: int, search_value: str, ne_lat: float, ne_long: float, sw_lat: float, sw_long: float, zoom_value: int, filter_state: Dict[str, Any], **kwargs) -> SearchResponse:
        input_data = self._prepare_search_data(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs)
        headers = self.headers.copy()
        headers["Content-Type"] = "application/json"
        headers["origin"] = "https://www.zillow.com"
        
        response = requests.put(
            url="https://www.zillow.com/async-create-search-page-state",
            json=input_data,
            headers=headers,
            proxies=self.proxies,
            impersonate="chrome124",
        )
        response.raise_for_status()
        data = response.json()
        search_results = data.get("cat1", {}).get("searchResults", {}).get("mapResults", [])
        
        results = []
        for res in search_results:
            results.append(SearchResult(
                zpid=res.get("zpid"),
                address=res.get("address"),
                price=res.get("price"),
                bedrooms=res.get("beds"),
                bathrooms=res.get("baths"),
                livingArea=res.get("area"),
                propertyType=res.get("hdpData", {}).get("homeInfo", {}).get("homeType"),
                imgSrc=res.get("imgSrc"),
                detailUrl=res.get("detailUrl")
            ))
            
        return SearchResponse(results=results, total_results=data.get("cat1", {}).get("searchResults", {}).get("totalResultCount", 0))

class AsyncZillowClient(BaseZillowClient):
    async def get_property_by_url(self, url: str) -> Property:
        async with AsyncSession(impersonate="chrome124") as s:
            response = await s.get(url=url, headers=self.headers, proxies=self.proxies)
            response.raise_for_status()
            return parse_body_home(response.content)

    async def get_property_by_id(self, zpid: Union[int, str]) -> Property:
        url = f"https://www.zillow.com/homedetails/any-title/{zpid}_zpid/"
        return await self.get_property_by_url(url)

    async def get_apartment_by_url(self, url: str) -> Dict[str, Any]:
        async with AsyncSession(impersonate="chrome124") as s:
            response = await s.get(url=url, headers=self.headers, proxies=self.proxies)
            response.raise_for_status()
            return parse_body_departments(response.content)

    async def search(self, pagination: int, search_value: str, ne_lat: float, ne_long: float, sw_lat: float, sw_long: float, zoom_value: int, filter_state: Dict[str, Any], **kwargs) -> SearchResponse:
        input_data = self._prepare_search_data(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs)
        headers = self.headers.copy()
        headers["Content-Type"] = "application/json"
        headers["origin"] = "https://www.zillow.com"
        
        async with AsyncSession(impersonate="chrome124") as s:
            response = await s.put(
                url="https://www.zillow.com/async-create-search-page-state",
                json=input_data,
                headers=headers,
                proxies=self.proxies,
            )
            response.raise_for_status()
            data = response.json()
            search_results = data.get("cat1", {}).get("searchResults", {}).get("mapResults", [])
            
            results = []
            for res in search_results:
                results.append(SearchResult(
                    zpid=res.get("zpid"),
                    address=res.get("address"),
                    price=res.get("price"),
                    bedrooms=res.get("beds"),
                    bathrooms=res.get("baths"),
                    livingArea=res.get("area"),
                    propertyType=res.get("hdpData", {}).get("homeInfo", {}).get("homeType"),
                    imgSrc=res.get("imgSrc"),
                    detailUrl=res.get("detailUrl")
                ))
                
            return SearchResponse(results=results, total_results=data.get("cat1", {}).get("searchResults", {}).get("totalResultCount", 0))
