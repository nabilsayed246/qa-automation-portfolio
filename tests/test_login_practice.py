from temp_practice import login

def test_valid_login():
    assert login("admin","pass123")==True

def test_wrong_password():
    assert login("admin","wrongpass")==False

def test_wrong_username():
    assert not login("guest","pass123")

def test_wrong_username_and_password():
    assert not login("guest","wrongpass")

def test_empty_username():
    assert not login("","pass123")

def test_empty_password():
    assert not login("admin","")

def test_empty_username_message (capsys):
    login("","pass123")
    captured=capsys.readouterr()
    assert "Username and/or password can't be empty" in captured.out

