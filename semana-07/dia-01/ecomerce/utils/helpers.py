import cloudinary
import cloudinary.uploader
import cloudinary.utils
import os

class CloudinaryHelper:
   # Configurar la conexion
    def __init__(self):
        cloudinary.config(
            cloud_name=os.getenv("CLOUDINARY_CLOUD"),
            api_key=os.getenv("CLOUDINARY_API_KEY"),
            api_secret=os.getenv("CLOUDINARY_API_SECRET"),
            secure=True
        )

    def upload_images(self, file, folder="products"):
        try:
           # Subida de la imagen
           response = cloudinary.uploader.upload(file, folder=folder)
           secure_url = response.get("secure_url")
           public_id = response.get("public_id")
           return secure_url, public_id
        except Exception:
            print("ERROR DE CLOUDINARY - No se pudo subir el archivo")
            return None

    def delete_image(self, public_id):
        try:
            cloudinary.uploader.destroy(public_id)
            return True
        except Exception:
            return False

    # products/ronaldo.jpg
    # https://res.cloudinary.com/db16m1hsce/imag/upload/v1/products/ronaldo.jpg
    def get_full_url(self, public_id):
        try:
            secure_url = cloudinary.utils.cloudinary_url(public_id, secure=True)
            return secure_url[0]
        except Exception:
            return None
