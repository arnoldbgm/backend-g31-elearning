from flask_restful import Resource # Esto siempre se importa
from db import db # Esto siempre se importa
from flask import request # Esto siempre se importa
from schemas import CategorySchema
from pydantic import ValidationError
from models import CategoryModel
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