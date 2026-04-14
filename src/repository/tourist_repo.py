from src.infrastructure.db import get_connection

def insert_tourists(items):
    conn = get_connection()
    cursor = conn.cursor()
    count = 0

    for item in items:
        lat = item.get("mapy")
        lng = item.get("mapx")

        # 좌표 없거나 한국 범위 벗어나면 스킵
        if not lat or not lng:
            continue
        if not (33 <= float(lat) <= 39 and 124 <= float(lng) <= 132):
            continue

        cursor.execute("""
            INSERT IGNORE INTO tourist 
                (content_id, title, addr, lat, lng, image_url)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            item.get("contentid"),
            item.get("title"),
            item.get("addr1"),
            item.get("mapy"),
            item.get("mapx"),
            item.get("firstimage")
        ))
        count += cursor.rowcount

    conn.commit()
    cursor.close()
    conn.close()
    return count

def get_all_tourists():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT title, addr, lat, lng, image_url FROM tourist")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows