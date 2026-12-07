class HomeLocators:
    home_slider = "#slider-carousel"
    button_signup_login = "a[href='/login']"
    button_products = "a[href='/products']"
    button_logout = "a[href='/logout']"
    logged_in_text = "li a:has-text('Logged in as')"


class LoginLocators:
    login_header = "div.login-form h2"
    input_email = "input[data-qa='login-email']"
    input_password = "input[data-qa='login-password']"
    button_login = "button[data-qa='login-button']"
    error_message = "form[action='/login'] p"


class SearchLocators:
    all_products_header = "h2.title:has-text('All Products')"
    searched_products_header = "h2.title:has-text('Searched Products')"
    input_search = "#search_product"
    button_search = "#submit_search"
    product_items = ".features_items .product-image-wrapper"
    product_names = ".features_items .productinfo p"
