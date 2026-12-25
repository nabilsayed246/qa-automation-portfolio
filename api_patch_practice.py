import requests
data={
    "email":"update@example.com"
}

response=requests.patch("https://httpbin.org/patch",json=data)

print(response.status_code)
print(response.json())

assert response.status_code==200
assert response.json()["method"]=="PATCH"
assert response.json()["json"]["email"]=="update@example.com"