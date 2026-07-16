from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db

from schemas import (
    WarehouseCreate,
    WarehouseDetailResponse,
    PackageUpdate
)

from service import (
    create_warehouse_service,
    get_warehouse_detail_service,
    update_package_service,
    delete_waybill_service
)
Base.metadata.create_all(bind=engine)
app = FastAPI()

# thêm mới
@app.post(
    "/warehouses",
    status_code=status.HTTP_201_CREATED
)
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return create_warehouse_service(
        warehouse,
        db
    )

# lấy thei id
@app.get(
    "/warehouses/{warehouse_id}",
    response_model=WarehouseDetailResponse
)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    return get_warehouse_detail_service(
        warehouse_id,
        db
    )

# cnhat
@app.patch(
    "/packages/{package_id}"
)
def update_package(
    package_id: int,
    package: PackageUpdate,
    db: Session = Depends(get_db)
):
    return update_package_service(
        package_id,
        package,
        db
    )

# xóa
@app.delete(
    "/waybills/{waybill_id}"
)
def delete_waybill(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    return delete_waybill_service(
        waybill_id,
        db
    )