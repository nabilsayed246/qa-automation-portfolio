import requests

data={
    "category":"books",
    "limit":10,
    "avaliable":True
}
headers={
        "Accept":"application/json"
}

response=requests.get("https://httpbin.org/get",params=data,headers=headers)

assert response.status_code==200
assert response.json()["args"]["category"]=="books"
assert response.json()["args"]["limit"]=="10"
assert response.json()["args"]["avaliable"]=="True"
assert response.request.headers["Accept"]=="application/json"

b_headers={"AUTHORIZATION": "Bearer qa-practice-123"}
response2=requests.get("https://httpbin.org/bearer",headers=b_headers)

assert response2.status_code==200

assert response2.json()["authenticated"]==True
assert response2.json()["token"]=="qa-practice-123"