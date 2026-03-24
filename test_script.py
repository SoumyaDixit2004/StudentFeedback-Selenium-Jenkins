from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# ===== Function to Handle JS Alerts =====
def handle_alert(driver):
    try:
        alert = driver.switch_to.alert
        print("Validation Alert:", alert.text)
        alert.accept()
        time.sleep(1)
    except:
        pass

# ===== Function to Print Test Case Status =====
def test_case(name):
    print("\n==========", name, "==========")

# ===== Start Browser =====
driver = webdriver.Chrome()
driver.get("C:\\Users\\Soumya\\OneDrive\\Desktop\\DevOps_class\\jinkins\\form.html")
driver.maximize_window()
time.sleep(2)

# =====================================================
# ===== TEST CASE 1: Page Load =====
# =====================================================
test_case("TEST CASE 1: Page Loads Successfully")
print("Page Title:", driver.title)

# =====================================================
# ===== TEST CASE 2: Valid Submission =====
# =====================================================
test_case("TEST CASE 2: Valid Form Submission")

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
handle_alert(driver)

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 3: Empty Fields =====
# =====================================================
test_case("TEST CASE 3: Empty Field Validation")

driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)
handle_alert(driver)

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 4: Invalid Email =====
# =====================================================
test_case("TEST CASE 4: Invalid Email Validation")

driver.find_element(By.ID, "name").send_keys("Soumya")
driver.find_element(By.ID, "email").send_keys("invalidemail")
driver.find_element(By.ID, "mobile").send_keys("9876543210")
driver.find_element(By.ID, "department").send_keys("CSE")
driver.find_element(By.XPATH, "//input[@value='Female']").click()
driver.find_element(By.ID, "feedback").send_keys(
    "This is invalid email test case for checking validation properly working"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)
handle_alert(driver)

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 5: Invalid Mobile =====
# =====================================================
test_case("TEST CASE 5: Invalid Mobile Number")

driver.find_element(By.ID, "name").send_keys("Soumya")
driver.find_element(By.ID, "email").send_keys("test@gmail.com")
driver.find_element(By.ID, "mobile").send_keys("12345")
driver.find_element(By.ID, "department").send_keys("CSE")
driver.find_element(By.XPATH, "//input[@value='Female']").click()
driver.find_element(By.ID, "feedback").send_keys(
    "Testing invalid mobile number validation in this feedback system form"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)
handle_alert(driver)

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 6: Dropdown =====
# =====================================================
test_case("TEST CASE 6: Dropdown Selection")

driver.find_element(By.ID, "department").send_keys("IT")
print("Dropdown selected successfully")
time.sleep(2)

driver.refresh()
time.sleep(2)

# =====================================================
# ===== TEST CASE 7: Reset Button =====
# =====================================================
test_case("TEST CASE 7: Reset Button")

driver.find_element(By.ID, "name").send_keys("Test User")
driver.find_element(By.XPATH, "//button[@type='reset']").click()
print("Form reset successfully")
time.sleep(2)

# ===== Close Browser =====
driver.quit()
