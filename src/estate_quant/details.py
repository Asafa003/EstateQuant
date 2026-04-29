from typing import Any, Union
from estate_quant.client import ZillowClient, AsyncZillowClient
from estate_quant.models import Property

def get_from_home_id(property_id: int, proxy_url: str | None = None) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    return client.get_property_by_id(property_id).model_dump()

async def async_get_from_home_id(property_id: int, proxy_url: str | None = None) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    prop = await client.get_property_by_id(property_id)
    return prop.model_dump()

def get_from_department_id(department_id: str, proxy_url: str | None = None) -> dict[str, Any]:
    url = f"https://www.zillow.com/apartments/texas/the-lennox/{department_id}"
    return get_from_department_url(url, proxy_url)

async def async_get_from_department_id(department_id: str, proxy_url: str | None = None) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    url = f"https://www.zillow.com/apartments/texas/the-lennox/{department_id}"
    return await client.get_apartment_by_url(url)

# Aliases for backward compatibility
get_from_deparment_id = get_from_department_id
async_get_from_deparment_id = async_get_from_department_id

def get_from_department_url(department_url: str, proxy_url: str | None = None) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    return client.get_apartment_by_url(department_url)

async def async_get_from_department_url(department_url: str, proxy_url: str | None = None) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    return await client.get_apartment_by_url(department_url)

# Aliases for backward compatibility
get_from_deparment_url = get_from_department_url
async_get_from_deparment_url = async_get_from_department_url

def get_from_home_url(home_url: str, proxy_url: str | None = None) -> dict[str, Any]:
    client = ZillowClient(proxy_url=proxy_url)
    return client.get_property_by_url(home_url).model_dump()

async def async_get_from_home_url(home_url: str, proxy_url: str | None = None) -> dict[str, Any]:
    client = AsyncZillowClient(proxy_url=proxy_url)
    prop = await client.get_property_by_url(home_url)
    return prop.model_dump()
