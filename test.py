from urllib import response
import requests

def request_info():
    url = 'http://127.0.0.1:8080/api/info'
    response = requests.get(url)
    print(response.json())

def request_restar(a,b):
    url='http://localhost:8080/api/restar'
    data={
        'a':a,
        'b':b
        }
    response=requests.post(url,json=data)
    return response.json()

respuesta=request_restar(5,10)
print(f"rsultado es:{respuesta}")