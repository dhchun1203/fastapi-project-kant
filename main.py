# fastapi 패키지에서 FastAPI 클래스를 가져온다.
from fastapi import FastAPI
from routers.items import router as items_router
app = FastAPI(title="상품 API")

# GET, POST, PUT, PATCH, DELETE 
# @ : 데코레이터 문법 - 아래 메서드를 추가하겠다는 의미
# URL 경로 / -> 서버의 root 경로
@app.get('/')
def root():
  return {"message": "Hello World!"}

# http://localhost:8000/ping
@app.get('/ping')
def check_server():
  return {"status" : "pong"}

# 상품에 관련된 라우터를 FastAPI에 등록
app.include_router(items_router)