from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    context_a=browser.new_context()
    context_b=browser.new_context()
    page_a=context_a.new_page()
    page_b=context_b.new_page()

    #page = browser.new_page()
    page_a.goto("https://www.google.com")
    page_b.goto("https://wwww.bing.com")
    print("Page_a title",page_a.title(),"\nPage_b title"
          ,page_b.title())
    browser.close()
