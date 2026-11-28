from flask_restful import Api
from resources import CategoryResource, RolResource

def register_routes(api: Api):
    api.add_resource(CategoryResource,"/api/v1/category")
    api.add_resource(RolResource,"/api/v1/roles")