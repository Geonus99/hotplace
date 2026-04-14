from src.infrastructure.db import get_connection

def insert_festivals(items):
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
            INSERT IGNORE INTO festival 
                (content_id, title, addr, start_date, end_date, lat, lng, image_url)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            item.get("contentid"),
            item.get("title"),
            item.get("addr1"),
            item.get("eventstartdate"),
            item.get("eventenddate"),
            item.get("mapy"),
            item.get("mapx"),
            item.get("firstimage")
        ))
        count += cursor.rowcount

    conn.commit()
    cursor.close()
    conn.close()
    return count

def get_all_festivals():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT title, addr, lat, lng, start_date, end_date, image_url FROM festival")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows