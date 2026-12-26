from sqlalchemy.orm import Session
from database import engine, Base
import models  # IMPORTANT: registers tables
import crud


# ----------------------------
# 1. INITIALISE DATABASE
# ----------------------------
continue_loop = True
usr_choice = input("Do you want to reset the database? (y/n): ")

if usr_choice.lower() == 'y':
    # Drop all tables (WARNING: this deletes ALL data!)
    Base.metadata.drop_all(bind=engine)
    print("Database reset! All tables dropped.")
else:
    print("Database not reset. Existing data is safe.")


Base.metadata.create_all(bind=engine)
print("Database ready!")

while continue_loop:
    first_choice = input("Do you want to add or remove data? 1: Add, 2: Remove, 3: Nothing: ")

    if first_choice == '1':

        add_data = input("What do you want to add? (1: Rubber, 2: Blade, 3: Brand, 4: Nothing): ")

        match add_data:
            case '1':
                name = input("Rubber name: ")
                brand_name = input("Brand name (optional): ")

                hardness_input = input("Hardness (comma separated): ")
                hardness_list = [float(x.strip()) for x in hardness_input.split(",")] if hardness_input else []

                rubber_type = input("Rubber type (optional): ")

                thickness_input = input("Thickness (comma separated): ")
                thickness_list = [float(x.strip()) for x in thickness_input.split(",")] if thickness_input else []

                with Session(engine) as session:
                    rubber = crud.create_rubber(
                        session=session,
                        model_name=name,
                        brand_name=brand_name if brand_name else None,
                        hardness_list=hardness_list if hardness_list else None,
                        rubber_type=rubber_type if rubber_type else None,
                        thickness_list=thickness_list if thickness_list else None
                    )
                print("Inserted:", rubber.model_name)

            case '2':
                name = input("Blade name: ")
                brand_name = input("Brand name (optional): ")
                ply = int(input("Ply (optional): ") or 0)
                outer_veneer = input("Outer veneer (optional): ")
                first_inner_material = input("First inner material (optional): ")
                second_inner_material = input("Second inner material (optional): ")
                core_material = input("Core material (optional): ")
                weight = input("Weight (optional): ")
                thickness = input("Thickness (optional): ")
                handle_type = input("Handle type (optional): ")

                with Session(engine) as session:
                    blade = crud.create_blade(
                        session=session,
                        model_name=name,
                        brand_name=brand_name if brand_name else None,
                        ply=ply if ply else None,
                        outer_veneer=outer_veneer if outer_veneer else None,
                        first_material=first_inner_material if first_inner_material else None,
                        second_material=second_inner_material if second_inner_material else None,
                        core_material=core_material if core_material else None,
                        weight=weight if weight else None,
                        thickness=thickness if thickness else None,
                        handle_type=handle_type if handle_type else None
                    )
                print("Inserted:", blade.model_name)

            case '3':
                name = input("Brand name: ")

                with Session(engine) as session:
                    brand = crud.get_or_create_brand(session, name)
                print("Inserted or found:", brand.name)

            case '4':
                print("No data added.")

        loop_choice = input("Do you want to continue? (y/n): ")
        if loop_choice.lower() != 'y':
            continue_loop = False

    elif first_choice == '2':
        del_choice = input("What do you want to delete? (1: Rubber, 2: Blade, 3: Brand, 4: Nothing): ")
        match del_choice:
            case '1':
                rubber_id = int(input("Rubber ID to delete: "))
                deleted_record = crud.delete_record(rubber_id, table="rubber")
                if deleted_record:
                    print(f"Deleted rubber with ID {rubber_id}.")
                else:
                    print(f"No rubber found with ID {rubber_id}.")

            case '2':
                blade_id = int(input("Blade ID to delete: "))
                deleted_record = crud.delete_record(blade_id, table="blade")
                if deleted_record:
                    print(f"Deleted blade with ID {blade_id}.")
                else:
                    print(f"No blade found with ID {blade_id}.")

            case '3':
                brand_id = int(input("Brand ID to delete: "))
                deleted_record = crud.delete_record(brand_id, table="brand")
                if deleted_record:
                    print(f"Deleted brand with ID {brand_id}.")
                else:
                    print(f"No brand found with ID {brand_id}.")

            case '4':
                print("No data deleted.")

        loop_choice = input("Do you want to continue? (y/n): ")
        if loop_choice.lower() != 'y':
            continue_loop = False

    elif first_choice == '3':
        print("No changes made to the database.")
    else:
        print("Invalid choice. No changes made to the database.")


# READ example
all_rubbers = crud.get_all_rubbers()

print("\nAll rubbers:")
for r in all_rubbers:
    print(r.id, r.model_name, r.hardness)
    print(type(r.hardness))