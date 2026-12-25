import requests 
import pytest


def test_get_request_status(api_url,api_session):
    response=api_session.get(f"{api_url}/get")

    assert response.status_code==200
    assert response.json()["method"]=="GET"
    assert "httpbin.org" in response.json()["url"]

def test_missing_resource(api_url,api_session):
    response=api_session.get(f"{api_url}/status/404")
    assert response.status_code==404

def test_create_user(api_url,api_session):
    data={"name":"Ahmed","email":"ahmed@example.com"}
    response=api_session.post(f"{api_url}/post",json=data)

    assert response.status_code==200
    assert response.json()["method"]=="POST"
    assert response.json()["json"]["name"]=="Ahmed"
    assert response.json()["json"]["email"]=="ahmed@example.com"

@pytest.mark.parametrize("name",["Ahmed","Sara","Omar"],
          ids=["valid_1","valid_2","valid_3"])

def test_user_name(name):
    assert len(name)>=3

@pytest.mark.parametrize("endpoint,expected_status",
        [("/status/200",200),
        ("/status/404",404),
        ("/status/500",500)])

def test_status_codes(api_url,endpoint,expected_status):
    response=requests.get(f"{api_url}{endpoint}")
    assert response.status_code==expected_status


@pytest.mark.parametrize("end_point,expected_stat",
                [("/status/200",200),
                ("/status/404",404)])


def test_status_codes2(api_url,end_point,expected_stat):
        response=requests.get(f"{api_url}{end_point}")
        assert response.status_code==expected_stat

@pytest.mark.parametrize("endpoint,expected_status",
            [("/status/201",201),
            ("/status/400",400),
            ("/status/403",403)])
def test_status_codes3(api_url,endpoint,expected_status):
     respose=requests.get(f"{api_url}{endpoint}")
     assert respose.status_code==expected_status

@pytest.mark.parametrize ("endpoint,expected_status",
                          [("/status/200",200),
                           ("/status/404",404)],
    ids=["success_response","not_found"])
def test_status_codes4(api_url,endpoint,expected_status):    
    response=requests.get(f"{api_url}{endpoint}")
    assert response.status_code==expected_status

@pytest.mark.parametrize("endpoint,expected_status",
                [("/status/200",200),
                ("/status/404",404),
                ("/status/500",500)],
        ids=["success_response","not_found","server_error"])
def test_api_status_validation(api_url,api_session,endpoint,expected_status):
     response=api_session.get(f"{api_url}{endpoint}")
     assert response.status_code==expected_status