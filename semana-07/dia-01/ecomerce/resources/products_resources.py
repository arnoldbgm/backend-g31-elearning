from flask import request
from flask_restful import Resource
from db import db
from schemas import ProductSchema

class ProductResource(Resource):
   def post(self):
      try:
         data = request.form
         # name=data["name"], description=data["description"]
         validated_data = ProductSchema(**data)
         image = request.files.get("image")

         if not image:
            return {
               "msg": "La imagen es obligatoria"
            },400

         
         
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500