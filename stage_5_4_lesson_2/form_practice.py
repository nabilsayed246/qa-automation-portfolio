from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()

    practice_page = Path(__file__).with_name("form_practice.html").resolve()
    page.goto(practice_page.as_uri())

    print("Page title:", page.title())

    # Lesson 2 exercises will be added here together.
    # We will practise checkboxes, radio buttons, dropdowns and submission.
    python_checkbox=page.get_by_label("Python")
    python_checkbox.check()
    print("Python selected:", python_checkbox.is_checked())
    
    expect(python_checkbox).to_be_checked()
    python_checkbox.uncheck()
    print("Python selected after unchecking",python_checkbox.is_checked())
    expect(python_checkbox).not_to_be_checked()

    hands_on=page.get_by_label("Hands-on practice")
    hands_on.check()
    print("Hands-on selected",hands_on.is_checked())
    expect(hands_on).to_be_checked()

    video=page.get_by_label("Video")
    video.check()
    print("Video:",video.is_checked())
    print("Hands-on:",hands_on.is_checked())
    expect(video).to_be_checked()
    expect(hands_on).not_to_be_checked()

    study_hours=page.get_by_label("Choose your target")
    study_hours.select_option(label="3 hours")
    print("Selected hours:",study_hours.input_value())
    expect(study_hours).to_have_value("3 hours")
    expect(study_hours.locator("option:checked")
           ).to_have_text("3 hours")
    submit_button=page.get_by_role("button",name="Submit")
    submit_button.click()
    result=page.locator("#result")
    print("Submission result",result.inner_text())
    expect(result).to_contain_text("Format: Video")
    expect(result).to_contain_text("Study time: 3 hours")

    python=page.get_by_label("Python")
    python.check()
    print("Python checked: ",python.is_checked())
    python.uncheck()
    print("Python checked:",python.is_checked())

    video=page.get_by_label("Video")
    video.check()

    print("Video selected",video.is_checked())
    study_hours=page.get_by_label("Choose your target")
    study_hours.select_option(label="3 hours")
    expect(study_hours).to_have_value("3 hours")
    print("The result is",result.inner_text())
    expect(result).to_contain_text("Study time: 3 hours")

    login=page.get_by_label("Login")
    login.click()
    expect(success_message)  .to_be_visible()

    password=page.get_by_label("Password")
    password.fill("MyPassword123")

    email=page.get_by_label("Email")
    email.fill("test@gmail.com")
    password=page.get_by_label("Password")
    password.fill("MyPassword123")

    print("Ran till here END")

    login=page.get_by_role("button",name="Login")
    login.click()
    success_msg=page.locator("#Success")
    expect(success_msg).to_contain_text("Login successful")





    def test_page1(page):
       page.goto("https://saucedemo.com")
       expect(page).to_have_title("Swag Labs")










    browser.close()
