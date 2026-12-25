from playwright.sync_api import expect
import pytest


def test_page1(page):
       page.goto("https://saucedemo.com")
       expect(page).to_have_title("Swag Labs")

def test_page2(page):
       page.goto("https://saucedemo.com")
       expect(page).to_have_url("https://www.saucedemo.com/")

def test_page3(page):
       page.goto("https://saucedemo.com")
       username=page.get_by_placeholder("Username")
       expect(username).to_be_visible()

def test_page4(page):
       page.goto("https://saucedemo.com")
       username=page.get_by_placeholder("Username")
       username.fill("standard_user")
       password=page.get_by_placeholder("Password")
       password.fill("secret_sauce")
       login=page.get_by_role("button",name="Login")
       login.click()
       expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

@pytest.fixture
def open_saucedemo(page):
       page.goto("https://www.saucedemo.com/")
       return page

@pytest.fixture
def login_page(open_saucedemo):
       return LoginPage(open_saucedemo)

def test_login_page(open_saucedemo):
       username=open_saucedemo.get_by_placeholder("Username")
       expect (username).to_be_visible()

def test_password_field(open_saucedemo):
       password=open_saucedemo.get_by_placeholder("Password")
       expect (password).to_be_visible()

def test_login_button(open_saucedemo):
       login=open_saucedemo.get_by_role("button",name="Login")
       expect(login).to_be_visible()

def test_username_field(open_saucedemo):
       username=open_saucedemo.get_by_placeholder("Username")
       expect(username).to_be_visible()

def test_invalid_login(open_saucedemo):
       username=open_saucedemo.get_by_placeholder("Username")
       username.fill("standard_user")
       password=open_saucedemo.get_by_placeholder("Password")
       password.fill("wrongpassword")
       login=open_saucedemo.get_by_role("button",name="Login")
       login.click()
       err_msg=open_saucedemo.locator('[data-test="error"]')
       expect(err_msg).to_be_visible()
       expect(err_msg).to_contain_text("Username and password do not match")

def test_empty_login(open_saucedemo):
       login=open_saucedemo.get_by_role("button",name="Login")
       login.click()
       err_msg=open_saucedemo.locator('[data-test="error"]')  
       expect(err_msg).to_contain_text("Username is required")

def test_invalid_username(open_saucedemo):
       username=open_saucedemo.get_by_placeholder("Username")
       password=open_saucedemo.get_by_placeholder("Password")
       username.fill("wrong_user")
       password.fill("secret_sauce")
       login=open_saucedemo.get_by_role("button",name="Login")
       login.click()
       err_msg=open_saucedemo.locator('[data-test="error"]')
       expect(err_msg).to_contain_text("Username and password do not match")

def test_invalid_password(open_saucedemo):
       username=open_saucedemo.get_by_placeholder("Username")
       password=open_saucedemo.get_by_placeholder("Password")
       username.fill("standard_user")
       password.fill("wrong_passsword")
       login=open_saucedemo.get_by_role("button",name="Login")
       login.click()
       err_msg=open_saucedemo.locator('[data-test="error"]')
       expect (err_msg).to_contain_text("Username and password do not match")

def test_locked_out_user(open_saucedemo):
       username=open_saucedemo.get_by_placeholder("Username")
       password=open_saucedemo.get_by_placeholder("Password")
       username.fill("locked_out_user")
       password.fill("secret_sauce")
       login=open_saucedemo.get_by_role("button",name="Login")
       login.click()
       err_msg=open_saucedemo.locator('[data-test="error"]')
       expect(err_msg).to_contain_text("locked out")

class LoginPage:
       def __init__(self,page):
              self.page=page
              self.username=page.get_by_placeholder("Username")
              self.password=page.get_by_placeholder("Password")
              self.login=page.get_by_role("button",name="Login")
              self.err_msg=page.locator('[data-test="error"]')

       def enter_username(self,username):
              self.username.fill(username)

       def enter_password(self,password):
              self.password.fill(password)   

       def click_login(self):
              self.login.click()

       def expect_error(self,message):
              expect(self.err_msg).to_contain_text(message)
       def expect_success(self):
              expect(self.page.locator(".title")).to_contain_text("Products")
              expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")

       def expect_inventory_item(self,item_name):
              expect(self.page.locator(".inventory_item_name",has_text=item_name)).to_be_visible()

       def expect_inventory_item_invisible(self,item_name):
              expect(self.page.locator(".inventory_item_name",has_text=item_name)).not_to_be_visible()

       def expect_login_button_visible(self):
              expect(self.page.get_by_role("button",name="Login")).to_be_visible()

       def click_logout(self):
              self.page.get_by_role("button",name="Open Menu").click()
              self.page.locator("#logout_sidebar_link").click()

@pytest.mark.parametrize("username,password,expected_result,expected_message",[
       ("standard_user","wrong_password","error","Username and password do not match"),
       ("locked_out_user","secret_sauce","error","locked out"),
       ("standard_user","","error","Password is required"),
       ("standard_user","secret_sauce","success","Products"),
       ("","","error","Username is required"),
       ("standard_user","","error","Password is required"),
       ("wrong_user","secret_sauce","error","Username and password do not match"),
       ("another_user","secret_sauce","error","Username and password do not match")
       
])

def test_pom_login(login_page,username,password,expected_result,expected_message):
       login_page.enter_username(username)
       login_page.enter_password(password)
       login_page.click_login()
       if expected_result=="success":
              login_page.expect_success()
              login_page.expect_inventory_item("Sauce Labs Backpack")
       else:
              login_page.expect_error(expected_message)       

def test_logout(login_page):
       login_page.enter_username("standard_user")
       login_page.enter_password("secret_sauce")
       login_page.click_login()

       login_page.click_logout()
       login_page.expect_login_button_visible()


@pytest.mark.parametrize("username,password,expected_message",[
       ("standard_user","wrongpass","Username and password do not match"),
       ("locked_out_user","secret_sauce","locked out")
])


def test_login_errors(login_page,username,password,expected_message):
       login_page.enter_username(username)
       login_page.enter_password(password)
       login_page.click_login()
       login_page.expect_error(expected_message)

def test_complete_user_journey(login_page):
       login_page.enter_username("standard_user")
       login_page.enter_password("secret_sauce")
       login_page.click_login()
       login_page.expect_success()
       login_page.expect_inventory_item("Sauce Labs Backpack")
       login_page.click_logout()
       login_page.expect_login_button_visible()

def test_verify_user(login_page):
       login_page.enter_username("standard_user")
       login_page.enter_password("secret_sauce")
       login_page.click_login()
       login_page.expect_success()
       login_page.expect_inventory_item("Sauce Labs Backpack")
       login_page.click_logout()
       login_page.expect_login_button_visible()

@pytest.mark.parametrize("username,password",[
       ("standard_user","secret_sauce"),
       ("problem_user","secret_sauce")
])
def test_2users(login_page,username,password):
       login_page.enter_username(username)
       login_page.enter_password(password)
       login_page.click_login()
       login_page.expect_success()
       login_page.expect_inventory_item("Sauce Labs Backpack")