from selenium import webdriver 

driver = webdriver.Chrome() 

driver.get("https://www.google.com") 

assert "Google1" in driver.title 

driver.quit()
