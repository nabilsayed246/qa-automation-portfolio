import requests
data={
    "name":"Nabil",
    "email":"nabil@example.com"
}

response=requests.post("https://httpbin.org/post",json=data)
print(response.status_code)
print(response.json())
print(response.json()["json"]["name"])

assert response.json()["json"]["name"]=="Nabil"
assert response.json()["json"]["email"]=="nabil@example.com"
assert response.status_code==200
assert response.json()["method"]=="POST"