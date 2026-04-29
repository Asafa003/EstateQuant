from estate_quant.client import ZillowClient, AsyncZillowClient
from estate_quant.models import Property, SearchResponse, SearchResult, Address, School, PriceHistoryEntry, TaxHistoryEntry

# Backward compatibility wrappers
def get_from_home_id(zpid: int, proxy_url: str = None):
    client = ZillowClient(proxy_url=proxy_url)
    return client.get_property_by_id(zpid).model_dump()

def get_from_home_url(url: str, proxy_url: str = None):
    client = ZillowClient(proxy_url=proxy_url)
    return client.get_property_by_url(url).model_dump()

def get_from_department_url(url: str, proxy_url: str = None):
    client = ZillowClient(proxy_url=proxy_url)
    return client.get_apartment_by_url(url)

def get_from_department_id(zpid: str, proxy_url: str = None):
    url = f"https://www.zillow.com/apartments/texas/the-lennox/{zpid}"
    return get_from_department_url(url, proxy_url)

async def async_get_from_home_id(zpid: int, proxy_url: str = None):
    client = AsyncZillowClient(proxy_url=proxy_url)
    prop = await client.get_property_by_id(zpid)
    return prop.model_dump()

async def async_get_from_home_url(url: str, proxy_url: str = None):
    client = AsyncZillowClient(proxy_url=proxy_url)
    prop = await client.get_property_by_url(url)
    return prop.model_dump()

def for_sale(pagination, search_value, **kwargs):
    proxy_url = kwargs.pop('proxy_url', None)
    client = ZillowClient(proxy_url=proxy_url)
    filter_state = {"isAllHomes": {"value": True}}
    return client.search(pagination, search_value, filter_state=filter_state, **kwargs).model_dump()

def for_rent(pagination, search_value, **kwargs):
    proxy_url = kwargs.pop('proxy_url', None)
    client = ZillowClient(proxy_url=proxy_url)
    filter_state = {"isForRent": {"value": True}, "isAllHomes": {"value": True}}
    return client.search(pagination, search_value, filter_state=filter_state, **kwargs).model_dump()

def sold(pagination, search_value, **kwargs):
    proxy_url = kwargs.pop('proxy_url', None)
    client = ZillowClient(proxy_url=proxy_url)
    filter_state = {"isRecentlySold": {"value": True}, "isAllHomes": {"value": True}}
    return client.search(pagination, search_value, filter_state=filter_state, **kwargs).model_dump()

from estate_quant.utils import parse_proxy

# Deprecated/Misspelled aliases
get_from_deparment_id = get_from_department_id
get_from_deparment_url = get_from_department_url
