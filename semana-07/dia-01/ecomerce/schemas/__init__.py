# Acá se importan todos los schemas de Pydantic.
# Cada vez que crees un schema nuevo, importalo acá.
from .user import UserCreate, UserResponse
from .categories_schemas import CategorySchema
from .roles_schemas import RolesSchemas
from .customers_schemas import CustomerSchema
from .products_schemas import ProductSchema
from .sales_schemas import SaleSchema
from .users_schemas import UserRegisterSchema, UserLoginSchema