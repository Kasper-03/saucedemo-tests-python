import pytest
from classes import LoginPage, InventoryPage, Checkout
from config import USER_STANDARD, PASSWORD_ALL, FIRST_NAME, LAST_NAME, ZIP_POSTAL_CODE


def test_E2E(driver):
    strona = LoginPage(driver)

    strona.otworz_strone()
    strona.wpisz_dane(USER_STANDARD, PASSWORD_ALL)
    strona.kliknij_zaloguj()

    assert "inventory" in driver.current_url, "Błąd! Nie jesteśmy w sklepie."

    inventory = InventoryPage(driver)

    inventory.dodaj_plecak()
    inventory.przejdz_do_koszyka()

    assert "cart" in driver.current_url, "Błąd! Nie jestesmy w koszyku."

    inventory.kliknij_checkout()
    
    assert "checkout-step-one" in driver.current_url, "Błąd! Nie jesteśmy w pierwszym uzupełnianiu danych"

    checkout = Checkout(driver)

    checkout.uzupelnij_dane(FIRST_NAME, LAST_NAME, ZIP_POSTAL_CODE)
    checkout.przejdz_dalej()

    assert "checkout-step-two" in driver.current_url, "Błąd! Nie jesteśmy w podsumowaniu."

    checkout.zakoncz()

    assert "checkout-complete" in driver.current_url, "Błąd! Nie udało się zakończyć transakcji"