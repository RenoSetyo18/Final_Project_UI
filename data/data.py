LOGIN_DATA = {
    "valid_user": {
        "name": "Reno Putro Setyo Singgih",
        "email": "renogalih18@gmail.com",
        "password": "Password123!",
    },
    "valid_email_invalid_password": {
        "email": "renogalih18@gmail.com",
        "password": "WrongPassword999!",
        "error_message": "Your email or password is incorrect!",
    },
    "unregistered_email": {
        "email": "unregistered_qa_999@example.com",
        "password": "Password123!",
        "error_message": "Your email or password is incorrect!",
    },
    "empty_credentials": {
        "email": "",
        "password": "",
    },
}

SEARCH_DATA = {
    "valid_keyword": "Blue Top",
    "invalid_keyword": "XYZ_NONEXISTENT_PRODUCT_999",
    "empty_keyword": "",
}
