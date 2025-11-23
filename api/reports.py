from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from repositories.report_repo import ReportRepository
from services.report_service import ReportService
from dependencies.role_deps import require_role

router = APIRouter(prefix="/reports", tags=["reports"])

def get_report_service(db: Session = Depends(get_db)):
    repo = ReportRepository(db)
    return ReportService(repo)

@router.get("/admin/clients-cars")
def admin_clients_cars(
    current_user: dict = Depends(require_role("app_admin")),
    service: ReportService = Depends(get_report_service)
):
    return service.admin_clients_cars()

@router.get("/admin/parts-suppliers")
def admin_parts_suppliers(
    current_user: dict = Depends(require_role("app_admin")),
    service: ReportService = Depends(get_report_service)
):
    return service.admin_parts_suppliers()

@router.get("/master/orders")
def master_orders(
    current_user: dict = Depends(require_role("service_master")),
    service: ReportService = Depends(get_report_service)
):
    return service.master_report(current_user.user_phone)

@router.get("/master/orders/{order_id}/parts")
def master_order_parts(
    order_id: int,
    current_user: dict = Depends(require_role("service_master")),
    service: ReportService = Depends(get_report_service)
):
    return service.get_order_parts(current_user.user_phone, order_id)
