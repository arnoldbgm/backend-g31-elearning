from flask import request
from flask_restful import Resource
from db import db
from pydantic import ValidationError
from schemas import SaleSchema
from models import CustomerModel, ProductModel, SaleDetailModel

class SaleResource(Resource):
   def post(self):
      # {
      #   "total": 2360.00,
      #   "customer": {
      #     "name": "Juan",
      #     "last_name": "Perez",
      #     "email": "juan.perez@example.com",
      #     "document_number": "45678912",
      #     "address": "Av. Los Alamos 123, Lima"
      #   },
      #   "sale_details": [
      #     { "product_id": 1, "quantity": 2, "price": 590.00, "subtotal": 1180.00 },
      #     { "product_id": 2, "quantity": 1, "price": 1180.00, "subtotal": 1180.00 }
      #   ]
      # }
      data = request.get_json()
      validated_data = SaleSchema(**data)

      # 01 - Busqueda del cliente
      customer = CustomerModel.query.filter_by(document_number=validated_data.customer.document_number).first()

      if not customer:
         return {
            "msg": "El cliente no existe, debes de crearlo"
         }, 404

      # 02 - Obtener los datos de los productos
      new_sale_details = []

      for sale_detail in validated_data.sale_details:
         product = ProductModel.query.get(sale_detail.product_id)

         if not product:
            return {
               "msg": "El producto no existe"
            }, 404

         if not product.is_active:
            return {
               "msg": "El producto no existe"
            }, 404

         if sale_detail.quantity > product.stock:
            return {
               "msg": "Stock insuficiente"
            }, 400

         product.stock = product.stock - sale_detail.quantity

         new_sale_details.append(SaleDetailModel(
            quantity=sale_detail.quantity,
            price=sale_detail.price,
            total=sale_detail.total,
            product_id=sale_detail.product_id
         ))

      