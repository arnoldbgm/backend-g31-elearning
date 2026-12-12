from flask_restful import Resource # Esto siempre se importa
from db import db # Esto siempre se importa
from flask import request # Esto siempre se importa
from schemas import CategorySchema
from pydantic import ValidationError
from models import CategoryModel
# from flask_jwt_extended import jwt_required
from utils import role_required, ADMINISTRADOR, USUARIO
# Se requiere un Resource del tipo POST, para insertar informacion en la BD
# Para crear tu resource(controlador) 🧠
class CategoryResource(Resource):
   def post(self):
      try:
         # { name: "AS"}
         data = request.get_json()
         validated_data = CategorySchema(name=data["name"])
         new_category = CategoryModel(name=validated_data.name)
         db.session.add(new_category)
         db.session.commit()
         return {
            "msg": "Categoria creada exitosamente"
         }, 201
      except ValidationError as e:
         return {
            "error": e.errors()
         }, 400
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500

   @role_required(ADMINISTRADOR)# La token es obligatoria para ejecutar este endpoint
   def get(self):
      try:
         categories = CategoryModel.query.filter_by(is_active=True)
         result = []
         for category in categories:
            result.append(category.to_json())
         return {
            "msg": "Respuesta exitosa",
            "data": result
         }
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500


class OneCategoryResource(Resource):
   def get(self, id):
      try:
         one_category = CategoryModel.query.filter_by(id=id, is_active=True).first()

         if not one_category:
            return {
               "msg":" Categoria no encontrada"
            }

         return one_category.to_json()
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500

   def delete(self, id):
      try:
         one_category = CategoryModel.query.get(id)

         if not one_category:
            return {
               "msg": "Categoria no encontrada"
            }

         one_category.is_active = False
         db.session.commit()

         return {
            "msg": "Categoria eliminada exitosamente"
         },200
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500

   def put(self, id):
      try:
         one_category = CategoryModel.query.get(id)

         if not one_category:
            return {
               "msg": "Categoria no encontrada"
            }

         data = request.get_json() #Capturamos el JSON que nos envian
         validated_data = CategorySchema(name=data["name"]) # Validada
         one_category.name = validated_data.name #Actualizacion
         db.session.commit() 

         return {
            "msg": "Actualizacion exitosa",
            "data": one_category.to_json()
         }
      except ValidationError as e:
         return {
            "msg": e.errors()
         }, 400
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500