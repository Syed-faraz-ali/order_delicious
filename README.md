# ORDER DELICIOUS

A beginner-friendly restaurant ordering project built with Python and Streamlit. The Python app contains the menu, styling, navigation, ingredient explorer, and working cart. Streamlit renders the interface, so no separate HTML or CSS files (or JavaScript) are needed.

## Project structure

```text
order_delicious_project/
├── backend/
│   ├── app.py
│   └── requirements.txt
└── frontend/
    └── README.md
```

## Run the application

Open a terminal in the `order_delicious_project` folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r backend\requirements.txt
py -m streamlit run backend\app.py
```

If PowerShell prevents environment activation, install and launch without activating:

```powershell
py -m pip install -r backend\requirements.txt
py -m streamlit run backend\app.py
```

Streamlit prints a local URL (usually `http://localhost:8501`) to open in your browser. Internet access is needed for the hosted food photographs and Google font.

## Demo walkthrough

1. Select **Explore our menu** from the sidebar; search for a dish and sort by price.
2. Add a few dishes and open **Your cart**.
3. Use **+**, **−**, or **Remove** to change the order, then place it to see the confirmation.
4. Visit **Flavour gallery**, **Food experience**, and **Ingredients**.
5. Finish at **Our story** for restaurant details and guest reviews.

## Python data structures in the project

- **Dictionary:** `MENU` stores each dish's category, price, description, ingredients, and image identifier.
- **Lists:** vegetarian and non-vegetarian menu names, plus the cart's item keys.
- **Tuple:** `CATEGORIES` stores the fixed food category names.
- **Set:** the ingredient explorer displays unique ingredients for a chosen dish.
- **Functions, loops, and conditions:** render menu cards, process cart changes, filter categories, and calculate the subtotal.
- **Searching and sorting:** menu search is case-insensitive; dishes can be sorted by price.
- **Cart:** session state stores each selected dish and its quantity.

The app is intended as a clear classroom demonstration. Prices, descriptions, and sample reviews are illustrative; replace the contact information and content before publishing.
