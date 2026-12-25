import pytest
def test_product_search(api_url,api_session):
    data={"category":"books","limit":10,"available":True}
    response=api_session.get(f"{api_url}/get",params=data)
    assert response.status_code==200
    assert response.json()["args"]["category"]=="books"
    assert response.json()["args"]["limit"]=="10"
    assert response.json()["args"]["available"]=="True"

def test_get_request(api_url,api_session):
    response=api_session.get(f"{api_url}/get")
    assert response.status_code==200
    assert "httpbin.org" in response.json()["url"]

def test_post_request(api_url,api_session):
    data={"name":"Nabil","role":"QA Tester"}
    response=api_session.post(f"{api_url}/post",json=data)
    assert response.status_code==200
    assert response.json()["method"]=="POST"
    assert response.json()["json"]["name"]=="Nabil"
    assert response.json()["json"]["role"]=="QA Tester"

@pytest.mark.parametrize("endpoint,expected_status",
        [("/status/201",201),
        ("/status/400",400),
        ("/status/403",403)],
        ids=["created","bad_request","forbidden"])

def test_api_status_validation(api_url,api_session,endpoint,expected_status):
    response=api_session.get(f"{api_url}{endpoint}")
    assert response.status_code==expected_status
