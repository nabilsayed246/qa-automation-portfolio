import pytest

def test_get_user_data(api_url,api_session):
    response=api_session.get(f"{api_url}/get")
    assert response.status_code==200
    assert response.json()["method"]=="GET"
    assert "application/json" in response.headers["content-type"]
    #print (response.headers)

def test_create_user(api_url,api_session):
    data={"name":"Ahmed","email":"ahmed@example.com"} 
    response=api_session.post(f"{api_url}/post",json=data)
    assert response.status_code==200
    assert response.json()["method"]=="POST"
    assert response.json()["json"]["name"]=="Ahmed"
    assert response.json()["json"]["email"]=="ahmed@example.com"

def test_query_parameters(api_url,api_session):
    data={"category":"electronics","limit":5}
    response=api_session.get(f"{api_url}/get",params=data)
    assert response.status_code==200
    assert response.json()["args"]["category"]=="electronics"
    assert response.json()["args"]["limit"]=="5"

def test_missing_endpoint(api_url,api_session):
    response=api_session.get(f"{api_url}/status/404")
    assert response.status_code==404
    assert response.status_code!=200

@pytest.mark.parametrize("endpoint,expected_status",
            [("/status/200",200),
            ("/status/400",400),
            ("/status/500",500)],
            ids=["success","bad_request","server_error"])

def test_status_codes(api_url,api_session,endpoint,expected_status):
    response=api_session.get(f"{api_url}{endpoint}")
    assert response.status_code==expected_status
