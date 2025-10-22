from appium import webdriver
from appium.options.common import AppiumOptions

from dotenv import load_dotenv
from os import getenv

from time import sleep

# Load environment variables from .env file
load_dotenv()

API_KEY = getenv('HS_API_KEY')

ALB_WD_URL = f"https://appium-dev.headspin.io:443/v0/{API_KEY}/wd/hub"

capabilities = {
    "platformName": "roku",
    "appium:automationName": "roku",
    "appium:deviceName": "X02000CR0M6S",
    "appium:udid": "X02000CR0M6S"
}

options_I_am_using_to_define_the_test = AppiumOptions().load_capabilities(capabilities)

driver = webdriver.Remote(command_executor=ALB_WD_URL, options=options_I_am_using_to_define_the_test)

sleep(20)

driver.quit()
