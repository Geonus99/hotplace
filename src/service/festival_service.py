from src.infrastructure.tour_api import fetch_festivals
from src.repository.festival_repo import insert_festivals, get_all_festivals

def sync_festivals():
    items = fetch_festivals()
    count = insert_festivals(items)
    return count

def get_festivals():
    return get_all_festivals()