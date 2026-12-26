from flask import Flask, render_template, request, redirect, url_for

from crud import (
    get_all_brands,
    get_rubbers_by_brand,
    get_blades_by_brand,
    get_or_create_brand,
    create_rubber,
    create_blade,
    get_rubber,
    get_blade
)

from database import SessionLocal
import json
import models
app = Flask(__name__)


# =========================
# HOME PAGE
# =========================

@app.route("/")
@app.route("/home_page")
def home():
    return render_template("home_page.html")


# =========================
# BRAND LIST PAGE
# =========================

@app.route("/home_page/brands")
def brand_homepage():

    brands = get_all_brands()

    brand_names = [b.name for b in brands]

    return render_template(
        "brand_homepage.html",
        brands=brand_names
    )


# =========================
# INDIVIDUAL BRAND PAGE
# =========================

@app.route("/home_page/brands/<string:brand_name>")
def brand_page(brand_name):

    rubbers = get_rubbers_by_brand(brand_name)
    rubber_names = [r.model_name for r in rubbers]

    blades = get_blades_by_brand(brand_name)
    blade_names = [b.model_name for b in blades]

    return render_template(
        "brand_page.html",
        brand_name=brand_name,
        rubbers=rubber_names,
        blades=blade_names
    )


# =========================
# RUBBER PAGE
# =========================

import json

@app.route("/home_page/brands/<string:brand_name>/rubbers/<string:rubber_name>")
def rubber_page(brand_name, rubber_name):

    rubber = get_rubber(brand_name, rubber_name)

    if rubber is None:
        return "Rubber not found", 404

    return render_template(
        "rubber_page.html",
        brand_name=brand_name,
        rubber=rubber
    )


# =========================
# BLADE PAGE
# =========================

@app.route("/home_page/brands/<string:brand_name>/blades/<string:blade_name>")
def blade_page(brand_name, blade_name):

    blade = get_blade(brand_name, blade_name)

    if blade is None:
        return "Blade not found", 404

    return render_template(
        "blade_page.html",
        brand_name=brand_name,
        blade=blade
    )


# =========================
# CREATION PAGE
# =========================

@app.route("/home_page/creation_page", methods=["GET", "POST"])
def add_data():

    if request.method == "POST":

        if not request.form:
            return "No form data provided", 400


        # -------------------------
        # BRAND
        # -------------------------
        brand_name = request.form.get("brand_name")
        rubber_name = request.form.get("rubber_name")
        blade_name = request.form.get("blade_name")

        with SessionLocal() as db:
            if db.query(models.Rubber).filter(models.Rubber.model_name == rubber_name).first() or db.query(models.Blade).filter(models.Blade.model_name == blade_name).first():
                return "Model name already exists. Please choose a different name.", 400

        # -------------------------
        # RUBBER DATA
        # -------------------------

        rubber_type = request.form.get("rubber_type")

        hardness_string = request.form.get("hardness")
        rubber_thickness_string = request.form.get("rubber_thickness")

        # Convert to LISTS (because DB is now JSON)
        hardness_list = []
        if hardness_string:
            hardness_list = [
                h.strip()
                for h in hardness_string.split(",")
                if h.strip()
            ]

        thickness_list = []
        if rubber_thickness_string:
            thickness_list = [
                t.strip()
                for t in rubber_thickness_string.split(",")
                if t.strip()
            ]

        # -------------------------
        # BLADE DATA
        # -------------------------


        ply = request.form.get("ply")
        outer_veneer = request.form.get("outer_veneer")
        first_material = request.form.get("first_material")
        second_material = request.form.get("second_material")
        core_material = request.form.get("core_material")
        weight = request.form.get("weight")
        blade_thickness = request.form.get("blade_thickness")

        handle_type_string = request.form.get("handle_type")

        handle_type_list = []
        if handle_type_string:
            handle_type_list = [
                h.strip()
                for h in handle_type_string.split(",")
                if h.strip()
            ]

        # -------------------------
        # DATABASE OPERATIONS
        # -------------------------

        if brand_name:
            db = SessionLocal()
            get_or_create_brand(db, brand_name)
            db.close()

        if rubber_name :
            create_rubber(
                model_name=rubber_name,
                brand_name=brand_name,
                hardness_list=hardness_list,
                thickness_list=thickness_list,
                rubber_type=rubber_type
            )

        if blade_name:
            create_blade(
                model_name=blade_name,
                brand_name=brand_name,
                ply=ply,
                outer_veneer=outer_veneer,
                first_material=first_material,
                second_material=second_material,
                core_material=core_material,
                weight=weight,
                thickness=blade_thickness,
                handle_type=handle_type_list
            )

        return redirect(url_for("brand_homepage"))

    return render_template("creation_page.html")

# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)
