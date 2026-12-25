import pytest
import requests

@pytest.fixture (scope="module")
def api_url():
    print("FIXTURE EXECUTED")
    return "https://httpbin.org"

@pytest.fixture (scope="module")
def api_session():
    session=requests.session()
    yield session
    session.close()
