import requests
data={
    "name":"Ahmed",
    "email":"ahmed@example.com"
}

response=requests.post("https://httpbin.org/post",json=data)

print(response.status_code)

assert response.status_code==200
assert response.json()["method"]=="POST"
assert response.json()["json"]["name"]=="Ahmed"
assert response.json()["json"]["email"]=="ahmed@example.com"

put_data={
    "name":"Ahmed",
    "email":"updated@example.com"
}

responseput=requests.put("https://httpbin.org/put",json=put_data)
assert responseput.status_code==200
assert responseput.json()["method"]=="PUT"
assert responseput.json()["json"]["name"]=="Ahmed"
assert responseput.json()["json"]["email"]=="updated@example.com"

patch_data={
   "name":"Ahmed",
    "email":"final@example.com"
    }

responsepatch=requests.patch("https://httpbin.org/patch",json=patch_data)
assert responsepatch.status_code==200
assert responsepatch.json()["method"]=="PATCH"
assert responsepatch.json()["json"]["email"]=="final@example.com"

responsedelete=requests.delete("https://httpbin.org/delete",json=patch_data)

assert responsedelete.status_code==200
assert responsedelete.json()["method"]=="DELETE"
assert responsedelete.json()["json"]["email"]=="final@example.com"
