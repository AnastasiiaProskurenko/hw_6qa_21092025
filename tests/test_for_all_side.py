from time import sleep

import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.firefox.service import Service as FirefoxService

from webdriver_manager.firefox import GeckoDriverManager

from pages_hw.inventory_page import InventoryPage
from pages_hw.log_page import LoginPage
from pages_hw.basket_page import BasketPage
from pages_hw.checkout_page_one import CheckoutPageOne
from pages_hw.checkout_page_two import CheckoutPageTwo
from pages_hw.complete_page import CompletePage


@pytest.fixture
def driver():
    driver = webdriver.Firefox(service=FirefoxService(executable_path=GeckoDriverManager().install()))
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()

def test_success_login(driver):
    login_page=LoginPage(driver)
    login_page.set_username()
    login_page.set_password()
    login_page.click_login()
    assert login_page.get_current_url()=="https://www.saucedemo.com/inventory.html"
    ##############################################
    inventory_page=InventoryPage(driver)
    assert inventory_page.inventory_list_is_displayed()
    inventory_page.buy_backpack()
    inventory_page.buy_t_shirt()
    inventory_page.buy_bodyk()
    inventory_page.go_to_basket()
    ##############################################
    basket_page = BasketPage(driver)
    assert basket_page.get_current_url()=="https://www.saucedemo.com/cart.html"
    basket_page.click_checkout()
    ##############################################
    checkout_page_one = CheckoutPageOne(driver)
    assert checkout_page_one.get_current_url()=="https://www.saucedemo.com/checkout-step-one.html"
    checkout_page_one.set_first_name()
    checkout_page_one.set_last_name()
    checkout_page_one.set_postal_code()
    checkout_page_one.click_continue()
    ##############################################
    checkout_page_two = CheckoutPageTwo(driver)
    assert checkout_page_two.get_current_url()=="https://www.saucedemo.com/checkout-step-two.html"
    assert "$58.29" in checkout_page_two.get_total_summ()
    checkout_page_two.click_finish()
    ##############################################
    complete_page = CompletePage(driver)
    assert complete_page.get_current_url() == "https://www.saucedemo.com/checkout-complete.html"
    complete_page.check_order_success()
    complete_page.click_back_home()
    ##############################################
    inventory_page = InventoryPage(driver)
    assert inventory_page.inventory_list_is_displayed()
    sleep(4)










