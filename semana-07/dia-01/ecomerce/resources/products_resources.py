from flask import request
from flask_restful import Resource
from db import db
from schemas import ProductSchema
from utils import CloudinaryHelper

cloudinary_helper = CloudinaryHelper()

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

         cloudinary_helper.upload_images(image)

         return {
            "msg": "Imagen subida exitosamente"
         }
         
      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500