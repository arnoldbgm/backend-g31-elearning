from flask_restful import Api
from resources import CategoryResource

def register_routes(api: Api):
    api.add_resource(CategoryResource,"/api/v1/category")