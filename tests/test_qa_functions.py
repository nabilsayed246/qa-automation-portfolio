import pytest
from qa_functions import check_test_status,check_test_duration,check_automation

def test_check_test_status():
    data={
        "status":"FAIL",
        "error":None
    }

    assert check_test_status(data) is False

def test_check_test_status_pass():
    data = {
        "status":"PASS",
        "error":None
    }

    assert check_test_status(data) is True

def test_check_test_status_with_error():
    data={

        "status":"PASS",
        "error":"Connection timeout"

    }
    assert check_test_status(data) is False

def test_check_test_status_fail_with_error():
    data={

        "status":"FAIL",
        "error":"Invalid password"

    }
    assert check_test_status(data)is False



@pytest.fixture(scope="module")
def sample_data():
    print("Fixture is running")
    return {
        "username":"tester",
        "password":"12345"
    }

def test_sample_data(sample_data):
    assert sample_data["username"]=="tester"

def test_sample_password(sample_data):
    assert sample_data["password"]=="12345"

@pytest.fixture(scope="class")
def login_data():
    print("Preparing login data")
    return{
        "username":"admin",
        "password":"12345"


         }

class TestLogin:
    def test_valid_username(self,login_data):
        assert login_data["username"]=="admin"

    def test_valid_password(self,login_data):
        assert login_data["password"]=="12345"

@pytest.fixture
def test_user():
    return {
        "username":"qa_user",
        "password":"pass123"
    }
def test_username(test_user):
    assert test_user["username"]=="qa_user"

def test_password(test_user):
    assert test_user["password"]=="pass123"

def test_credentials_exist(test_user):
    assert test_user["username"]!= "" and test_user["password"]!=""

@pytest.mark.parametrize("username",[

    "qa_user",
    "admin",
    "tester",
    "guest"

])

def test_username_parametrized(username):
    assert username!=""  

@pytest.mark.parametrize("username, password, expected",[
    ("admin","pass123",True),
    ("tester","test456",False),
    ("qa_user","qa789",False),
    ("admin","wrongpass",False),
    ("","pass123",False)

])

def test_login_credentials(username,password,expected):
    actual= username =="admin" and password == "pass123"
    assert actual==expected

@pytest.mark.parametrize("password,expected",[
    ("password123",True),
    ("hello123",True),
    ("abc123",False),
    ("12345678",True),
    ("",False),
    ("1234567",False)

]) 

def test_password_length(password,expected):
    actual=len(password)>=8
    assert actual==expected

def test_check_test_status_missing_key():
    data={"error":None}

    with pytest.raises(KeyError):
        check_test_status(data)

def test_check_test_status_missing_key_message():
    data ={"error":None}

    with pytest.raises(KeyError) as exc_info:
        check_test_status(data)
    
    assert "status" in str(exc_info.value)


def test_check_test_status_invalid_value():
    data={
        "status":"PENDING",
        "error":None
    }
    assert check_test_status(data) is False 

def test_check_test_status_missing_error():
    data={"status":"PASS"}     
    assert check_test_status(data)is True

def test_check_test_status_none_value():
    data={
        "status":None,
        "error":None
    }
    assert check_test_status(data) is False

def test_check_test_status_wrong_exception():
    data = {"status":"PASS","error":None, "duration":2}

    #with pytest.raises(KeyError):
    #   check_test_duration(data)
    assert check_test_duration(data) is True

def test_shared_username(shared_user):
        assert shared_user["username"]=="qa_user"

def test_shared_password(shared_user):
        assert shared_user["password"]=="pass123"

def test_check_automation():
    data={"automated":True}

    assert check_automation(data) is True

def test_check_automation_false():
    data={"automated":False}

    assert check_automation(data) is False