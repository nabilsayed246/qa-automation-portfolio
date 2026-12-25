import requests

data={
    "name":"Nabil",
    "email":"new@example.com"
}

response=requests.delete("https://httpbin.org/delete",json=data)

print(response.status_code)
print(response.json())

assert response.status_code==200
assert response.json()["method"]=="DELETE"
assert response.json()["json"]["email"]=="new@example.com"
