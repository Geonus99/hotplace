# Hotplace

지역 축제 및 관광지 데이터를 지도에 시각화하는 프로젝트

## 설치
pip install -r requirements.txt

## 실행
- 데이터 수집: python fetch/fetch.py
- 서버 실행: python app.py

## 폴더구조
```
hotplace/
├── .env
├── .gitignore
├── requirements.txt
├── app.py                      # 진입점
│
├── src/
│   ├── controller/
│   │   └── map_controller.py   # 요청 받아서 응답 (나중에 API화 할 때)
│   │
│   ├── service/
│   │   ├── festival_service.py # 축제 비즈니스 로직
│   │   └── tourist_service.py  # 관광지 비즈니스 로직
│   │
│   ├── repository/
│   │   ├── festival_repo.py    # 축제 DB 쿼리
│   │   └── tourist_repo.py     # 관광지 DB 쿼리
│   │
│   └── infrastructure/
│       ├── db.py               # DB 연결 관리
│       └── tour_api.py         # TourAPI 호출 관리
│
├── fetch/
│   └── fetch.py                # 데이터 수집 스크립트
│
├── static/
│   ├── css/
│   ├── js/
│   └── img/
│
├── templates/                  # 나중에 프론트 팀원이 여기 작업
│   └── map.html
│
└── db/
    └── schema.sql
```