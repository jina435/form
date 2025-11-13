
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time

# Initialize a new Firefox browser session
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

# Set up an explicit wait with increased timeout for slow loading elements
wait = WebDriverWait(driver, 30)  # Increased timeout to 30 seconds
# Dismiss the alert if it appears
try:
    alert = driver.switch_to.alert
    alert.accept()
except:
    pass 
# Fill in the First Name and Last Name
wait.until(EC.element_to_be_clickable((By.ID, "firstName"))).send_keys("sita")
wait.until(EC.element_to_be_clickable((By.ID, "lastName"))).send_keys("karki")

# # Fill in the Email
# wait.until(EC.element_to_be_clickable((By.ID, "userEmail"))).send_keys("sita@gmail.com")
# Wait for the 'Email' field to be clickable and then fill it in
email_field = wait.until(EC.element_to_be_clickable((By.ID, "userEmail")))
email_field.send_keys("sita@gmail.com")

# Scroll the 'Email' field into view
driver.execute_script("arguments[0].scrollIntoView(true);", email_field)

# Select Gender
wait.until(EC.element_to_be_clickable((By.XPATH, "//label[normalize-space()='Female']"))).click()

# Fill in the Mobile Number
number_input = wait.until(EC.element_to_be_clickable((By.ID, "userNumber")))
number_input.send_keys("9745327894")

# Scroll to the Date of Birth field
dob_field = wait.until(EC.element_to_be_clickable((By.ID, "dateOfBirthInput")))
driver.execute_script("arguments[0].scrollIntoView(true);", dob_field)

# Select Date of Birth
dob_field.click()

# Wait for the month dropdown to become clickable and select February
month_select = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "react-datepicker__month-select")))
month_select.send_keys("February")

# Wait for the year dropdown to become clickable and select 2006
year_select = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "react-datepicker__year-select")))
year_select.send_keys("2006")

# Select the 14th day of the month (February)
wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='react-datepicker__day react-datepicker__day--014']"))).click()

# Fill in the Subjects
subjects_input = wait.until(EC.element_to_be_clickable((By.ID, "subjectsInput")))
driver.execute_script("arguments[0].scrollIntoView(true);", subjects_input)
subjects_input.send_keys("Computer Science")
subjects_input.send_keys(Keys.RETURN)

# Scroll to the hobbies section to ensure it's in view
hobbies_label = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="hobbiesWrapper"]/div[2]/div[2]/label')))
driver.execute_script("arguments[0].scrollIntoView(true);", hobbies_label)
driver.execute_script("arguments[0].click();", hobbies_label)

# Upload Picture
upload_picture = wait.until(EC.presence_of_element_located((By.ID, "uploadPicture")))
upload_picture.send_keys(r"C:\Users\Jeena Shrestha\Desktop\pictures\flower.png.png")

# Fill in Current Address
current_address = wait.until(EC.element_to_be_clickable((By.ID, "currentAddress")))
current_address.send_keys("Kapan, Chabahil, Kathmandu")

# Select State
state_input = wait.until(EC.element_to_be_clickable((By.ID, "react-select-3-input")))
state_input.send_keys("NCR")
state_input.send_keys(Keys.RETURN)

# Try to select City Input 
try:
    # Wait for the city input field to appear after state selection
    city_input = wait.until(EC.element_to_be_clickable((By.ID, "react-select-4-input")))

    # Using ActionChains to focus and send the city name directly
    actions = ActionChains(driver)
    actions.move_to_element(city_input).click().send_keys("Delhi").perform()
    city_input.send_keys(Keys.RETURN)  # Optionally press Enter to finalize
    print("Delhi city selected")
except Exception as e:
    print(f"Error selecting city: {e}")

# Submit the form
submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
submit_button.click()


# Pause to view the result
time.sleep(10)

# Close the browser
driver.quit()



