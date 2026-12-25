import pytest
from qa_functions import login
def test_valid_login(shared_user):
    actual=login("admin","pass123")
    assert actual is True

def test_invalid_login():
    actual=login("admin","wrongpass")
    assert actual is False


@pytest.mark.parametrize ("username, password, expected",[
   
    ("guest", "pass123",False),
    ("","pass123",False),
    ("admin","",False)
])
def test_login_credentials(username,password,expected):
    actual=login(username,password)
    assert actual==expected

def test_shared_user (shared_user):
    assert shared_user["username"]=="qa_user"
    assert shared_user["password"]=="pass123"

@pytest.mark.parametrize ("password,expected",[
    ("pass123",True),
    ("wrongpass",False),
    ("",False)
])
def test_user_password(shared_user,password,expected):
    actual=password==shared_user["password"]
    assert actual==expected
