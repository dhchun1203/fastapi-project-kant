from fastapi import APIRouter
from models.item import Item

router = APIRouter(prefix="/items", tags=['상품'])

# ===================================
# 경로 데코레이터 item_id
# http://127.0.0.1:8000/items/123

# 쿼리 매개변수 q: query, search, keyword, prod_id...
# http://127.0.0.1:8000/items/123?q=abc&price=20000
# ===================================
@router.get("/{item_id}") 
def read_item(item_id : int) -> Item :
  # DB에서 해당 item_id 쿼리 리턴하는 상품명을 반환
  return Item(id=item_id, name="기계식 키보드")

# 상품 ID, 가격, 수량을 입력받아서 합계금액을 반환 라우터
# http://localhost:8000/items/1234?price=1000&qty=5

@router.get("/total/{item_id}")
def sum_price(item_id : int, price: int = 1000, qty: int = 5):
  sum = price * qty
  return {"item_id" : item_id, "sum" : sum}




