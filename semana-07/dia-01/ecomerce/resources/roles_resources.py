from db import db
from flask_restful import Resource
from flask import request
from schemas import RolesSchemas
from models import RoleModel
from pydantic import ValidationError

class RolResource(Resource):
   def post(self):
      try:
         data = request.get_json()
         validated_data = RolesSchemas(name=data["name"])
         new_rol = RoleModel(name=validated_data.name)
         db.session.add(new_rol)
         db.session.commit()
         return{
            "msg": "Rol creado exitosamente"
         }, 201
      except ValidationError as e:
         return {
            "error": e.errors()
         }, 400
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500