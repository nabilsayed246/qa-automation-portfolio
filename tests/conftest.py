import pytest 

@pytest.fixture (scope="session")
def shared_user():
    print("Preparing shared test user")
    user= {
        "username":"qa_user",
        "password":"pass123"
    }
    yield user 
    print("Cleaning up shared test user")