from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Warehouse, Package, Waybill

def create_warehouse_service(data, db: Session):
    try:
        warehouse = Warehouse(**data.model_dump())

        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)

        return warehouse

    except Exception:
        db.rollback()
        raise HTTPException(500, "Lỗi tạo nhà kho")

def get_warehouse_detail_service(warehouse_id: int, db: Session):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if warehouse is None:
        raise HTTPException(404, "Không tìm thấy nhà kho")

    return warehouse


def update_package_service(
    package_id: int,
    data,
    db: Session
):

    package = db.query(Package).filter(
        Package.id == package_id
    ).first()

    if package is None:
        raise HTTPException(404, "Không tìm thấy kiện hàng")

    try:

        update_data = data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(package, key, value)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise HTTPException(500, "Cập nhật thất bại")

def delete_waybill_service(
    waybill_id: int,
    db: Session
):

    waybill = db.query(Waybill).filter(
        Waybill.id == waybill_id
    ).first()

    if waybill is None:
        raise HTTPException(404, "Không tìm thấy vận đơn")

    try:

        db.delete(waybill)

        db.commit()

        return {
            "message": "Xóa vận đơn thành công"
        }

    except Exception:
        db.rollback()
        raise HTTPException(500, "Xóa thất bại")