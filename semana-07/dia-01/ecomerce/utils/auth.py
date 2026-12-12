# Vamos a crear un decorador de roles
from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt

# Aqui debes de colocar los IDs de tus roles
ADMINISTRADOR = 1
USUARIO = 2

# Nuestro decorador se llamara role_required
# @role_required("ADMINISTRADOR")
def role_required(*allowed_roles):
   def decorator(fn):
      @wraps(fn)
      def wrapper(*args, **kwargs):
         verify_jwt_in_request() # Validar que se envie la JWT

         jwt = get_jwt()

         if jwt.get("role") not in allowed_roles:
            return {
               "msg": "No tienes permisos para realizar esta accion"
            }, 403

         return fn(*args, **kwargs)
      return wrapper
   return decorator