from flask import Blueprint
from app.controllers.cart_controller import get_cart_items,get_single_cart_item,add_to_cart,update_cart_item,delete_cart_item
cart_bp = Blueprint("cart", __name__)
cart_bp.route("/", methods=["GET"])(get_cart_items)
cart_bp.route("/<id>", methods=["GET"])(get_single_cart_item)
cart_bp.route("/", methods=["POST"])(add_to_cart)
cart_bp.route("/<id>", methods=["PUT"])(update_cart_item)
cart_bp.route("/<id>", methods=["DELETE"])(delete_cart_item)