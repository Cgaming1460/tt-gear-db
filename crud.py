"""
CRUD stands for:
- Create: Add new records to the database.
- Read: Retrieve records from the database.
- Update: Modify existing records in the database.
- Delete: Remove records from the database.
"""

import json
from database import SessionLocal
from models import Rubber, Brand, Blade
from sqlalchemy.orm import joinedload

# ----------------------------
# BRAND HELPERS
# ----------------------------

def get_or_create_brand(db, name):
    brand = db.query(Brand).filter(Brand.name == name).first()

    if not brand:
        brand = Brand(name=name)
        db.add(brand)
        db.commit()
        db.refresh(brand)

    return brand


# ----------------------------
# CREATE
# ----------------------------


def create_rubber(
        model_name,
        brand_name=None,
        hardness_list=None,
        thickness_list=None,
        rubber_type=None,
        session=None
):

    created_here = False

    if session is None:
        db = SessionLocal()
        created_here = True
    else:
        db = session

    brand = None
    if brand_name:
        brand = get_or_create_brand(db, brand_name)

    rubber = Rubber(
        model_name=model_name,
        hardness=hardness_list,
        rubber_type=rubber_type,
        thickness=thickness_list if thickness_list else None,
        brand_id=brand.id if brand else None
    )

    db.add(rubber)
    db.commit()
    db.refresh(rubber)

    if created_here:
        db.close()
    return rubber

def create_blade(
        model_name,
        brand_name=None,
        ply=None,
        outer_veneer=None,
        first_material=None,
        second_material=None,
        core_material=None,
        weight=None,
        thickness=None,
        handle_type=None,
        session=None,
):
    created_here = False
    if session is None:
        db = SessionLocal()
        created_here = True
    else:
        db = session

    brand = None
    if brand_name:
        brand = get_or_create_brand(db, brand_name)

    blade = Blade(
        model_name=model_name,
        ply=ply,
        outer_veneer=outer_veneer,
        first_material=first_material,
        second_material=second_material,
        core_material=core_material,
        weight=weight,
        thickness=thickness,
        handle_type=handle_type,
        brand_id=brand.id if brand else None
    )

    db.add(blade)
    db.commit()
    db.refresh(blade)

    if created_here:
        db.close()
    return blade
# ----------------------------
# READ
# ----------------------------

def get_rubber(brand_name, rubber_name):

    db = SessionLocal()

    try:
        rubber = (
            db.query(Rubber)
            .join(Brand)
            .filter(
                Brand.name == brand_name,
                Rubber.model_name == rubber_name
            )
            .first()
        )

        return rubber

    finally:
        db.close()

def get_blade(brand_name, blade_name):

    db = SessionLocal()

    try:
        blade = (
            db.query(Blade)
            .join(Brand)
            .filter(
                Brand.name == brand_name,
                Blade.model_name == blade_name
            )
            .first()
        )

        return blade

    finally:
        db.close()

def get_all_rubbers():
    db = SessionLocal()

    results = (
        db.query(Rubber)
        .options(joinedload(Rubber.brand))
        .all()
    )

    db.close()
    return results


def get_rubbers_by_brand(brand_name):
    db = SessionLocal()

    results = (
        db.query(Rubber)
        .join(Brand)
        .options(joinedload(Rubber.brand))
        .filter(Brand.name == brand_name)
        .all()
    )

    db.close()
    return results

def get_blades_by_brand(brand_name):
    db = SessionLocal()

    results = (
        db.query(Blade)
        .join(Brand)
        .options(joinedload(Blade.brand))
        .filter(Brand.name == brand_name)
        .all()
    )

    db.close()
    return results

def get_hard_rubbers(min_hardness):
    db = SessionLocal()

    results = (
        db.query(Rubber)
        .filter(Rubber.hardness >= min_hardness)
        .all()
    )

    db.close()
    return results

def get_all_brands():
    db = SessionLocal()

    results = db.query(Brand).all()

    db.close()
    return results


# ----------------------------
# DELETE
# ----------------------------

# Deletes the row with the given primary key (id) from the rubbers table
def delete_record(primary_key, session=None, table="rubber"):
    created_here = False
    record = None

    if session is None:
        db = SessionLocal()
        created_here = True
    else:
        db = session

    if table.lower() == "rubber":
        record = db.query(Rubber).filter(Rubber.id == primary_key).first()
    elif table.lower() == "blade":
        record = db.query(Blade).filter(Blade.id == primary_key).first()
    elif table.lower() == "brand":
        record = db.query(Brand).filter(Brand.id == primary_key).first()

    if record:
        db.delete(record)
        db.commit()
        success = True
    else:
        success = False

    if created_here:
        db.close()

    return success

