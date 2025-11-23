from repositories.report_repo import ReportRepository

class ReportService:
    def __init__(self, repo: ReportRepository):
        self.repo = repo

    def admin_clients_cars(self):
        rows = self.repo.get_clients_cars()
        return [dict(r._mapping) for r in rows]

    def admin_parts_suppliers(self):
        rows = self.repo.get_parts_suppliers()
        return [dict(r._mapping) for r in rows]

    def master_report(self, phone: str):
        return [dict(r._mapping) for r in self.repo.get_my_active_orders(phone)]

    def get_order_parts(self, phone: str, order_id: int):
        return [dict(r._mapping) for r in self.repo.get_order_parts(phone, order_id)]
