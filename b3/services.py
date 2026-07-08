from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import InventoryModel
from schemas import InventoryCreate

def create_inventory_service(inventory: InventoryCreate, db: Session):
    existing = db.query(InventoryModel).filter(InventoryModel.warehouse_code == inventory.warehouse_code).first()
    if existing:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng")

    new_inventory = InventoryModel(warehouse_code=inventory.warehouse_code, location=inventory.location)
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    return new_inventory