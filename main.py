# fastapi 패키지에서 FastAPI 클래스를 가져온다.
from fastapi import FastAPI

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

# 경로 데코레이터
# /post/[id] 동적 uri 처리
@app.get("/items/{item_id}")
def read_item(item_id : int):
  return {"item_id" : item_id}