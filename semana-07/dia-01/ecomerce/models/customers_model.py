from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import db

class CustomerModel(db.Model):
   __tablename__ = 'customers'

   id: Mapped[int] = mapped_column(Integer, primary_key=True)
   name: Mapped[str] = mapped_column(String, nullable=False)
   last_name: Mapped[str] = mapped_column(String, nullable=False)
   email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
   document_number: Mapped[str] = mapped_column(String(8), nullable=False, unique=True)
   address: Mapped[str] = mapped_column(String, nullable=False)

   # Relacion
   sales = relationship("SaleModel", back_populates="customers")

   def to_json(self):
      return {
         "id": self.id,
         "name": self.name,
         "last_name": self.last_name,
         "email": self.email,
         "document_number": self.document_number,
         "address": self.address
      }