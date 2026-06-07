function showMessage(text, isSuccess = false) {
    const messageDiv = document.getElementById('message');
    if (messageDiv) {
        messageDiv.textContent = text;
        messageDiv.style.color = isSuccess ? 'green' : 'red';
        messageDiv.style.padding = '10px';
        messageDiv.style.border = '1px solid ' + (isSuccess ? 'green' : 'red');
        messageDiv.style.borderRadius = '4px';
        messageDiv.style.backgroundColor = isSuccess ? '#d4edda' : '#f8d7da';
    }
}

async function registerUser() {
    const regName = document.getElementById('regName').value;
    const regEmail = document.getElementById('regEmail').value;
    const regPassword = document.getElementById('regPassword').value;

    const payload = {
        name: regName,
        email: regEmail,
        password: regPassword,
    }

    const button = document.querySelector('button[onclick="registerUser()"]');
    button.disabled = true;
    button.textContent = 'Registering...';

    try {
        const response = await fetch('/api/signup/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            localStorage.setItem('userEmail', regEmail);
            showMessage("User created successfully! Redirecting to OTP verification...", true);
            setTimeout(() => {
                window.location.href = '/otp/';
            }, 1500);
        } else if (response.status === 429) {
            showMessage("Too many requests. Please wait before trying again.");
        } else {
            const errorData = await response.json();
            const errorMsg = Object.values(errorData).flat().join('\n');
            showMessage(errorMsg || "Registration failed. Please check your details.");
        }
    } catch (error) {
        showMessage("Network error. Please try again.");
    } finally {
        button.disabled = false;
        button.textContent = 'Register';
    }
};

async function loginUser() {
    const logEmail = document.getElementById('logEmail').value;
    const logPassword = document.getElementById('logPassword').value;

    const payload = {
        email: logEmail,
        password: logPassword,
    };

    const button = document.querySelector('button[onclick="loginUser()"]');
    button.disabled = true;
    button.textContent = 'Signing In...';

    try {
        const response = await fetch('/api/login/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            showMessage("Login successful!", true);
        } else if (response.status === 429) {
            showMessage("Too many login attempts. Please wait before trying again.");
        } else {
            const errorData = await response.json();
            showMessage(errorData.message || "Invalid email or password.");
        }
    } catch (error) {
        showMessage("Network error. Please try again.");
    } finally {
        button.disabled = false;
        button.textContent = 'Signin';
    }
}

async function otpUser() {
    const email = localStorage.getItem('userEmail');
    if (!email) {
        showMessage("Email not found. Please sign up again.");
        alert("Email not found. Please sign up again.");
        window.location.href = '/';
        return;
    }

    const otp = document.getElementById('otp').value;

    const payload = {
        email: email,
        otp: otp,
    };

    const button = document.querySelector('button[onclick="otpUser()"]');
    button.disabled = true;
    button.textContent = 'Verifying...';

    try {
        const response = await fetch('/api/verify_otp/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            localStorage.removeItem('userEmail');
            showMessage("Account verified successfully! Redirecting to sign in...", true);
            setTimeout(() => {
                window.location.href = '/signin/';
            }, 1500);
        } else if (response.status === 429) {
            showMessage("Too many attempts. Please wait before trying again.");
        } else {
            const errorData = await response.json();
            const errorMsg = errorData.message || Object.values(errorData).flat().join('\n');
            showMessage(errorMsg || "Verification failed");
        }
    } catch (error) {
        showMessage("Network error. Please try again.");
    } finally {
        button.disabled = false;
        button.textContent = 'Verify OTP';
    }
};