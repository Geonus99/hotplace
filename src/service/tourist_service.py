from src.infrastructure.tour_api import fetch_tourists
from src.repository.tourist_repo import insert_tourists, get_all_tourists

def sync_tourists():
    items = fetch_tourists()
    count = insert_tourists(items)
    return count

def get_tourists():
    return get_all_tourists()