from playwright.async_api import Page


class Register(Page):
    def __init__(self, page: Page):
        self.page = page
        self.reg_page_heading = page.locator("h1")
        self.first_name = self.page.locator("#input-firstname")
        self.last_name = self.page.locator("#input-lastname")
        self.email = self.page.locator("#input-email")
        self.telephone = self.page.locator("#input-telephone")
        self.password = self.page.locator("#input-password")
        self.confirm_password = self.page.locator("#input-confirm_password")
        self.newsletter_subscribe = self.page.get_by_role("checkbox",name = 'newsletter')
        self.agree_conditions= self.page.get_by_role("checkbox",name = 'agree')
        self.confirm_submission = self.page.get_by_text("Continue")
