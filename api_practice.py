import requests
params={"category":"electronics",
        "limit":5}

response=requests.get("https://httpbin.org/status/404")
try:
    response.raise_for_status()
except requests.exceptions.HTTPError:
    print("The API returned an HTTP error")
print(response.status_code)
#print(response.json())

#print(response.json()["method"])
#print(response.json()["url"])
#print(response.url)
#print(response.headers)

#assert response.status_code==404
#assert "httpbin.org" in response.json()["url"]
#assert response.json()["method"]=="GET"
#print(response.url)
#print(response.json()["args"])
#assert response.json()["args"]["category"]=="electronics"
#assert response.json()["args"]["limit"]=="5"



