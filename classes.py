from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import URL, TIMEOUT

class LoginPage():
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.login_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def otworz_strone(self):
        print(f"Otwieram adres: {URL}")
        self.driver.get(URL)

    def wpisz_dane(self, user, password):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.visibility_of_element_located(self.login_field)
            ).send_keys(user)
        
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.visibility_of_element_located(self.password_field)
            ).send_keys(password)

    def kliknij_zaloguj(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()


class InventoryPage():
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.cart = (By.CLASS_NAME, "shopping_cart_link")
        self.checkout = (By.ID, "checkout")

    def dodaj_plecak(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.backpack)
        ).click()

    def przejdz_do_koszyka(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.cart)
        ).click()
               
    def kliknij_checkout(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.checkout)
        ).click()

class Checkout():
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.zip_postal_code = (By.ID, "postal-code")
        self.conti_button = (By.ID, "continue")
        self.end = (By.ID, "finish")

    def uzupelnij_dane(self, first, last, code):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.visibility_of_element_located(self.first_name)
        ).send_keys(first)
        
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.visibility_of_element_located(self.last_name)
        ).send_keys(last)

        WebDriverWait(self.driver, TIMEOUT).until(
            EC.visibility_of_element_located(self.zip_postal_code)
        ).send_keys(code)
    
    def przejdz_dalej(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.conti_button)
        ).click()

    def zakoncz(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.end)
        ).click()
