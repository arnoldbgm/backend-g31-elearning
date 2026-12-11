from flask import request
from flask_restful import Resource
from db import db
from pydantic import ValidationError
from schemas import SaleSchema
from models import CustomerModel, ProductModel, SaleDetailModel, SaleModel
from datetime import datetime
import requests
import os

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
      #     { "product_id": 3, "quantity": 2, "price": 590.00, "subtotal": 1180.00 },
      #     { "product_id": 4, "quantity": 1, "price": 1180.00, "subtotal": 1180.00 }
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
            total=sale_detail.subtotal,
            product_id=sale_detail.product_id
         ))

      # 03-Fase de Venta (Boletas)
      ULTIMO_CORREALTIVO_NUBEFACT = 8 #Aqui viene tu ultimo coorelativo

      last_number = 0
      last_sale = SaleModel.query.order_by(SaleModel.id.desc()).first()

      if last_sale:
         last_number = int(last_sale.code.split("-")[1]) + 1
      else:
         last_number = ULTIMO_CORREALTIVO_NUBEFACT

      new_sale = SaleModel(
         code=f"B-{last_number}",
         total=validated_data.total,
         customer_id=customer.id
      )

      db.session.add(new_sale)
      db.session.flush()

      for detail in new_sale_details:
         detail.sale_id = new_sale.id
         db.session.add(detail)

      # 05-Fase de conversion a NubeFact
      items = []
      total_gravada = 0 # Total sin IGV
      total_igv = 0 # Total del IGV
      total_general = total_gravada + total_igv

      for sale_detail in validated_data.sale_details:
         product = ProductModel.query.get(sale_detail.product_id)

         precio_unitario = sale_detail.price     # 590
         valor_unitario = precio_unitario / 1.18 # 500
         cantidad = sale_detail.quantity         #   3
         total = precio_unitario * cantidad      # 1770
         subtotal = valor_unitario * cantidad    # 1500
         IGV = total - subtotal

         items.append({
            "unidad_de_medida": "NIU",
            "descripcion": product.name,
            "cantidad": cantidad,
            "valor_unitario": valor_unitario,
            "precio_unitario": precio_unitario,
            "subtotal": subtotal,
            "tipo_de_igv": 1,
            "igv": round(IGV,2),
            "total": total
         })

         total_gravada = total_gravada + subtotal
         total_igv = total_igv + IGV
         total_general = total_general + total

      # Vamos a armar el payload que se enviara Nubefact
      payload = {
         "operacion": "generar_comprobante",
         "tipo_de_comprobante": 2, # 2 Boletas - 1 Facturas
         "serie": "BBB1", # Serie Boletas BBB1 - Facturas FFF1
         "numero": last_number,  #Coorelativo
         "sunat_transaction": 1,
         "cliente_tipo_de_documento": "1", # 6 RUC - 1 DNI
         "cliente_numero_de_documento": customer.document_number,
         "cliente_denominacion": f"{customer.last_name} {customer.name}",
         "cliente_direccion": customer.address,
         "fecha_de_emision": datetime.now().strftime("%d-%m-%Y"),
         "moneda": 1, # 1   PEN , 2 USD
         "porcentaje_de_igv": 18,
         "total_gravada": total_gravada,
         "total_igv": total_igv,
         "total": total_general,
         "items": items
       }

      # Vamos a comunicarnos con NUBEFACT
      response = requests.post(
         url=os.getenv("NUBEFACT_URL"),
         headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + os.getenv("NUBEFACT_TOKEN")
         },
         json=payload
      )

      if response.status_code != 200:
         return {
            "msg": "No se pudo enviar la factura a NubeFact"
         }

      # Si todo sale OK
      new_sale.status = "CONFIRMED"
      db.session.commit()

      return{
         "msg": "Producto vendido exitosamente",
         "nubefact": response.json()
      }