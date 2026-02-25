from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from BaseModel import *
from BaseModel import Base


# Предполагается, что модели из предыдущего ответа импортированы как Base, Unit, и т.д.
# Здесь создаем движок (в данном примере SQLite для простоты теста)
def seed_data(session):
    # 1. Единицы
    pcs = Unit(name="шт");
    kg = Unit(name="кг")
    session.add_all([pcs, kg]);
    session.flush()

    # 2. Номенклатура
    steel = Nomenclature(name="Сталь", article="M1", unit_id=kg.id, type=NomenclatureType.RAW_MATERIAL)
    frame = Nomenclature(name="Рама", article="S1", unit_id=pcs.id, type=NomenclatureType.SEMI_FINISHED)
    bike = Nomenclature(name="Велосипед", article="F1", unit_id=pcs.id, type=NomenclatureType.FINISHED_PRODUCT)
    session.add_all([steel, frame, bike]);
    session.flush()

    # 3. Спецификация на Раму (Полуфабрикат - тип 2)
    spec_frame = Specification(
        product_id=frame.id,
        product_type=frame.type,  # Теперь передаем тип явно
        quantity=1
    )
    session.add(spec_frame);
    session.flush()

    # Материал для рамы (Сталь - тип 1)
    m1 = SpecMaterial(
        spec_id=spec_frame.id,
        material_id=steel.id,
        material_type=steel.type,  # Теперь передаем тип явно
        quantity=5.0,
        step_number=1
    )
    session.add(m1)

    session.commit()
    print("Данные успешно загружены!")


# Запуск
engine = create_engine("sqlite:///production.db")
Base.metadata.drop_all(engine)  # Удаляем старое, чтобы применить новые Constraint
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
with Session() as session:
    seed_data(session)