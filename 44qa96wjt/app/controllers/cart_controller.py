from flask import jsonify, request
from bson.objectid import ObjectId
from db import db
cart_collection = db["cart"]
def get_cart_items():
    cart_items = []
    # Optionally, you could filter by a user_id if you pass it via query parameters
    for item in cart_collection.find():
        cart_items.append({
            "id": str(item["_id"]),
            "product_id": item["product_id"],
            "product_name": item["product_name"],
            "quantity": item["quantity"],
            "price": item["price"]
        })
    return jsonify(cart_items)
def get_single_cart_item(id):
    item = cart_collection.find_one({
        "_id": ObjectId(id)
    })
    if item:
        return jsonify({
            "id": str(item["_id"]),
            "product_id": item["product_id"],
            "product_name": item["product_name"],
            "quantity": item["quantity"],
            "price": item["price"]
        })
    return jsonify({
        "message": "Cart Item Not Found"
    }), 404
def add_to_cart():
    data = request.get_json()
    cart_item = {
        "product_id": data.get("product_id"), # Stored as a string or ObjectId depending on your frontend
        "product_name": data.get("product_name"),
        "quantity": data.get("quantity", 1),
        "price": data.get("price")
    }
    result = cart_collection.insert_one(cart_item)
    return jsonify({
        "message": "Item Added to Cart Successfully",
        "id": str(result.inserted_id)
    }), 201
def update_cart_item(id):
    data = request.get_json()
    updated_item = {
        "quantity": data.get("quantity")
    }
    result = cart_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": updated_item}
    )
    if result.modified_count > 0:
        return jsonify({"message": "Cart Item Updated Successfully"})
    return jsonify({"message": "Cart Item Not Found or No Changes Made"})
def delete_cart_item(id):
    result = cart_collection.delete_one({
        "_id": ObjectId(id)
    })
    if result.deleted_count > 0:
        return jsonify({"message": "Item Removed from Cart Successfully"})
    return jsonify({"message": "Cart Item Not Found"}), 404