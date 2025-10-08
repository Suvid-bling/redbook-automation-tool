from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from actions import login, logout, like_tweet, retweet_tweet, comment_tweet, follow_user, message_user
from utils import find_tweets

# Initialize WebDriver
def get_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    return driver

def test_actions(driver):
    # Example usage:
    username = ""
    password = ""
    phone = ""

    # Login
    if login(driver, username, password, phone):
        try:
            # Example actions
            tweet_url = "https://x.com/TheEVuniverse/status/1839566467634729458"
            user_profile_url = "https://x.com/TheEVuniverse"
            keyword = "marvel fans"
            message_text = "Hello!"
            comment_text = "Hi!"

            tweets = find_tweets(driver, keyword, 50)
            print(len(tweets))
            # like_tweet(driver, tweet_url)
            # retweet_tweet(driver, tweet_url)
            # comment_tweet(driver, tweet_url, comment_text)
            # report_tweet(driver, tweet_url)
            # follow_user(driver, user_profile_url)
            # message_user(driver, user_profile_url, message_text)
            # report_user(driver, user_profile_url)
        finally:
            # Logout
            logout(driver)
    else:
        print("Login failed.")

# Example usage
driver = get_driver()
test_actions(driver)
""         # try:
        #     WebDriverWait(driver, 20).until(EC.element_to_be_clickable(
        #         (By.XPATH, "//span[text()='登录']"))).click()
        # # Wait for the page to load
        # except:
        #     pass
        #
        # timesleep()
        # waitForLoad(driver)
        # # Locate the username input field and enter username
        # username_input = WebDriverWait(driver, 10).until(
        #     EC.element_to_be_clickable((By.NAME, 'blur'))
        # )
        # timesleep()
        # for character in username:
        #     username_input.send_keys(character)
        #     time.sleep(0.1)  # Adjust the delay to make typing more natural
        #
        # timesleep()
        #
        # try:
        #     #verification_code =  getAuthCode()
        #     #Locate the verification code input field and enter the code
        #     code_input = driver.find_element(By.XPATH, "//input[@placeholder='输入验证码']")
        #     for character in "123456":
        #         code_input.send_keys(character)
        #         time.sleep(0.1)
        #
        #     time.sleep(30) #手动输入验证码
        #     # Press 'Enter' to log in
        #     icon_wrapper = driver.find_element(By.CLASS_NAME, 'icon-wrapper')
        #     humanclick(driver,icon_wrapper)
        #     timesleep()
        #
        #     signin = driver.find_element(By.CLASS_NAME, 'submit')
        #     humanclick(driver,signin)
        #     # Wait for login to complete
        #     time.sleep(5)
        #     getcookies(driver)
        #
        # except:
        #     # Locate the username input field and enter username
        #     phone_input = driver.find_element(By.TAG_NAME, 'input')  # The only available input field
        #     phone_input.send_keys(phone)
        #
        #     # Press 'Next' to go to the password field
        #     phone_input.send_keys(Keys.ENTER)
        #
        #     # Wait for the password field to load
        #     time.sleep(5)
        #
        #     # Locate the password input field and enter password
        #     password_input = driver.find_element(By.NAME, 'password')
        #     password_input.send_keys(password)
        #
        #     # Press 'Enter' to log in
        #     password_input.send_keys(Keys.ENTER)
        #
        #     # Wait for login to complete
        #     time.sleep(5)
        #
        # return True
\
"""
if 'login' in driver.current_url:
    # Ask for login Manually
    # Demo Account Login  User: xp4224314@gmail.com   :: Password: FN2jY4vbgPx9Uk
    print('Please Login the the website')
    print('Press Enter after successful login ...')
    input('>: ')

    # After successful login save new session cookies ot json file
    saveCookies(driver)

else:
    print('Previous session loaded')
"""