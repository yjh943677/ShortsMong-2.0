"""사례 기반 타깃별 구성 규칙. AI 모델의 예측 결과가 아니다."""
from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class Scene:
    image: str
    seconds: float
    label: str
    caption: tuple[str, str]
    detail: str

DATE = (
    Scene("11.webp",3,"DATE / SPACE",("행궁동 데이트,","이런 분위기 어때요?"),"따뜻한 우드톤과 창가 좌석"),
    Scene("8.webp",3.5,"DATE / PASTA",("둘이서 고른","두 가지 파스타"),"서로 다른 소스의 파스타"),
    Scene("2.webp",2.5,"DATE / PIZZA",("피자 한 판도","함께 나눠 먹어요"),"피자 메뉴"),
    Scene("6.webp",2.5,"DATE / SIDE",("샐러드와 빵으로","가볍게 곁들여요"),"샐러드 · 빵"),
    Scene("3.jpg",2,"DATE / DINNER",("오늘은 조금 더","특별한 한 상"),"피자 · 스테이크 · 리소토"),
    Scene("9.webp",3,"DATE / MENU",("피자 16,000~18,000원","둘이 먹을 메뉴 고르기"),"메뉴판에 나온 가격"),
    Scene("5.webp",3,"LOCATION / ALTITUDE",("다음 데이트 코스에","얼티튜드 저장하기"),"수원 팔달구 화서문로45번길 9, 2층"),
)
FAMILY = (
    Scene("3.jpg",3,"FAMILY / TABLE",("가족 외식 장소,","메뉴부터 살펴보세요"),"피자 · 스테이크 · 리소토"),
    Scene("9.webp",3.5,"FAMILY / MENU",("피자 16,000~18,000원","스테이크 25,000~29,000원"),"메뉴판에 나온 가격"),
    Scene("2.webp",2.5,"FAMILY / PIZZA",("함께 나눠 먹는","피자 한 판"),"피자 메뉴"),
    Scene("8.webp",2.5,"FAMILY / PASTA",("각자의 입맛에 맞춰","파스타도 골라요"),"서로 다른 소스의 파스타"),
    Scene("6.webp",2,"FAMILY / SIDE",("샐러드와 빵까지","식사에 곁들여요"),"샐러드 · 빵"),
    Scene("11.webp",3,"FAMILY / SPACE",("가족과 식사할","매장 내부 모습"),"창가 · 테이블 좌석"),
    Scene("5.webp",3,"LOCATION / ALTITUDE",("행궁동 얼티튜드","매장은 건물 2층"),"수원 팔달구 화서문로45번길 9"),
)
PLANS = {"date20": DATE, "family40": FAMILY}
PURPOSES = {"date","family","friends","travel"}
AGES = {"all","10","20","30","40","50"}

def select_plan(purpose: str, age: str) -> dict:
    if purpose not in PURPOSES or age not in AGES:
        raise ValueError("지원하지 않는 방문 목적 또는 연령대입니다.")
    key = purpose + age
    if key not in PLANS:
        return {"key":purpose, "tailored":False, "photos":["1.webp","2.webp","3.jpg","4.jpg","5.webp","6.webp","7.webp"], "scenes":[], "duration":19.5}
    scenes = PLANS[key]
    return {"key":key, "tailored":True, "photos":[s.image for s in scenes],
            "scenes":[asdict(s) for s in scenes], "duration":sum(s.seconds for s in scenes)}

def validate_plans():
    assert len(DATE) == len(FAMILY) == 7
    assert len({s.image for s in DATE}) == 7
    assert {s.image for s in DATE} == {s.image for s in FAMILY}
    assert [s.image for s in DATE] != [s.image for s in FAMILY]
    assert sum(s.seconds for s in DATE) == sum(s.seconds for s in FAMILY) == 19.5
