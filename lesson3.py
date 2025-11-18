import requests

url = "https://coffee-shop.uz/api/products"

response = requests.post(url,{"text":"hello"})
print(response)