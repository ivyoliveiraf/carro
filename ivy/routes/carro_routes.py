from flask import Blueprint, request

from controllers.carros_controllers import create_carro

create_carro = Blueprint('carro_routes', __name__)

@carro_routes.route('/Carro', methods=['POST'])
def carros_post():
    carro_data = request.json
    return create_carro(request.json)