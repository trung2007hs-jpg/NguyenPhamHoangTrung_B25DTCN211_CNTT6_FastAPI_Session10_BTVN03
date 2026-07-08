# 1. Phân tích I/ O
# - Input (InventoryCreate): Gồm 2 chuỗi dữ liệu là warehouse_code và location. Trường id không truyền từ client vì đây là khóa chính tự động tăng trong DB.
# - Output:
#   + Thành công (200 OK): Trả về JSON { "message": "Success", "data": ... } chứa bản ghi vừa tạo.
#   + Thất bại (400 Bad Request): Trả về chuỗi thông báo lỗi: "Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng".
# 2. Thiết kế
# - B1: Tiếp nhận warehouse_code và location từ request body của Client.
# - B2: Gọi Dependency Injection get_db để khởi tạo phiên kết nối (Session).
# - B3: Chạy câu lệnh SELECT thông qua .query().filter().first() để tìm mã kho trùng lặp.
# - B4: Nếu kết quả trả về khác None, lập tức kích hoạt raise HTTPException(400) để chặn đứng luồng xử lý và báo lỗi về Client, tránh lỗi sập hệ thống (IntegrityError).
# - B5: Nếu không trùng, thực hiện lệnh ghi dữ liệu (add, commit, refresh) và trả về kết quả thành công.

from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends
from database import get_db, engine
from models import Base
from schemas import InventoryCreate
from services import create_inventory_service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post('/inventories')
def create_inventory(inventory: InventoryCreate, db: Session = Depends(get_db)):
    data = create_inventory_service(inventory, db)
    return {
        'message': 'Success',
        'data': data
    }