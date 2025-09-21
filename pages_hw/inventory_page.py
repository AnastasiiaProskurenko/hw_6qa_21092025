
from selenium.webdriver.common.by import By


class InventoryPage:
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_BAG = (By.XPATH, '//*[@id="add-to-cart-sauce-labs-backpack"]')
    ITEM_T_SHIRT = (By.XPATH, '//*[@id="add-to-cart-sauce-labs-bolt-t-shirt"]')
    ITEM_BODYK = (By.XPATH, '//*[@id="add-to-cart-sauce-labs-onesie"]')
    OK_BUTTON = (By.XPATH, '//div[contains(@class,"credentials-bubble")]//button[text()="OK"]')
    SHOPPING_BASKET=(By.XPATH,'//*[@id="shopping_cart_container"]')

    def __init__(self, driver):
        self.driver = driver

    def inventory_list_is_displayed(self):
        return self.driver.find_element(*self.INVENTORY_LIST).is_displayed()

    def check_counts_of_inventory_item(self):
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def click_ok_button(self):
        self.driver.find_element(*self.OK_BUTTON).click()

    def buy_backpack(self):
        self.driver.find_element(*self.ITEM_BAG).click()

    def buy_t_shirt(self):
        self.driver.find_element(*self.ITEM_T_SHIRT).click()

    def buy_bodyk(self):
        self.driver.find_element(*self.ITEM_BODYK).click()

    def go_to_basket(self):
        self.driver.find_element(*self.SHOPPING_BASKET).click()

