from flask import Blueprint
from app.controllers.product_controller import get_products,get_single_product,add_product,update_product,delete_product
product_bp = Blueprint("products", __name__)
product_bp.route("/", methods=["GET"])(get_products)
product_bp.route("/<id>", methods=["GET"])(get_single_product)
product_bp.route("/", methods=["POST"])(add_product)
product_bp.route("/<id>", methods=["PUT"])(update_product)
product_bp.route("/<id>", methods=["DELETE"])(delete_product)
