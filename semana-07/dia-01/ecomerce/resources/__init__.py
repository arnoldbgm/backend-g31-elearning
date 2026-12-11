# Acá se importan todos los resources para que el router los use.
# Cada vez que crees un resource nuevo, importalo acá.
from .userResource import UserResource
from .categories_resources import CategoryResource, OneCategoryResource
from .roles_resources import RolResource
from .customers_resources import CustomerResource
from .products_resources import ProductResource
from .sales_resources import SaleResource
from .users_resources import RegisterResource, LoginResource