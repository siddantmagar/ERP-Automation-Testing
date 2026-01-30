class LoginPage:
    def __init__(self, page):
        self.page = page

        # Login page selectors
        self.email_input = "#MainContent_Email"
        self.password_input = "#MainContent_Password"
        self.login_button = "input[value='Log in']"

        # After login selector (Log off button)
        self.logout_button = "button:has-text('Log off')"

    def open(self, url):
        self.page.goto(url)


    def login(self, email, password):
        self.page.fill(self.email_input, email)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)

    def wait_for_successful_login(self):
        self.page.wait_for_selector(self.logout_button, timeout=15000)
