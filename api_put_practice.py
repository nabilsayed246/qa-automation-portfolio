import requests

data={
    "name":"Nabil",
    "email":"new@example.com"
}

response=requests.put("https://httpbin.org/put",json=data)
print(response.status_code)
print(response.json())

assert response.status_code==200
assert response.json()["method"]=="PUT"
assert response.json()["json"]["name"]=="Nabil"
assert response.json()["json"]["email"]=="new@example.com"
