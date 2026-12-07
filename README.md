# final_project_ui

UI Automation Testing untuk website [Automation Exercise](https://www.automationexercise.com/) menggunakan **Pytest**, **Playwright**, dan **Allure Report** dengan arsitektur **Page Object Model (POM)** dan **Pytest Fixtures**.

## Struktur Folder
```text
final_project_ui/
├── data/
│   └── data.py            # Test data Login & Search (Positive & Negative)
├── fixtures/
│   ├── browser.py         # Fixture Playwright browser & screenshot on failure
│   └── login.py           # Fixture auto-register user uji & auto-login (dipakai di Search & Logout)
├── locators/
│   └── locators.py        # Kumpulan selector elemen per halaman
├── pages/
│   ├── base_page.py       # Base class helper Playwright
│   ├── login_pages.py     # Page Object Login
│   ├── search_pages.py    # Page Object Product Search
│   └── logout_pages.py    # Page Object Logout
├── tests/
│   ├── test_login.py      # Positive & Negative test Login (UI_001 - UI_004)
│   ├── test_search.py     # Positive & Negative test Search (UI_005 - UI_007)
│   └── test_logout.py     # Positive & Negative test Logout (UI_008 - UI_010)
├── utils/
│   └── config.py          # Konfigurasi URL & browser
├── conftest.py            # Registrasi global fixture & hook Allure
├── pytest.ini             # Konfigurasi Pytest & output Allure
└── requirements.txt       # Dependencies Python
```

## Cara Instalasi & Menjalankan Test
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest
allure serve allure-results
```
