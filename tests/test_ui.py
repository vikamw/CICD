from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import os
import time


def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)


def get_path():
    return "file://" + os.path.abspath("index.html")


def test_success_login():
    driver = get_driver()
    driver.get(get_path())

    time.sleep(1)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("123")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)

    assert driver.find_element(By.ID, "message").text == "Success"
    driver.quit()


def test_fail_login():
    driver = get_driver()
    driver.get(get_path())

    time.sleep(1)

    driver.find_element(By.ID, "username").send_keys("user")
    driver.find_element(By.ID, "password").send_keys("123")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)

    assert driver.find_element(By.ID, "message").text == "Error"
    driver.quit()


def test_title():
    driver = get_driver()
    driver.get(get_path())

    assert driver.title == "CI/CD Lab"
    driver.quit()