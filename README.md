# EcoFinds - Sustainable Second-Hand Marketplace

EcoFinds is a Django-powered web application that serves as a marketplace for second-hand items, promoting sustainability and reuse.

## Features

*   User registration and authentication
*   Create, edit, and delete listings
*   Browse listings with search, filtering, and sorting
*   Session-based shopping cart
*   Mock checkout process
*   User dashboard to manage listings and view past orders

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd EcoFinds
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply database migrations:**
    ```bash
    python manage.py migrate
    ```

5.  **Create a superuser:**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Seed the database with sample data (optional):**
    ```bash
    python manage.py seed_data
    ```

7.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```

The application will be available at `http://127.0.0.1:8000/`.

## Demo Flow

1.  **Register a new user or log in as the superuser.**
2.  **Browse the listings on the homepage.**
3.  **Use the search, filter, and sort functionality.**
4.  **Click on a listing to view its details.**
5.  **Add items to the cart.**
6.  **Go to the cart page and proceed to checkout.**
7.  **Confirm the mock purchase.**
8.  **Go to the dashboard to view your listings and past orders.**
9.  **Create a new listing from the dashboard.**