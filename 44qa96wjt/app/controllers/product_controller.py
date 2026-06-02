from flask import jsonify, request
from bson.objectid import ObjectId
from db import db
product_collection = db["products"]
def get_products():
    products = []
    for product in product_collection.find():
        products.append({
            "id": str(product["_id"]),
            "name": product["name"],
            "description": product["description"],
            "cost": product["cost"]
        })
    return jsonify(products)
def get_single_product(id):
    product = product_collection.find_one({
        "_id": ObjectId(id)
    })
    if product:
        return jsonify({
            "id": str(product["_id"]),
            "name": product["name"],
            "description": product["description"],
            "cost": product["cost"]
        })
    return jsonify({
        "message": "Product Not Found"
    })
def add_product():
    data = request.get_json()
    product = {
        "name": data.get("name"),
        "description": data.get("description"),
        "cost": data.get("cost")
    }
    result = product_collection.insert_one(product)
    return jsonify({
        "message": "Product Added Successfully",
        "id": str(result.inserted_id)
    })
def update_product(id):
    data = request.get_json()
    updated_product = {
        "name": data.get("name"),
        "description": data.get("description"),
        "cost": data.get("cost")
    }
    result = product_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": updated_product}
    )
    if result.modified_count > 0:
        return jsonify({
            "message": "Product Updated Successfully"
        })
    return jsonify({
        "message": "Product Not Found or No Changes Made"
    })
def delete_product(id):
    result = product_collection.delete_one({
        "_id": ObjectId(id)
    })
    if result.deleted_count > 0:
        return jsonify({
            "message": "Product Deleted Successfully"
        })
    return jsonify({
        "message": "Product Not Found"
    })