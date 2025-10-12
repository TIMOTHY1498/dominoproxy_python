from flask import Flask, jsonify, request
import countryINDONESIA, json

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello():
    return jsonify({"message": "Hello, World!"})

@app.route('/domino-proxy/ID/getStoreByID/<store_id>', methods=['GET'])
def get_store_by_id(store_id):
    m = countryINDONESIA.get_store_from_area_id(store_id)
    a = json.loads(m.text)
    return jsonify(a)

@app.route('/domino-proxy/ID/getStoreByCoordinates/<lat>/<long>', methods=['GET'])
def get_store_by_coordinates(lat, long):
    m = countryINDONESIA.get_store_from_coordinates(lat, long)
    a = json.loads(m.text)
    return jsonify(a)

@app.route('/domino-proxy/ID/getAreaIDs', methods=['GET'])
def get_area_ids():
    m = countryINDONESIA.get_area_ids()
    a = json.loads(m.text)
    return jsonify(a)

@app.route('/domino-proxy/ID/orderPizza', methods=['POST'])
def order_pizza():
    order_data =  request.get_json()
    # a = json.loads(countryINDONESIA.order_pizza(order_data))
    return jsonify(countryINDONESIA.order_pizza(order_data))

@app.route('/domino-proxy/ID/getHomeAPIData/<store_code>', methods=['GET'])
def get_home_api_data(store_code):
    m = countryINDONESIA.get_home_api_data(store_code)
    a = json.loads(m.text)
    return jsonify(a), m.status_code

@app.route('/domino-proxy/ID/getMenuDetails/<menu_id>', methods=['GET'])
def get_menu2(menu_id):
    m = countryINDONESIA.get_menu2(menu_id)
    a = json.loads(m.text)
    return jsonify(a), m.status_code

@app.route('/domino-proxy/ID/getListDessert/<store_code>', methods=['GET'])
def get_list_dessert(store_code):
    m = countryINDONESIA.getListDessert(store_code)
    a = json.loads(m.text)
    return jsonify(a), m.status_code

if __name__ == '__main__':
    app.run(debug=True)
