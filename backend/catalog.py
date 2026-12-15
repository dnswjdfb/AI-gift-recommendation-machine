# AI 키가 없거나 AI 호출이 실패했을 때 쓰는 기본 선물 목록.
# 가격은 2025~2026년 국내 온라인 판매가를 참고한 대략적인 범위입니다.
#
# 필드: 이름, 분류, (최저가, 최고가), 검색어, 한 줄 설명,
#       관계, 상황, 관심사, 스타일, 나이대, 성별(any/f/m)
ALL_REL = ["parent", "partner", "friend", "coworker", "sibling", "teacher"]
ALL_AGE = ["20s", "30s", "40s", "50s", "60s"]

_RAW = [
    # --- 요리 / 커피 ---
    ("핸드드립 커피 세트", "커피", (30000, 60000), "핸드드립 세트 드리퍼", "드리퍼·서버·필터가 한 번에, 아침이 조금 느긋해져요.", ["friend", "coworker", "partner", "sibling"], ["birthday", "housewarming", "thanks"], ["coffee"], ["practical", "sentimental"], ["20s", "30s", "40s"], "any"),
    ("스페셜티 원두 정기 구독 (3개월)", "커피", (45000, 90000), "원두 정기구독", "매달 다른 산지의 원두가 도착해 고르는 재미가 있어요.", ["friend", "partner", "coworker", "sibling"], ["birthday", "thanks", "casual"], ["coffee"], ["consumable", "experience"], ["20s", "30s", "40s"], "any"),
    ("프리미엄 티 샘플러", "차", (20000, 40000), "티 샘플러 선물세트", "여러 가지 차를 조금씩 맛볼 수 있는 상자.", ALL_REL, ["thanks", "holiday", "cheer", "casual"], ["coffee", "health"], ["consumable", "sentimental"], ALL_AGE, "any"),
    ("전동 그라인더", "커피", (60000, 150000), "전동 커피 그라인더", "원두를 매번 갈아 마시면 향이 확실히 달라요.", ["partner", "friend", "sibling", "parent"], ["birthday", "housewarming", "anniversary"], ["coffee"], ["practical"], ["30s", "40s", "50s"], "any"),
    ("무쇠 주물 냄비", "주방", (80000, 250000), "무쇠 주물냄비", "오래 쓸수록 길이 드는 냄비, 요리 좋아하는 분께.", ["parent", "partner", "sibling", "friend"], ["housewarming", "birthday", "anniversary"], ["cooking", "interior"], ["practical"], ["30s", "40s", "50s", "60s"], "any"),
    ("올리브오일·발사믹 세트", "식품", (25000, 50000), "올리브오일 발사믹 선물세트", "요리에 바로 쓰는 고급 식재료라 실패가 적어요.", ALL_REL, ["holiday", "housewarming", "thanks"], ["cooking"], ["consumable", "practical"], ["30s", "40s", "50s", "60s"], "any"),
    ("셰프 나이프", "주방", (50000, 180000), "셰프나이프 식도", "잘 드는 칼 하나가 요리 시간을 바꿔요.", ["partner", "friend", "sibling"], ["birthday", "housewarming"], ["cooking"], ["practical"], ["30s", "40s"], "any"),
    ("원데이 쿠킹 클래스", "체험", (60000, 120000), "원데이 쿠킹클래스", "함께 만들고 먹는 하루짜리 경험 선물.", ["partner", "friend", "sibling"], ["anniversary", "birthday", "casual"], ["cooking"], ["experience"], ["20s", "30s", "40s"], "any"),
    # --- 운동 / 건강 / 캠핑 ---
    ("스마트워치", "전자기기", (200000, 450000), "스마트워치", "운동 기록부터 알림까지, 매일 차는 선물.", ["partner", "parent", "sibling"], ["birthday", "anniversary", "congrats"], ["fitness", "tech", "health"], ["practical"], ["20s", "30s", "40s", "50s"], "any"),
    ("폼롤러·마사지볼 세트", "운동", (20000, 45000), "폼롤러 마사지볼", "운동 후 뭉친 근육을 풀어 주는 기본템.", ["friend", "coworker", "sibling"], ["birthday", "cheer", "casual"], ["fitness", "health"], ["practical"], ["20s", "30s", "40s"], "any"),
    ("무선 마사지건", "건강", (60000, 200000), "마사지건", "어깨·종아리 피로를 집에서 풀 수 있어요.", ["parent", "partner", "sibling", "friend"], ["birthday", "holiday", "thanks"], ["fitness", "health"], ["practical"], ["30s", "40s", "50s", "60s"], "any"),
    ("목·어깨 안마기", "건강", (70000, 200000), "목어깨 안마기", "부모님 선물로 오래 사랑받는 아이템.", ["parent"], ["birthday", "holiday", "thanks"], ["health"], ["practical"], ["50s", "60s"], "any"),
    ("홍삼 선물세트", "건강식품", (50000, 150000), "홍삼 선물세트", "명절·감사 인사로 무난하고 어른들이 반기는 선물.", ["parent", "teacher", "coworker"], ["holiday", "thanks"], ["health"], ["consumable"], ["40s", "50s", "60s"], "any"),
    ("프리미엄 견과류 선물세트", "식품", (30000, 60000), "견과류 선물세트", "매일 한 줌, 건강 챙기라는 마음을 담기 좋아요.", ALL_REL, ["holiday", "thanks", "cheer"], ["health"], ["consumable"], ["30s", "40s", "50s", "60s"], "any"),
    ("캠핑 체어", "캠핑", (50000, 180000), "캠핑의자 릴렉스체어", "캠핑장에서 가장 오래 머무는 자리.", ["partner", "friend", "sibling", "parent"], ["birthday", "casual"], ["camping", "travel"], ["practical"], ["20s", "30s", "40s", "50s"], "any"),
    ("감성 랜턴", "캠핑", (30000, 90000), "캠핑 랜턴 감성", "캠핑에도, 집 조명으로도 쓰기 좋은 은은한 불빛.", ["partner", "friend", "sibling"], ["birthday", "housewarming", "casual"], ["camping", "interior"], ["sentimental", "practical"], ["20s", "30s", "40s"], "any"),
    ("경량 등산 스틱", "아웃도어", (40000, 120000), "카본 등산스틱", "무릎 부담을 줄여 주는 등산 필수품.", ["parent", "coworker"], ["birthday", "holiday"], ["camping", "fitness"], ["practical"], ["40s", "50s", "60s"], "any"),
    ("보온 텀블러", "생활", (25000, 50000), "보온 텀블러", "매일 들고 다니는 물건이라 자주 생각나는 선물.", ALL_REL, ["thanks", "congrats", "casual", "birthday"], ["coffee", "camping", "travel"], ["practical"], ["20s", "30s", "40s", "50s"], "any"),
    # --- 취미 ---
    ("무선 노이즈캔슬링 헤드폰", "전자기기", (250000, 450000), "노이즈캔슬링 헤드폰", "출퇴근길을 조용한 개인 공간으로 바꿔 줘요.", ["partner", "sibling", "child"], ["birthday", "congrats", "anniversary"], ["music", "tech", "travel"], ["practical"], ["10s", "20s", "30s"], "any"),
    ("블루투스 스피커", "전자기기", (60000, 200000), "블루투스 스피커", "방 안 분위기를 바꾸는 가장 쉬운 방법.", ["friend", "partner", "sibling", "child"], ["birthday", "housewarming"], ["music", "interior", "tech"], ["practical", "sentimental"], ["10s", "20s", "30s"], "any"),
    ("LP 턴테이블", "음악", (150000, 400000), "블루투스 턴테이블", "좋아하는 앨범을 판으로 듣는 즐거움.", ["partner", "friend", "sibling"], ["birthday", "anniversary", "housewarming"], ["music", "interior"], ["sentimental"], ["20s", "30s", "40s"], "any"),
    ("콘서트·공연 티켓", "체험", (80000, 200000), "공연 티켓 예매", "같이 보러 가자는 말까지 함께 줄 수 있는 선물.", ["partner", "friend", "sibling", "parent"], ["birthday", "anniversary", "casual"], ["music"], ["experience"], ["10s", "20s", "30s", "40s", "50s"], "any"),
    ("전자책 리더기", "전자기기", (150000, 300000), "전자책 리더기 이북리더", "가방 속 도서관, 책 좋아하는 분께 오래 쓰여요.", ["partner", "parent", "sibling", "friend"], ["birthday", "congrats"], ["reading", "tech", "travel"], ["practical"], ["20s", "30s", "40s", "50s"], "any"),
    ("독서대·북라이트 세트", "독서", (25000, 60000), "독서대 북라이트", "편하게 오래 읽게 도와주는 도구.", ["friend", "teacher", "parent", "coworker"], ["thanks", "birthday", "cheer"], ["reading"], ["practical"], ALL_AGE, "any"),
    ("책 정기구독 서비스 (3개월)", "독서", (30000, 60000), "도서 정기구독", "큐레이터가 고른 책이 매달 도착해요.", ["friend", "partner", "sibling"], ["birthday", "cheer", "casual"], ["reading"], ["experience", "sentimental"], ["20s", "30s", "40s"], "any"),
    ("게임 기프트카드", "게임", (30000, 100000), "게임 기프트카드", "원하는 게임을 직접 고르게 해 주는 선물.", ["friend", "sibling", "child", "partner"], ["birthday", "congrats", "casual"], ["gaming"], ["practical"], ["10s", "20s", "30s"], "any"),
    ("무선 게임 패드", "게임", (60000, 100000), "무선 게임패드 컨트롤러", "PC·콘솔 모두 쓰기 좋은 컨트롤러.", ["friend", "sibling", "child", "partner"], ["birthday"], ["gaming", "tech"], ["practical"], ["10s", "20s", "30s"], "m"),
    ("기계식 키보드", "전자기기", (80000, 200000), "기계식 키보드", "치는 맛이 있는 키보드, 책상 앞이 즐거워져요.", ["friend", "sibling", "partner", "coworker"], ["birthday", "congrats"], ["gaming", "tech"], ["practical"], ["10s", "20s", "30s"], "any"),
    ("수채화 드로잉 세트", "공예", (30000, 80000), "수채화 물감 세트", "새 취미를 시작하기 좋은 입문 세트.", ["friend", "partner", "sibling", "child", "parent"], ["birthday", "cheer", "casual"], ["craft"], ["sentimental", "experience"], ["10s", "20s", "30s", "50s", "60s"], "any"),
    ("도자기 공방 원데이 클래스", "체험", (50000, 100000), "도자기 원데이클래스", "직접 빚은 그릇을 남기는 경험 선물.", ["partner", "friend", "sibling"], ["anniversary", "birthday", "casual"], ["craft", "interior"], ["experience", "sentimental"], ["20s", "30s", "40s"], "any"),
    ("필름 카메라", "카메라", (80000, 250000), "필름카메라", "느리게 찍고 기다리는 즐거움.", ["partner", "friend", "sibling"], ["birthday", "anniversary"], ["travel", "craft"], ["sentimental"], ["20s", "30s"], "any"),
    ("여행용 파우치 세트", "여행", (20000, 50000), "여행용 파우치 세트", "짐 정리를 깔끔하게, 여행 자주 가는 분께.", ALL_REL, ["birthday", "cheer", "casual"], ["travel"], ["practical"], ["20s", "30s", "40s"], "any"),
    ("호텔 숙박권", "체험", (150000, 400000), "호텔 숙박권", "잠깐 일상을 떠나는 하룻밤.", ["parent", "partner"], ["anniversary", "birthday", "thanks"], ["travel"], ["experience"], ["30s", "40s", "50s", "60s"], "any"),
    # --- 패션 / 뷰티 ---
    ("캐시미어 머플러", "패션", (80000, 250000), "캐시미어 머플러", "겨울 내내 두르는 따뜻한 선물.", ["parent", "partner", "teacher"], ["birthday", "holiday", "anniversary", "thanks"], ["fashion"], ["practical", "sentimental"], ["30s", "40s", "50s", "60s"], "any"),
    ("가죽 카드지갑", "패션", (40000, 150000), "가죽 카드지갑", "매일 꺼내 쓰는 물건이라 오래 기억돼요.", ["partner", "friend", "sibling", "coworker"], ["birthday", "congrats", "anniversary"], ["fashion"], ["practical"], ["20s", "30s", "40s"], "any"),
    ("니치 향수", "뷰티", (100000, 300000), "니치향수", "취향이 확실한 분께 어울리는 선물.", ["partner", "friend", "sibling"], ["birthday", "anniversary"], ["beauty", "fashion"], ["sentimental"], ["20s", "30s", "40s"], "any"),
    ("핸드크림 선물세트", "뷰티", (15000, 40000), "핸드크림 선물세트", "부담 없이 건네기 좋은 대표 소모품.", ALL_REL, ["thanks", "holiday", "cheer", "casual"], ["beauty"], ["consumable"], ALL_AGE, "any"),
    ("실크 파자마", "패션", (80000, 200000), "실크 파자마", "하루를 기분 좋게 마무리하게 해 주는 옷.", ["partner", "parent"], ["anniversary", "birthday"], ["fashion", "beauty"], ["sentimental", "practical"], ["20s", "30s", "40s", "50s"], "f"),
    ("남성 그루밍 세트", "뷰티", (30000, 80000), "남성 스킨케어 세트", "스킨케어 입문용으로 좋은 구성.", ["partner", "friend", "sibling", "coworker"], ["birthday", "congrats"], ["beauty"], ["consumable", "practical"], ["20s", "30s", "40s"], "m"),
    ("립 & 블러셔 세트", "뷰티", (30000, 70000), "립 블러셔 선물세트", "누구나 하나쯤 더 갖고 싶은 컬러 화장품.", ["partner", "friend", "sibling"], ["birthday", "anniversary"], ["beauty"], ["consumable"], ["10s", "20s", "30s"], "f"),
    ("데일리 실버 반지", "주얼리", (50000, 150000), "실버 반지", "매일 끼는 작은 반짝임.", ["partner"], ["anniversary", "birthday"], ["fashion"], ["sentimental"], ["20s", "30s"], "f"),
    ("가죽 벨트", "패션", (60000, 200000), "가죽 벨트", "정장에도 캐주얼에도 쓰는 기본 아이템.", ["parent", "partner", "sibling"], ["birthday", "holiday", "congrats"], ["fashion"], ["practical"], ["30s", "40s", "50s", "60s"], "m"),
    # --- 인테리어 / 생활 ---
    ("디퓨저·캔들 세트", "인테리어", (25000, 60000), "디퓨저 캔들 선물세트", "공간에 향을 더하는 집들이 단골 선물.", ALL_REL, ["housewarming", "thanks", "birthday", "casual"], ["interior", "beauty"], ["consumable", "sentimental"], ["20s", "30s", "40s"], "any"),
    ("무드등", "인테리어", (30000, 80000), "무드등 인테리어 조명", "밤 분위기를 바꾸는 작은 조명.", ["partner", "friend", "sibling", "child"], ["housewarming", "birthday", "casual"], ["interior"], ["sentimental"], ["10s", "20s", "30s"], "any"),
    ("호텔식 수건 세트", "생활", (30000, 70000), "호텔수건 선물세트", "누구에게나 필요하고 받아서 곤란할 일이 없어요.", ALL_REL, ["housewarming", "holiday", "thanks"], ["interior"], ["practical", "consumable"], ALL_AGE, "any"),
    ("반려식물과 화분", "식물", (20000, 60000), "반려식물 화분", "초록 한 점이 집 분위기를 바꿔요.", ALL_REL, ["housewarming", "congrats", "cheer"], ["interior"], ["sentimental"], ["20s", "30s", "40s", "50s"], "any"),
    ("무선 충전 스탠드", "전자기기", (30000, 80000), "무선충전 거치대", "책상 위 정리와 충전을 한 번에.", ["coworker", "friend", "sibling", "partner"], ["birthday", "congrats", "thanks"], ["tech"], ["practical"], ["20s", "30s", "40s"], "any"),
    ("전기 포트", "주방", (40000, 120000), "전기포트 디자인", "디자인 좋은 포트는 주방의 인테리어가 돼요.", ["friend", "sibling", "parent"], ["housewarming"], ["coffee", "interior", "cooking"], ["practical"], ["20s", "30s", "40s", "50s"], "any"),
    ("로봇청소기", "가전", (250000, 500000), "로봇청소기", "청소 시간을 돌려주는 큰 선물.", ["parent", "partner", "sibling"], ["housewarming", "holiday", "anniversary"], ["tech", "interior"], ["practical"], ["30s", "40s", "50s", "60s"], "any"),
    # --- 술 ---
    ("와인과 와인잔 세트", "주류", (50000, 150000), "와인 선물세트 잔", "같이 마시자는 마음을 담은 선물.", ["partner", "friend", "coworker", "parent"], ["housewarming", "anniversary", "congrats", "holiday"], ["drinks"], ["sentimental", "consumable"], ["30s", "40s", "50s"], "any"),
    ("전통주 샘플러", "주류", (30000, 70000), "전통주 선물세트", "지역 양조장의 술을 골고루 맛보는 세트.", ["parent", "coworker", "friend", "teacher"], ["holiday", "thanks", "congrats"], ["drinks"], ["consumable", "experience"], ["30s", "40s", "50s", "60s"], "any"),
    ("위스키 글라스 세트", "주류", (40000, 100000), "위스키잔 세트", "홈바를 꾸미는 분께 어울리는 잔.", ["partner", "friend", "coworker", "parent"], ["birthday", "housewarming", "congrats"], ["drinks", "interior"], ["practical", "sentimental"], ["30s", "40s", "50s"], "any"),
    # --- 반려동물 ---
    ("반려동물 자동 급수기", "반려동물", (30000, 70000), "고양이 강아지 정수기 급수기", "물을 늘 깨끗하게, 반려인의 걱정을 덜어 줘요.", ["friend", "sibling", "coworker", "partner"], ["birthday", "housewarming", "casual"], ["pet"], ["practical"], ["20s", "30s", "40s"], "any"),
    ("반려동물 수제 간식 세트", "반려동물", (20000, 40000), "반려동물 수제간식", "주인보다 반려동물이 더 좋아하는 선물.", ALL_REL, ["birthday", "thanks", "casual"], ["pet"], ["consumable"], ALL_AGE, "any"),
    ("반려동물 사진 액자·일러스트", "반려동물", (30000, 80000), "반려동물 일러스트 주문제작", "반려동물 사진으로 만든 세상에 하나뿐인 그림.", ["friend", "partner", "parent", "sibling"], ["birthday", "anniversary", "cheer"], ["pet", "craft"], ["sentimental"], ["20s", "30s", "40s", "50s"], "any"),
    # --- 감성 / 기타 ---
    ("맞춤 각인 만년필", "문구", (50000, 200000), "각인 만년필", "이름을 새겨 오래 간직하는 선물.", ["parent", "teacher", "coworker", "partner"], ["congrats", "thanks", "birthday"], ["reading", "craft"], ["sentimental", "practical"], ["30s", "40s", "50s", "60s"], "any"),
    ("포토북 제작", "추억", (30000, 80000), "포토북 제작", "함께한 사진을 한 권으로, 기념일에 특히 좋아요.", ["partner", "parent", "friend"], ["anniversary", "birthday", "thanks"], ["travel", "craft"], ["sentimental"], ["20s", "30s", "40s", "50s", "60s"], "any"),
    ("꽃다발 정기배송 (1개월)", "꽃", (40000, 100000), "꽃 정기구독", "한 달 동안 매주 새 꽃이 도착해요.", ["partner", "parent", "friend"], ["anniversary", "birthday", "cheer", "congrats"], ["interior"], ["sentimental", "consumable"], ["20s", "30s", "40s", "50s", "60s"], "any"),
    ("모바일 백화점 상품권", "상품권", (30000, 300000), "모바일 상품권", "고르기 어려울 때 가장 확실한 선택.", ["parent", "teacher", "coworker"], ["holiday", "thanks", "congrats"], [], ["practical"], ["30s", "40s", "50s", "60s"], "any"),
    ("디저트 케이크 기프티콘", "디저트", (25000, 45000), "케이크 기프티콘", "생일 당일에 바로 보낼 수 있는 선물.", ALL_REL + ["child"], ["birthday", "cheer", "casual"], [], ["consumable"], ["10s", "20s", "30s", "40s"], "any"),
    ("응원 간식 박스", "간식", (15000, 35000), "간식 선물박스", "시험·마감 기간에 힘내라고 보내는 상자.", ["friend", "sibling", "child", "coworker"], ["cheer", "casual"], [], ["consumable"], ["10s", "20s", "30s"], "any"),
    ("학용품·다이어리 세트", "문구", (20000, 50000), "다이어리 문구세트", "새 학기·새해에 쓰기 좋은 문구 세트.", ["child", "sibling", "friend"], ["congrats", "holiday", "birthday"], ["craft", "reading"], ["practical", "sentimental"], ["10s", "20s"], "any"),
    ("레고·브릭 세트", "장난감", (40000, 200000), "레고 세트", "아이도 어른도 몰입하는 조립의 즐거움.", ["child", "partner", "friend", "sibling"], ["birthday", "holiday", "casual"], ["craft", "gaming"], ["experience"], ["10s", "20s", "30s"], "any"),
]

KEYS = ("name", "category", "price", "keyword", "desc", "relations", "occasions", "interests", "styles", "ages", "gender")
CATALOG = [dict(zip(KEYS, row)) for row in _RAW]
