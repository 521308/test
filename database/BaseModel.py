from enum import IntEnum
from datetime import datetime
from typing import List, Optional
from sqlalchemy import ForeignKey, String, Integer, Float, Boolean, CheckConstraint, DateTime, func,ForeignKeyConstraint, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

class Base(DeclarativeBase):
    pass

engine = create_engine("sqlite:///production.db")
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine, expire_on_commit=False)



# --- Справочники ---

class NomenclatureType(IntEnum):
    RAW_MATERIAL = 1
    SEMI_FINISHED = 2
    FINISHED_PRODUCT = 3

class Unit(Base):
    __tablename__ = "units"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)

class Nomenclature(Base):
    __tablename__ = "nomenclature"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    article: Mapped[str] = mapped_column(String(100), unique=True)
    unit_id: Mapped[int] = mapped_column(ForeignKey("units.id"))
    type: Mapped[NomenclatureType] = mapped_column(Integer)
    
    # Это позволяет ссылаться на пару (id, type) из других таблиц
    __table_args__ = (UniqueConstraint("id", "type"),)

class Workshop(Base):
    __tablename__ = "workshops"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    # Связь с оборудованием
    equipments: Mapped[List["Equipment"]] = relationship(back_populates="workshop")

class Equipment(Base):
    __tablename__ = "equipment"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    workshop_id: Mapped[int] = mapped_column(ForeignKey("workshops.id"))
    workshop: Mapped["Workshop"] = relationship(back_populates="equipments")

class WorkType(Base):
    __tablename__ = "work_types"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    hourly_rate: Mapped[float] = mapped_column(Float) # Стоимость часа

# --- Производство (Спецификации) ---

class Specification(Base):
    __tablename__ = "specifications"
    id: Mapped[int] = mapped_column(primary_key=True)
    product_id: Mapped[int] = mapped_column(nullable=False)
    product_type: Mapped[int] = mapped_column(nullable=False)
    quantity: Mapped[float] = mapped_column(default=1.0)
    is_active: Mapped[bool] = mapped_column(default=True)

    __table_args__ = (
        CheckConstraint("product_type IN (2, 3)", name="check_spec_output_type"),
        ForeignKeyConstraint(
            ["product_id", "product_type"],
            ["nomenclature.id", "nomenclature.type"]
        ),
    )

class SpecMaterial(Base):
    __tablename__ = "spec_materials"
    id: Mapped[int] = mapped_column(primary_key=True)
    spec_id: Mapped[int] = mapped_column(ForeignKey("specifications.id"))
    material_id: Mapped[int] = mapped_column(nullable=False)
    material_type: Mapped[int] = mapped_column(nullable=False)
    quantity: Mapped[float] = mapped_column()
    step_number: Mapped[int] = mapped_column()
    sub_spec_id: Mapped[Optional[int]] = mapped_column(ForeignKey("specifications.id"))

    __table_args__ = (
        # ЗАМЕНА ПОДЗАПРОСА: Проверяем, что тип НЕ равен 3 (Готовая продукция)
        CheckConstraint("material_type IN (1, 2)", name="check_material_input_type"),
        ForeignKeyConstraint(
            ["material_id", "material_type"],
            ["nomenclature.id", "nomenclature.type"]
        ),
    )

class SpecLabor(Base):
    __tablename__ = "spec_labor"
    id: Mapped[int] = mapped_column(primary_key=True)
    spec_id: Mapped[int] = mapped_column(ForeignKey("specifications.id"))
    work_type_id: Mapped[int] = mapped_column(ForeignKey("work_types.id"))
    hours: Mapped[float] = mapped_column()
    step_number: Mapped[int] = mapped_column()

# --- Склад и Движение (FIFO) ---

class Warehouse(Base):
    __tablename__ = "warehouses"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

class StockBatch(Base):
    """Таблица партий для реализации FIFO и расчета себестоимости"""
    __tablename__ = "stock_batches"
    id: Mapped[int] = mapped_column(primary_key=True)
    nomenclature_id: Mapped[int] = mapped_column(ForeignKey("nomenclature.id"))
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    incoming_quantity: Mapped[float] = mapped_column() # Сколько зашло
    remaining_quantity: Mapped[float] = mapped_column() # Сколько осталось (для FIFO)
    purchase_price: Mapped[float] = mapped_column() # Цена за единицу
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

class InventoryTransaction(Base):
    """Регистр всех движений для отчетов"""
    __tablename__ = "inventory_transactions"
    id: Mapped[int] = mapped_column(primary_key=True)
    nomenclature_id: Mapped[int] = mapped_column(ForeignKey("nomenclature.id"))
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"))
    quantity: Mapped[float] = mapped_column() # Положительное (приход), отрицательное (расход)
    transaction_type: Mapped[str] = mapped_column() # 'purchase', 'sale', 'production', 'transfer'
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())