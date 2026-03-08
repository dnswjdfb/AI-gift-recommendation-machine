import os
import mysql.connector  # MySQL과 연결하기 위한 라이브러리
import json              # JSON 문자열 ↔ 파이썬 객체 변환용
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

class DatabaseManager:
    def __init__(self):
        # MySQL 데이터베이스에 연결 (.env 파일의 정보 사용)
        self.db = mysql.connector.connect(
            host=os.getenv("DB_HOST"),        # DB 서버 주소
            user=os.getenv("DB_USER"),        # DB 계정
            password=os.getenv("DB_PASSWORD"),# DB 비밀번호
            database=os.getenv("DB_NAME"),    # 사용할 데이터베이스 이름
            use_pure=True
        )

        # cursor 객체 생성
        # dictionary=True → SELECT 결과를 딕셔너리 형태로 반환
        # 예: {"username": "john", "password": "1234"}
        self.cursor = self.db.cursor(dictionary=True)

    # --------------------------
    # 유저 정보 가져오기
    # --------------------------
    def get_user(self, username):
        # username에 해당하는 유저 검색 SQL 실행
        self.cursor.execute(
            "SELECT * FROM users WHERE username=%s",
            (username,)  # %s에 안전하게 값 바인딩
        )

        # 한 줄 결과 가져오기
        user = self.cursor.fetchone()

        # 유저가 존재하면 favorites(JSON 문자열)를 리스트로 변환
        if user:
            user["favorites"] = json.loads(user["favorites"])

        # 조회된 유저 딕셔너리 반환, 없으면 None
        return user

    # --------------------------
    # 새 유저 추가
    # --------------------------
    def create_user(self, username, password):
        # INSERT SQL 실행
        # favorites는 처음에 빈 리스트([])를 JSON 문자열로 저장
        self.cursor.execute(
            "INSERT INTO users (username, password, favorites) VALUES (%s, %s, %s)",
            (username, password, json.dumps([]))
        )

        # INSERT 후 실제 DB에 반영
        self.db.commit()

    # --------------------------
    # 즐겨찾기 수정
    # --------------------------
    def update_favorites(self, username, favorites):
        # favorites 리스트 → JSON 문자열로 변환 후 DB 저장
        self.cursor.execute(
            "UPDATE users SET favorites=%s WHERE username=%s",
            (json.dumps(favorites), username)
        )

        # UPDATE 후 실제 DB에 반영
        self.db.commit()