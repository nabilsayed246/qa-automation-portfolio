import requests

params={"category":"electronics",
              "limit":"5"}

response=requests.get("https://httpbin.org/get",params=params)

print(response.status_code)

assert response.status_code==200

assert response.json()["args"]["category"]=="electronics"
assert response.json()["args"]["limit"]=="5"

assert response.json()["method"]=="GET"
