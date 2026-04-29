from typing import Any, Dict, Optional
from estate_quant.client import ZillowClient, AsyncZillowClient

def for_sale(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    filter_state = {"sortSelection": {"value": "globalrelevanceex"}, "isAllHomes": {"value": True}}
    return client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs).model_dump()

async def async_for_sale(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    filter_state = {"sortSelection": {"value": "globalrelevanceex"}, "isAllHomes": {"value": True}}
    res = await client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs)
    return res.model_dump()

def for_rent(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    filter_state = {
        "sortSelection": {"value": "priorityscore"},
        "isForRent": {"value": True},
        "isAllHomes": {"value": True},
    }
    return client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs).model_dump()

async def async_for_rent(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    filter_state = {
        "sortSelection": {"value": "priorityscore"},
        "isForRent": {"value": True},
        "isAllHomes": {"value": True},
    }
    res = await client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs)
    return res.model_dump()

def sold(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    filter_state = {
        "sortSelection": {"value": "globalrelevanceex"},
        "isRecentlySold": {"value": True},
        "isAllHomes": {"value": True},
    }
    return client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs).model_dump()

async def async_sold(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    filter_state = {
        "sortSelection": {"value": "globalrelevanceex"},
        "isRecentlySold": {"value": True},
        "isAllHomes": {"value": True},
    }
    res = await client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs)
    return res.model_dump()

def search(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    filter_state: dict[str, Any],
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    return client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs).model_dump()

async def async_search(
    pagination: int,
    search_value: str,
    ne_lat: float,
    ne_long: float,
    sw_lat: float,
    sw_long: float,
    zoom_value: int,
    filter_state: dict[str, Any],
    proxy_url: str | None = None,
    **kwargs
) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    res = await client.search(pagination, search_value, ne_lat, ne_long, sw_lat, sw_long, zoom_value, filter_state, **kwargs)
    return res.model_dump()
