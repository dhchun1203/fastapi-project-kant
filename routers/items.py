from fastapi import APIRouter

router = APIRouter(prefix="/items", tags=['상품'])

# ===================================
# 경로 데코레이터 item_id
# http://127.0.0.1:8000/items/123

# 쿼리 매개변수 q: query, search, keyword, prod_id...
# http://127.0.0.1:8000/items/123?q=abc
# ===================================
@router.get("/{item_id}")
def read_item(item_id : int, q: str | None = None):
  return {"item_id" : item_id, "q" : q}


