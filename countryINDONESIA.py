import requests

headers = {
    'accept': 'application/json',
    'accept-language': 'en-US,en;q=0.9,id;q=0.8',
    'access-control-allow-origin': '*',
    'device-type': 'pwa',
    'origin': 'https://m.dominos.co.id',
    'priority': 'u=1, i',
    'referer': 'https://m.dominos.co.id/',
    'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'token': 'lER2MLyGC6Go3rNdE7diPVf0umanUuTf8KhVwPB9ViyZJldnsqFhmViQisdcW6s4',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
}

def get_store_from_area_id(area_id):
    params = {
        'area_id': str(area_id)
    }

    response = requests.get('https://api.dominos.co.id/infdominos/api/getStore', params=params, headers=headers)
    return response

def get_store_from_coordinates(lat, long):
    params = {
        'lat': lat,
        'long': long
    }

    response = requests.get('https://api.dominos.co.id/infdominos/api/getNearestStore', params=params, headers=headers)
    return response

def get_area_ids():
    response = requests.get('https://api.dominos.co.id/infdominos/api/getArea', headers=headers)
    return response

def order_pizza(order_data):
    response = {"text": "Not Implemented Yet"}
    return response

def get_home_api_data(store_code):
    params = {
        'grouping': 'true',
        'storecode': store_code
    }

    response = requests.get('https://api.dominos.co.id/infdominos/api/getHomeApisData', params=params, headers=headers)
    return response

def get_menu2(menu_id):
    pass

def getListDessert(store_code):
    params = {
        'storecode': store_code
    }

    response = requests.get('https://api.dominos.co.id/infdominos/api/getlistsideanddesserts', params=params, headers=headers)
    return response
