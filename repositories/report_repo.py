from sqlalchemy.orm import Session
from sqlalchemy import func
from models.db_models import (
    Client, Car, ModelBMW, Employee, Order, OrdersParts,
    Parts, Supplier, SupplierPart
)

class ReportRepository:
    def __init__(self, db: Session):
        self.db = db

    # === АДМИН: Клиенты и их автомобили ===
    def get_clients_cars(self):
        return (
            self.db.query(
                Client.full_name.label("ФИО клиента"),
                Client.phone.label("Телефон"),
                Client.email.label("Email"),
                Car.vin.label("VIN автомобиля"),
                Car.license_plate.label("Госномер"),
                ModelBMW.model_name.label("Модель автомобиля"),
                Car.production_year.label("Год выпуска")
            )
            .join(Car, Client.client_id == Car.client_id)
            .join(ModelBMW, Car.model_id == ModelBMW.model_id)
            .all()
        )

    # === АДМИН: Детали и поставщики ===
    def get_parts_suppliers(self):
        return (
            self.db.query(
                Parts.part_name.label("Название детали"),
                Parts.part_id.label("Каталожный номер"),
                Parts.base_price.label("Цена"),
                Parts.quantity_in_stock.label("Количество на складе"),
                Supplier.supplier_name.label("Название поставщика"),
                SupplierPart.supplier_price.label("Цена у поставщика"),
                SupplierPart.delivery_time_days.label("Срок поставки (дней)")
            )
            .join(SupplierPart, Parts.part_id == SupplierPart.part_id)
            .join(Supplier, SupplierPart.supplier_id == Supplier.supplier_id)
            .all()
        )

    # === МАСТЕР: Мои активные заказы ===
    def get_my_active_orders(self, phone: str):
        return (
            self.db.query(
                Order.order_id.label("ID заказа"),
                Order.order_date.label("Дата заказа"),
                Order.status.label("Статус"),
                Car.vin.label("VIN автомобиля"),
                Car.license_plate.label("Госномер"),
                ModelBMW.model_name.label("Модель"),
                Client.full_name.label("ФИО клиента")
            )
            .join(Employee, Order.employee_id == Employee.employee_id)
            .join(Car, Order.car_id == Car.car_id)
            .join(ModelBMW, Car.model_id == ModelBMW.model_id)
            .join(Client, Car.client_id == Client.client_id)
            .filter(Employee.phone == phone)
            .filter(Order.status.in_(["Pending", "In progress"]))
            .all()
        )

    # === МАСТЕР: Детали по заказу ===
    def get_order_parts(self, phone: str, order_id: int):
        # Сначала убедимся, что заказ принадлежит сотруднику с этим телефоном
        employee = self.db.query(Employee.employee_id).filter(Employee.phone == phone).first()
        if not employee:
            raise ValueError("Сотрудник не найден")
        employee_id = employee[0]

        order = self.db.query(Order.order_id).filter(
            Order.order_id == order_id,
            Order.employee_id == employee_id
        ).first()
        if not order:
            raise ValueError("Заказ не найден или не принадлежит вам")

        return (
            self.db.query(
                OrdersParts.order_id.label("ID заказа"),
                Parts.part_name.label("Название детали"),
                Parts.part_id.label("Каталожный номер"),
                OrdersParts.quantity_used.label("Количество"),
                OrdersParts.price_at_moment.label("Цена на момент заказа"),
                Parts.quantity_in_stock.label("Остаток на складе")
            )
            .join(Parts, OrdersParts.part_id == Parts.part_id)
            .filter(OrdersParts.order_id == order_id)
            .all()
        )
