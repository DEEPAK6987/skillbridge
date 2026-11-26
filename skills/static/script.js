
const form = document.getElementById("registrationForm");

form.addEventListener("submit", function (event) {
    event.preventDefault();

    const fullname = document.getElementById("fullname").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const confirmPassword = document.getElementById("confirmPassword").value;
    const skill = document.getElementById("skill").value;

    const nameError = document.getElementById("nameError");
    const emailError = document.getElementById("emailError");
    const passwordError = document.getElementById("passwordError");
    const confirmPasswordError = document.getElementById("confirmPasswordError");
    const skillError = document.getElementById("skillError");
    const successMessage = document.getElementById("successMessage");

    // Clear previous messages
    nameError.textContent = "";
    emailError.textContent = "";
    passwordError.textContent = "";
    confirmPasswordError.textContent = "";
    skillError.textContent = "";
    successMessage.textContent = "";

    let isValid = true;

    // Validate name
    if (fullname === "") {
        nameError.textContent = "Please enter your full name.";
        isValid = false;
    } else if (!/^[A-Za-z ]+$/.test(fullname)) {
        nameError.textContent = "Name should contain only letters and spaces.";
        isValid = false;
    }

    // Validate email
    

const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (email === "") {
        emailError.textContent = "Please enter your email address.";
        isValid = false;
    } else if (!emailPattern.test(email)) {
        emailError.textContent = "Please enter a valid email address.";
        isValid = false;
    }

    // Validate password
    if (password === "") {
        passwordError.textContent = "Please enter a password.";
        isValid = false;
    } else if (password.length < 8) {
        passwordError.textContent = "Password must contain at least 8 characters.";
        isValid = false;
    }

    // Confirm password
    if (confirmPassword === "") {
        confirmPasswordError.textContent = "Please confirm your password.";
        isValid = false;
    } else if (password !== confirmPassword) {
        confirmPasswordError.textContent = "Passwords do not match.";
        isValid = false;
    }

    // Validate skill selection
    if (skill === "") {
        skillError.textContent = "Please select a skill.";
        isValid = false;
    }

    // Show result
   // Submit valid form data to Django

if (isValid) {
    form.submit();
}
});