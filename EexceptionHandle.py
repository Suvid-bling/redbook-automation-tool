import json,os
import time
import random
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def getcookies(driver):
    driver.implicitly_wait(1)
    savedCookies = driver.get_cookies()
    for cookie in savedCookies:
        driver.add_cookie(cookie)  # Add each cookie individually

#def Totweet(driver,tweet_url):
def saveCookies(driver,filename):
    # Get and store cookies after login
    cookies = driver.get_cookies()

    # Check if the file already exists
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            existing_cookies = json.load(file)
        # Compare existing and new cookies
        if cookies == existing_cookies:
            print("Cookies have not changed, no need to save.")
            return

    # Save new cookies if different or if the file doesn't exist
    with open(filename, 'w') as file:
        json.dump(cookies, file)
    print('New Cookies saved successfully')

def load_cookies(driver, filename,target_url):
    """Load cookies from a file into a Selenium driver."""
    with open(filename, 'r') as file:
        cookies = json.load(file)
    for cookie in cookies:
        if "domain" in cookie and cookie['domain'] not in target_url:
            cookie['domain'] = target_url.split("//")[1]  # Extract domain from URL
        # Avoid issues with domains and paths
        if 'sameSite' in cookie:
            cookie.pop('sameSite')
        driver.add_cookie(cookie)
    print(f"Cookies loaded from {filename}")

def timesleep():
    time.sleep(random.uniform(1,2.5))

def waitForLoad(driver,timeout=30):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )
    timesleep()

def humanclick(driver, element):
    """
    Simulates a human-like click on an element.

    Args:
        driver: The Selenium WebDriver instance.
        element: The WebElement to be clicked.
    """
    try:
        # Step 1: Scroll to the element smoothly
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
        time.sleep(random.uniform(0.5, 1.5))  # Random delay after scrolling

        # Step 2: Hover over the element
        action = ActionChains(driver)
        action.move_to_element(element).perform()
        time.sleep(random.uniform(0.5, 1.5))  # Add a pause to simulate "looking at" the element

        # Step 3: Add random movements before clicking
        action.move_by_offset(random.uniform(-5, 5), random.uniform(-5, 5)).perform()
        time.sleep(random.uniform(0.2, 0.5))  # Small pause before the click
        # Step 4: Click the element
        element.click()

        # Step 5: Add a small post-click delay
        time.sleep(random.uniform(0.5, 2.0))  # Pause to simulate reaction time

    except Exception as e:
        print(f"Failed to perform human-like click: {e}")

def shutup(driver):
    # Wait for the <use> element with xlink:href="#close" inside the <svg> to be clickable
    # Wait for the <use> element with xlink:href="#close" inside the <svg> in the <div> to be clickable
    time.sleep(5)
    close_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH,
                                    "//div[@class='icon-btn-wrapper close-button']//svg[@class='reds-icon']//use[@xlink:href='#close']"))
    )

    # Click the close button once it's clickable
    ActionChains(driver).move_to_element(close_button).click().perform()

    # Optional: Wait for the element to disappear (confirm shutdown)
    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located((By.XPATH,
                                            "//div[@class='icon-btn-wrapper close-button']//svg[@class='reds-icon']//use[@xlink:href='#close']"))
    )

def multTry(function, retries):
    for attempt in range(retries):
        try:
            function()  # Call the function inside the try block
            break  # Exit the loop if the function executes successfully
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")  # Log the exception
            time.sleep(1)  # Wait before retrying
    else:
        raise Exception("Failed to execute the function after retries.")
