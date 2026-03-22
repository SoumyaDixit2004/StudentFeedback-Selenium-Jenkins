function validateForm() {

    let name = document.getElementById("name").value.trim();
    let email = document.getElementById("email").value.trim();
    let mobile = document.getElementById("mobile").value.trim();
    let department = document.getElementById("department").value;
    let feedback = document.getElementById("feedback").value.trim();
    let gender = document.querySelector('input[name="gender"]:checked');

    let emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
    let mobilePattern = /^[0-9]{10}$/;

    if (name === "") {
        alert("Name cannot be empty");
        return false;
    }

    if (!email.match(emailPattern)) {
        alert("Invalid email format");
        return false;
    }

    if (!mobile.match(mobilePattern)) {
        alert("Invalid mobile number");
        return false;
    }

    if (!gender) {
        alert("Select gender");
        return false;
    }

    if (department === "") {
        alert("Select department");
        return false;
    }

    if (feedback.split(" ").length < 10) {
        alert("Feedback must contain at least 10 words");
        return false;
    }

    alert("Form submitted successfully!");
    return true;
}