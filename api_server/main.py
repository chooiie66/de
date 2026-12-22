'''
- 고객 데이터 전달 -> 평가 -> 응답
- pydantic 라이브러리를 사용해 구조, 유효성 검사 등 자동 제공
- 요청 데이터 => [{},{},{}]
    [
        {
            "user_id": "guest01"        # 고객ID
            "income" : 50000000         # 년소득
            "loan_amt" : 100000000      # 대출 총액 
        }
         , ...
    ]
- 응답 데이터 => [{},{},{}]
    [
        {
            "user_id": "guest01"        # 고객ID
            "credit_score" : 900        # 0점 ~ 1000점
            "grade" : "A"               # S급, A급, B급, C급, ...                   
        }
         , ...
    ]
'''
# 1. 모듈 가져오기
from fastapi import FastAPI

# 2. 앱 생성 camel 표기법을 쓰므로 FastAPI는 클래스다
app = FastAPI()

# 3. 라우팅 구성 (특정 URL의 요청을 특정 함수가 처리 하도록 패턴 정의)
@app.get("/")
def home():
    return {"msg":"홈페이지"} # 응답은 dict -> 자동으로 직렬화 -> 문자열 -> json