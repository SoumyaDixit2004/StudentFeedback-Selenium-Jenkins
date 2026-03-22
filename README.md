```
# Student Feedback Form using Selenium & Jenkins

## Description
This project is a Student Feedback Registration Form developed using HTML, CSS, and JavaScript. The form includes input validation and is tested using Selenium WebDriver. Jenkins is used to automate the execution of test cases, demonstrating a Continuous Integration (CI) pipeline.

---

## Technologies Used
- HTML
- CSS
- JavaScript
- Python (Selenium)
- Jenkins (LTS)
- ChromeDriver
- Git & GitHub

---

## Features
- User-friendly feedback form
- Client-side validation using JavaScript
- Automated testing using Selenium
- Continuous Integration using Jenkins

---

## Test Cases Implemented
- Form loads successfully
- Valid form submission
- Empty field validation
- Invalid email format validation
- Invalid mobile number validation
- Dropdown selection test
- Submit and Reset button functionality

---

## Project Structure
```

StudentFeedback-Selenium-Jenkins/
│
├── form.html
├── style.css
├── script.js
├── test_script.py
├── README.md
└── screenshots/

````

---

## How to Run the Project

### 1. Open the Form
Open `form.html` in a browser

### 2. Run Selenium Script
```bash
python test_script.py
````

### 3. Run Using Jenkins

* Create a Freestyle Job
* Add build step:

```bash
python test_script.py
```

* Click Build Now

---

## Output

Jenkins Console Output:

```
Page Title: Student Feedback Form
Alert: Form submitted successfully!
Alert: Invalid email format
Alert: Invalid mobile number
Finished: SUCCESS
```

---

## Result

All test cases were executed successfully. Jenkins build status was SUCCESS.

---

## Conclusion

This project demonstrates integration of frontend development with automated testing and Continuous Integration using Selenium and Jenkins.

```
