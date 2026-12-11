from flask_restful import Resource
from flask import request
from db import db
from schemas import UserRegisterSchema
from models import UserModel
import bcrypt

class RegisterResource(Resource):
   def post(self):
      try:
         data = request.get_json()
         validated_data = UserRegisterSchema(**data)

         existing_user = UserModel.query.filter_by(email=validated_data.email).first()

         if existing_user:
            return {
               "msg": "Email ya registrado"
            }, 400

         # Encriptacion de contraseñas bcrypt
         # 01. Vamos a convertir la contraseña a bytes
         bytes_password = validated_data.password.encode('utf-8')
         # 02. Hash de la contraseña 
         # Lograr un resultado asi => $123@789*/...
         # ¿Que es el salt? => Generacion de valores aleatorios
         hashed_password = bcrypt.hashpw(bytes_password, bcrypt.gensalt())
         # 03. Convertir nuestro hash a string
         final_password = hashed_password.decode("utf-8")
         # ¿De que tamaño es el hash? => 60 caracteres

         new_user = UserModel(
            name=validated_data.name,
            last_name=validated_data.last_name,
            email=validated_data.email,
            password=final_password
         )

         db.session.add(new_user)
         db.session.commit()

         return {
            "msg": "Usuario creado exitosamente"
         }, 200

      except Exception:
         return {
            "msg": "Hubo un error en el servidor"
         }, 500