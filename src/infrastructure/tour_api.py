import requests
from dotenv import load_dotenv
from datetime import date
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://apis.data.go.kr/B551011/KorService2"

def fetch_festivals():
    today = date.today().strftime("%Y%m%d")
    return _fetch_all(
        endpoint="/searchFestival2",
        params_extra=f"arrange=A&eventStartDate={today}"
    )

def fetch_tourists():
    return _fetch_all(
        endpoint="/areaBasedList2",
        params_extra="arrange=A&contentTypeId=12"
    )

def _fetch_all(endpoint, params_extra):
    PAGE_SIZE = 100
    page = 1
    results = []

    while True:
        url = f"{BASE_URL}{endpoint}?serviceKey={API_KEY}&numOfRows={PAGE_SIZE}&pageNo={page}&MobileOS=ETC&MobileApp=TestApp&_type=json&{params_extra}"
        response = requests.get(url)
        body = response.json()["response"]["body"]

        items = body["items"]["item"]
        if not isinstance(items, list):
            items = [items]

        results.extend(items)

        if page * PAGE_SIZE >= int(body["totalCount"]):
            break
        page += 1

    return results