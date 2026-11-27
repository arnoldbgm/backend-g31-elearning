# Acá se importan todos los modelos para que SQLAlchemy los descubra.
# Cada vez que crees un modelo nuevo, importalo acá.
from .roles_model import RoleModel
from .users_model import UserModel
from .customers_model import CustomerModel
from .sales_model import SaleModel
from .sale_details_model import SaleDetailModel
from .products_model import ProductModel
from .categories_model import CategoryModel