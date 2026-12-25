import requests
params_data={
    "category":"electronics",
    "max_price":500,
    "in_stock":True
}
headers={"Accept":"application/json"}
         #"AUTHORIZATION":"Bearer my-demo-key-123"}

data={"name":"Ahmed"}

response=requests.get("https://httpbin.org/bearer",headers=headers)
print(response.status_code)
print(response.text)

#print(response.url)
#print(response.json()["args"])

#assert response.json()["args"]["category"]=="electronics"
#assert response.json()["args"]["max_price"]=="500"
#assert response.json()["args"]["in_stock"]=="True"

#print(response.request.headers)
#response=requests.post("https://httpbin.org/post",data=data,headers=headers)
#print(response.request.headers)

#print(response.request.headers)
#print(response.json()["form"])
#print(response.json()["headers"])




