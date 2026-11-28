# FMart

FMart is a Django and PostgreSQL furniture storefront. It includes a searchable catalogue, INR pricing, product discounts, a shopping cart, checkout, order history, and Django admin.

FMart builds on [Bohdan Kukuruza’s E-Commerce Web Application](https://github.com/bohdankukuruza/Web-App). The FMart changes add storefront branding and localisation, customer information pages, INR order currency, and a local test-card checkout.

## Run locally on Windows

Install Python 3.12 and PostgreSQL. Create an empty PostgreSQL database named `webapp` and use a PostgreSQL role that owns it. Run these commands from the project directory in PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a local `.env` file and replace the database credentials below with your own.

```dotenv
SECRET_KEY=replace-with-a-generated-local-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
DB_NAME=webapp
DB_USER=postgres
DB_PASSWORD=replace-with-your-local-password
DB_HOST=127.0.0.1
DB_PORT=5432
EMAIL_HOST_USER=local@example.com
EMAIL_HOST_PASSWORD=placeholder
STRIPE_PUBLISHABLE_KEY=pk_test_placeholder
STRIPE_SECRET_KEY=sk_test_placeholder
STRIPE_API_VERSION=2025-03-31.basil
ENABLE_TEST_CARD_CHECKOUT=True
```

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py loaddata fixtures/goods/categories.json fixtures/goods/products.json
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Load fixtures into a fresh database. They can overwrite matching records in an existing database. Open [the storefront](http://127.0.0.1:8000/) or [Django admin](http://127.0.0.1:8000/admin/). Add your own product images in admin. Uploaded images live under `media/`.

If login or registration raises `SocialApp.DoesNotExist`, add a Google Social Application in Django admin and associate it with the site for local development. Use your own OAuth credentials for working Google sign-in. Password-reset email requires working SMTP credentials.

## Try checkout

Add a product to the cart and sign in. Select **Pay by test card**, choose **4242 4242 4242 4242**, and enter **1010**. Check the confirmation and order history. The local test flow simulates payment without charging money. It requires both `DEBUG=True` and `ENABLE_TEST_CARD_CHECKOUT=True`. The separate Stripe option requires valid Stripe configuration.

Run the test suite with `python manage.py test` using a PostgreSQL role that can create a test database. Keep `.env`, virtual environments, database exports, and local uploads out of Git.

## Study the project

1. **Catalogue.** Start at `app/urls.py`, then follow `goods/urls.py` to the view, product queryset, and template. Trace how the sale filter and INR prices reach the page.
2. **Cart.** Follow an Add to Cart click through the JavaScript request, the cart view, and the database. Compare a guest session with a signed-in account.
3. **Checkout.** Trace a test-card order through form validation, stock changes, order items, and the confirmation message. Read how the Stripe branch and webhook differ.
4. **Verification.** Run the tests and explain one successful order and one failure case from request to database outcome.
