from flask_restful import Api
from resources import (CategoryResource, 
                       RolResource, 
                       OneCategoryResource,
                       CustomerResource, 
                       ProductResource, 
                       SaleResource, 
                       RegisterResource,
                       LoginResource)


def register_routes(api: Api):
    api.add_resource(CategoryResource, "/api/v1/category")
    api.add_resource(RolResource, "/api/v1/roles")
    api.add_resource(OneCategoryResource, "/api/v1/category/<int:id>")
    api.add_resource(CustomerResource, "/api/v1/customers")
    api.add_resource(ProductResource, "/api/v1/products")
    api.add_resource(SaleResource, "/api/v1/sales")
    api.add_resource(RegisterResource, "/api/v1/register")
    api.add_resource(LoginResource,"/api/v1/login")