from src.service.festival_service import sync_festivals
from src.service.tourist_service import sync_tourists
from src.infrastructure.db import get_connection
from datetime import date

# 지난 축제 정리
def clean_old_festivals():
    conn = get_connection()
    cursor = conn.cursor()
    today = date.today().strftime("%Y%m%d")
    cursor.execute("DELETE FROM festival WHERE end_date < %s", (today,))
    count = cursor.rowcount
    conn.commit()
    cursor.close()
    conn.close()
    print(f"지난 축제 {count}개 삭제 완료")

print("지난 축제 정리 중...")
clean_old_festivals()

print("축제 데이터 수집 중...")
count = sync_festivals()
print(f"축제 저장 완료: {count}개")

print("관광지 데이터 수집 중...")
count = sync_tourists()
print(f"관광지 저장 완료: {count}개")