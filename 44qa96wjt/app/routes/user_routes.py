from flask import Blueprint
from app.controllers.user_controller import get_user_byid,get_users,update_user,add_users,delete_user,unavaliable_page
user_bp=Blueprint('users',__name__)
user_bp.route('/',methods=['GET'])(get_users)
user_bp.route('/<id>',methods=['GET'])(get_user_byid)
user_bp.route('/',methods=['POST'])(add_users)
user_bp.route('/<id>',methods=['PUT'])(update_user)
user_bp.route('/<id>',methods=['DELETE'])(delete_user)
