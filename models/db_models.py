from sqlalchemy import (
    Column, Integer, String, Date, DECIMAL,
    ForeignKey, CheckConstraint
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Client(Base):
    __tablename__ = "clients"

    client_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    phone = Column(String(20), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)

class BodyType(Base):
    __tablename__ = "body_types"

    body_type_id = Column(Integer, primary_key=True)
    body_type_name = Column(String(50), unique=True, nullable=False)

class ModelBMW(Base):
    __tablename__ = "models_bmw"

    model_id = Column(Integer, primary_key=True)
    model_name = Column(String(50), nullable=False)
    year_from = Column(Integer, CheckConstraint("year_from >= 1900"))
    year_to = Column(Integer, CheckConstraint("year_to >= year_from"))
    body_type_id = Column(Integer, ForeignKey("body_types.body_type_id"))

class Car(Base):
    __tablename__ = "cars"

    car_id = Column(Integer, primary_key=True)
    vin = Column(String(50), unique=True, nullable=False)
    license_plate = Column(String(20), unique=True, nullable=False)
    production_year = Column(Integer, CheckConstraint("production_year >= 1900"))
    model_id = Column(Integer, ForeignKey("models_bmw.model_id"))
    client_id = Column(Integer, ForeignKey("clients.client_id"))

class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    position = Column(String(50), nullable=False)
    phone = Column(String(20), unique=True, nullable=False)

class Discount(Base):
    __tablename__ = "discounts"

    discount_id = Column(Integer, primary_key=True)
    discount_percent = Column(Integer, CheckConstraint("discount_percent BETWEEN 0 AND 100"))
    description = Column(String(100))

class Parts(Base):
    __tablename__ = "parts"

    part_id = Column(Integer, primary_key=True)
    part_name = Column(String(100), nullable=False)
    base_price = Column(DECIMAL(10,2), CheckConstraint("base_price > 0"))
    quantity_in_stock = Column(Integer, CheckConstraint("quantity_in_stock >= 0"))

class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id = Column(Integer, primary_key=True)
    supplier_name = Column(String(100), nullable=False)
    phone = Column(String(20), unique=True, nullable=False)
    address = Column(String(150), nullable=False)

class SupplierPart(Base):
    __tablename__ = "suppliers_parts"

    supplier_id = Column(Integer, ForeignKey("suppliers.supplier_id"), primary_key=True)
    part_id = Column(Integer, ForeignKey("parts.part_id"), primary_key=True)

    supplier_price = Column(DECIMAL(10,2), CheckConstraint("supplier_price > 0"))
    delivery_time_days = Column(Integer, CheckConstraint("delivery_time_days > 0"))

class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    car_id = Column(Integer, ForeignKey("cars.car_id"))
    employee_id = Column(Integer, ForeignKey("employees.employee_id"))
    order_date = Column(Date, nullable=False)
    status = Column(
        String(20),
        CheckConstraint("status IN ('Pending', 'In progress', 'Completed')")
    )
    discount_id = Column(Integer, ForeignKey("discounts.discount_id"))

class OrdersParts(Base):
    __tablename__ = "orders_parts"

    order_id = Column(Integer, ForeignKey("orders.order_id"), primary_key=True)
    part_id = Column(Integer, ForeignKey("parts.part_id"), primary_key=True)

    quantity_used = Column(Integer, CheckConstraint("quantity_used > 0"))
    price_at_moment = Column(DECIMAL(10,2), CheckConstraint("price_at_moment > 0"))

