from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# ===== Function to Handle Alerts =====
def handle_alert(driver):
    try:
        alert = driver.switch_to.alert
        print("Alert:", alert.text)
        alert.accept()
        time.sleep(1)
    except:
        pass


# ===== Start Browser =====
driver = webdriver.Chrome()

driver.get("C:\\Users\\Soumya\\OneDrive\\Desktop\\DevOps_class\\jinkins\\form.html")

driver.maximize_window()
time.sleep(2)

# ===== TEST CASE 1: Page Load =====
print("Page Title:", driver.title)

# =====================================================
# ===== TEST CASE 2: VALID FORM SUBMISSION =====
# =====================================================

driver.find_element(By.ID, "name").send_keys("Soumya")
driver.find_element(By.ID, "email").send_keys("soumya@gmail.com")
driver.find_element(By.ID, "mobile").send_keys("9876543210")

driver.find_element(By.ID, "department").send_keys("CSE")
driver.find_element(By.XPATH, "//input[@value='Female']").click()

driver.find_element(By.ID, "feedback").send_keys(
    "This system is very helpful for students and improves overall learning experience"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

handle_alert(driver)   # ✅ FIX APPLIED

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 3: RESET BUTTON =====
# =====================================================

driver.find_element(By.ID, "name").send_keys("Test")
driver.find_element(By.XPATH, "//button[@type='reset']").click()
time.sleep(2)

# =====================================================
# ===== TEST CASE 4: INVALID EMAIL =====
# =====================================================

driver.find_element(By.ID, "name").send_keys("Soumya")
driver.find_element(By.ID, "email").send_keys("invalidemail")   # ❌ Invalid
driver.find_element(By.ID, "mobile").send_keys("9876543210")

driver.find_element(By.ID, "department").send_keys("CSE")
driver.find_element(By.XPATH, "//input[@value='Female']").click()

driver.find_element(By.ID, "feedback").send_keys(
    "This is invalid email test case for checking validation properly working"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

handle_alert(driver)   # ✅ FIX APPLIED

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 5: INVALID MOBILE =====
# =====================================================

driver.find_element(By.ID, "name").send_keys("Soumya")
driver.find_element(By.ID, "email").send_keys("test@gmail.com")
driver.find_element(By.ID, "mobile").send_keys("12345")   # ❌ Invalid

driver.find_element(By.ID, "department").send_keys("CSE")
driver.find_element(By.XPATH, "//input[@value='Female']").click()

driver.find_element(By.ID, "feedback").send_keys(
    "Testing invalid mobile number validation in this feedback system form"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)

handle_alert(driver)   # ✅ FIX APPLIED

time.sleep(2)

# ===== Close Browser =====
driver.quit()