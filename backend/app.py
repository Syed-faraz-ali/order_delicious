"""ORDER DELICIOUS: a beginner-friendly Streamlit restaurant ordering app."""

import streamlit as st


# Fixed category details are a tuple; dish records use dictionaries.
CATEGORIES = ("Vegetarian", "Non-Vegetarian")

MENU = {
    "Margherita Pizza": {
        "category": "Vegetarian", "price": 349,
        "description": "Stone-baked pizza with basil, tomato and bubbling mozzarella.",
        "ingredients": ["Pizza dough", "Tomato", "Mozzarella", "Basil", "Olive oil"],
        "image": "photo-1579751626657-72bc17010498",
    },
    "Paneer Tikka": {
        "category": "Vegetarian", "price": 289,
        "description": "Smoky tandoor-grilled paneer with a gently spiced yogurt marinade.",
        "ingredients": ["Paneer", "Yogurt", "Capsicum", "Onion", "Ginger garlic paste", "Turmeric", "Chilli powder", "Garam masala"],
        "image": "photo-1567188040759-fb8a883dc6d8",
    },
    "Veg Burger": {
        "category": "Vegetarian", "price": 229,
        "description": "A crisp vegetable patty with lettuce, tomato and house sauce.",
        "ingredients": ["Potato", "Mixed vegetables", "Lettuce", "Tomato", "Burger bun", "House sauce"],
        "image": "photo-1520072959219-c595dc870360",
    },
    "White Sauce Pasta": {
        "category": "Vegetarian", "price": 319,
        "description": "Creamy alfredo-style pasta with herbs and seasonal vegetables.",
        "ingredients": ["Pasta", "Cream", "Parmesan", "Garlic", "Mushroom", "Herbs"],
        "image": "photo-1473093295043-cdd812d0e601",
    },
    "Veg Biryani": {
        "category": "Vegetarian", "price": 299,
        "description": "Fragrant basmati rice layered with vegetables and warming spices.",
        "ingredients": ["Basmati rice", "Carrot", "Beans", "Onion", "Tomato", "Mint", "Coriander", "Biryani masala"],
        "image": "photo-1589302168068-964664d93dc0",
    },
    "Mushroom Masala": {
        "category": "Vegetarian", "price": 279,
        "description": "Tender mushrooms simmered in a rich, spiced tomato gravy.",
        "ingredients": ["Mushroom", "Tomato", "Onion", "Ginger", "Garlic", "Cream", "Garam masala"],
        "image": "photo-1505576399274-565b52d4ac71",
    },
    "French Fries": {
        "category": "Vegetarian", "price": 149,
        "description": "Golden, crisp fries finished with sea salt and a house dip.",
        "ingredients": ["Potato", "Sea salt", "House dip", "Vegetable oil"],
        "image": "photo-1573080496219-bb080dd4f877",
    },
    "Veg Manchurian": {
        "category": "Vegetarian", "price": 249,
        "description": "Vegetable dumplings tossed in a savoury Indo-Chinese sauce.",
        "ingredients": ["Cabbage", "Carrot", "Spring onion", "Ginger", "Garlic", "Soy sauce"],
        "image": "photo-1512058564366-18510be2db19",
    },
    "Chicken Biryani": {
        "category": "Non-Vegetarian", "price": 379,
        "description": "Dum-cooked chicken and basmati rice scented with saffron and mint.",
        "ingredients": ["Chicken", "Basmati rice", "Onion", "Tomato", "Ginger", "Garlic", "Mint", "Coriander", "Biryani masala", "Saffron"],
        "image": "photo-1563379091339-03246963d96c",
    },
    "Chicken Burger": {
        "category": "Non-Vegetarian", "price": 299,
        "description": "Juicy grilled chicken, crisp lettuce and creamy pepper sauce.",
        "ingredients": ["Chicken", "Burger bun", "Lettuce", "Tomato", "Pepper sauce"],
        "image": "photo-1606755962773-d324e0a13086",
    },
    "Chicken Pizza": {
        "category": "Non-Vegetarian", "price": 429,
        "description": "Stone-baked pizza topped with chicken, herbs and mozzarella.",
        "ingredients": ["Pizza dough", "Chicken", "Tomato", "Mozzarella", "Basil", "Olive oil"],
        "image": "photo-1565299624946-b28f40a0ae38",
    },
    "Chicken Tikka": {
        "category": "Non-Vegetarian", "price": 349,
        "description": "Chargrilled chicken pieces marinated in yogurt and aromatic spices.",
        "ingredients": ["Chicken", "Yogurt", "Lemon", "Ginger garlic paste", "Paprika", "Garam masala"],
        "image": "photo-1599487488170-d11ec9c172f0",
    },
    "Chicken 65": {
        "category": "Non-Vegetarian", "price": 329,
        "description": "Crispy, spicy chicken bites with curry leaves and green chilli.",
        "ingredients": ["Chicken", "Yogurt", "Curry leaves", "Green chilli", "Ginger garlic paste", "Spices"],
        "image": "photo-1603894584373-5ac82b2ae398",
    },
    "Grilled Chicken": {
        "category": "Non-Vegetarian", "price": 449,
        "description": "Herb-marinated chicken grilled until tender and beautifully charred.",
        "ingredients": ["Chicken", "Rosemary", "Garlic", "Lemon", "Olive oil", "Black pepper"],
        "image": "photo-1532550907401-a500c9a57435",
    },
    "Chicken Shawarma": {
        "category": "Non-Vegetarian", "price": 279,
        "description": "Spiced chicken wrap with crunchy vegetables and garlic sauce.",
        "ingredients": ["Chicken", "Pita bread", "Lettuce", "Tomato", "Cucumber", "Garlic sauce"],
        "image": "photo-1529006557810-274b9b2fc783",
    },
    "Fish Fry": {
        "category": "Non-Vegetarian", "price": 359,
        "description": "Fresh fish with a crisp, tangy spice crust and a squeeze of lemon.",
        "ingredients": ["Fish", "Lemon", "Chilli powder", "Turmeric", "Ginger garlic paste", "Rice flour"],
        "image": "photo-1519708227418-c8fd9a32b7a2",
    },
}

# Lists make the two menu groups easy to demonstrate and loop through.
VEGETARIAN_MENU = [name for name, dish in MENU.items() if dish["category"] == CATEGORIES[0]]
NON_VEGETARIAN_MENU = [name for name, dish in MENU.items() if dish["category"] == CATEGORIES[1]]

st.set_page_config(page_title="ORDER DELICIOUS | A taste worth sharing", page_icon="🍷", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
    :root { --wine:#351016; --wine2:#4c171f; --cream:#f8f2e8; --gold:#d8b36a; --muted:#c9b9ae; }
    .stApp { background:var(--wine); color:var(--cream); font-family:'DM Sans',sans-serif; }
    [data-testid="stHeader"] { background:rgba(53,16,22,.92); }
    [data-testid="stSidebar"] { background:#260b10; }
    h1,h2,h3 { font-family:'Playfair Display',serif !important; color:var(--cream) !important; }
    p, label, [data-testid="stMarkdownContainer"] { color:var(--cream); }
    .eyebrow { color:var(--gold); letter-spacing:.22em; text-transform:uppercase; font-size:.75rem; font-weight:700; }
    .hero { border:1px solid rgba(216,179,106,.3); border-radius:24px; padding:4rem 3rem; min-height:390px;
      background:linear-gradient(90deg,rgba(35,8,12,.94),rgba(35,8,12,.56)),url('https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1800&q=85') center/cover; }
    .hero h1 { font-size:clamp(3rem,7vw,6rem) !important; line-height:1.04; margin:.6rem 0; }
    .hero p { color:#eee0d1; font-size:1.12rem; max-width:540px; }
    .dish-card { background:#48191f; border:1px solid rgba(216,179,106,.18); border-radius:18px; padding:12px; height:100%; }
    .dish-card img { width:100%; height:190px; object-fit:cover; border-radius:12px; }
    .dish-card h3 { margin:.75rem 0 .25rem; font-size:1.25rem !important; }
    .dish-card p { color:#ddcfc4; font-size:.9rem; }
    .price { color:var(--gold); font-weight:700; font-size:1.08rem; }
    .section-note { color:#d5c6bb; max-width:760px; }
    .gallery-shell { border:1px solid rgba(216,179,106,.4); border-radius:50% 50% 20px 20px / 28% 28% 20px 20px;
      padding:2rem 1rem 1rem; background:radial-gradient(ellipse at top,#67252d,#351016 72%); }
    .gallery-grid { display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:1rem; align-items:start; }
    .gallery-item { text-align:center; color:var(--cream); }
    .gallery-item:nth-child(even) { margin-top:3rem; }
    .gallery-item img { width:100%; aspect-ratio:1; object-fit:cover; border-radius:50%; border:3px solid var(--gold); }
    .gallery-item p { color:var(--gold); font-weight:700; font-size:.88rem; }
    .oval-shell { border:1px solid var(--gold); border-radius:50%; padding:2rem; background:linear-gradient(120deg,#41141b,#63252b,#351016); }
    .oval-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:1rem; }
    .oval-item { color:var(--cream); }
    .oval-item img { width:100%; height:180px; object-fit:cover; border-radius:45%; border:2px solid rgba(216,179,106,.75); }
    .ingredient { display:inline-block; border:1px solid rgba(216,179,106,.5); border-radius:999px; padding:.45rem .8rem; margin:.25rem; color:#f4dfb6; }
    div.stButton > button { border-radius:999px; border:1px solid var(--gold); background:var(--gold); color:#2d1014; font-weight:700; }
    div.stButton > button:hover { background:#efcf8b; border-color:#efcf8b; color:#2d1014; }
    [data-testid="stMetric"] { background:#48191f; padding:1rem; border-radius:14px; border:1px solid rgba(216,179,106,.2); }
    @media(max-width:700px) { .hero { padding:2rem 1.3rem; min-height:320px; } .dish-card img { height:160px; } .oval-shell { border-radius:28px; }
      .gallery-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } .gallery-item:nth-child(even) { margin-top:0; }
      .oval-grid { grid-template-columns:repeat(2,minmax(0,1fr)); } }
    </style>
    """,
    unsafe_allow_html=True,
)

if "cart" not in st.session_state:
    st.session_state.cart = {}
if "last_order" not in st.session_state:
    st.session_state.last_order = None


def format_price(amount):
    """Format a number as Indian rupees."""
    return f"₹{amount:,.0f}"


def add_to_cart(dish_name):
    """Add one dish or increase its existing cart quantity."""
    st.session_state.cart[dish_name] = st.session_state.cart.get(dish_name, 0) + 1


def change_quantity(dish_name, change):
    """Change quantity and remove the item when it reaches zero."""
    new_quantity = st.session_state.cart.get(dish_name, 0) + change
    if new_quantity <= 0:
        st.session_state.cart.pop(dish_name, None)
    else:
        st.session_state.cart[dish_name] = new_quantity


def cart_subtotal():
    """Calculate the cart subtotal by multiplying price and quantity."""
    return sum(MENU[name]["price"] * quantity for name, quantity in st.session_state.cart.items())


def display_dish_card(dish_name, key_suffix):
    """Render one dish card with its image, details, ingredients, and cart action."""
    dish = MENU[dish_name]
    image_url = f"https://images.unsplash.com/{dish['image']}?auto=format&fit=crop&w=900&q=82"
    st.markdown(
        f"""<div class="dish-card"><img src="{image_url}" alt="{dish_name}">
        <h3>{dish_name}</h3><div class="price">{format_price(dish['price'])}</div>
        <p>{dish['description']}</p><p><b>Ingredients:</b> {", ".join(dish['ingredients'])}</p></div>""",
        unsafe_allow_html=True,
    )
    if st.button("＋ Add to cart", key=f"add_{key_suffix}_{dish_name}"):
        add_to_cart(dish_name)
        st.toast(f"{dish_name} added to your order")


def display_menu(items, section_key):
    """Show dishes in a responsive grid of three columns."""
    for start in range(0, len(items), 3):
        columns = st.columns(3, gap="medium")
        for column, dish_name in zip(columns, items[start:start + 3]):
            with column:
                display_dish_card(dish_name, section_key)


def render_home():
    """Display the restaurant introduction and menu highlights."""
    st.markdown(
        '<div class="hero"><div class="eyebrow">A little Italian soul, a lot of love</div>'
        '<h1>ORDER<br>DELICIOUS</h1><p>Where Every Bite Tells a Delicious Story</p></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    left, right = st.columns([1, 1])
    with left:
        st.markdown("### Crafted for the moments that matter")
        st.markdown('<p class="section-note">Gather around a table of fresh ingredients, thoughtful cooking, and flavours worth sharing. Find your new favourite, made to order.</p>', unsafe_allow_html=True)
        if st.button("Explore our menu  →", key="home_menu"):
            st.session_state.page = "Explore our menu"
            st.rerun()
    with right:
        st.markdown("#### Choose your table")
        st.markdown("🥬 **Vegetarian** · Fresh, colourful, full of flavour")
        st.markdown("🍗 **Non-vegetarian** · Comfort food with a little occasion")
    st.divider()
    st.markdown("### A few house favourites")
    display_menu(["Margherita Pizza", "Paneer Tikka", "Chicken Biryani"], "home")


def render_menu():
    """Search, sort, filter, and display all menu items."""
    st.markdown('<div class="eyebrow">Made fresh, served with love</div>', unsafe_allow_html=True)
    st.title("Explore our menu")
    search = st.text_input("Search dishes", placeholder="Try pizza, tikka, biryani…")
    controls = st.columns([1, 1])
    with controls[0]:
        category = st.selectbox("Filter by", ["All dishes", *CATEGORIES])
    with controls[1]:
        sorting = st.selectbox("Sort by", ["Our menu", "Price: low to high", "Price: high to low"])
    # Search is case-insensitive; sorting uses each dish's stored price.
    selected_items = [
        name for name, dish in MENU.items()
        if (category == "All dishes" or dish["category"] == category)
        and search.strip().lower() in name.lower()
    ]
    if sorting == "Price: low to high":
        selected_items.sort(key=lambda name: MENU[name]["price"])
    elif sorting == "Price: high to low":
        selected_items.sort(key=lambda name: MENU[name]["price"], reverse=True)

    vegetarian = [name for name in selected_items if MENU[name]["category"] == CATEGORIES[0]]
    non_vegetarian = [name for name in selected_items if MENU[name]["category"] == CATEGORIES[1]]
    if vegetarian:
        st.markdown("### 🥬 Vegetarian favourites")
        display_menu(vegetarian, "veg")
    if non_vegetarian:
        st.markdown("### 🍗 Non-vegetarian favourites")
        display_menu(non_vegetarian, "nonveg")
    if not selected_items:
        st.info("No dishes match that search. Try another name.")


def render_gallery():
    """Present a semicircular arrangement of featured dishes."""
    st.markdown('<div class="eyebrow">A feast for the eyes</div>', unsafe_allow_html=True)
    st.title("The flavour arc")
    st.markdown('<p class="section-note">A little orbit of the dishes our guests come back for.</p>', unsafe_allow_html=True)
    featured = ["Margherita Pizza", "Paneer Tikka", "Veg Biryani", "Chicken Biryani", "Grilled Chicken"]
    cards = []
    for name in featured:
        dish = MENU[name]
        image_url = f"https://images.unsplash.com/{dish['image']}?auto=format&fit=crop&w=500&q=80"
        cards.append(
            f'<div class="gallery-item"><img src="{image_url}" alt="{name}">'
            f'<p>{name}<br>{format_price(dish["price"])}</p></div>'
        )
    st.markdown(f'<div class="gallery-shell"><div class="gallery-grid">{"".join(cards)}</div></div>', unsafe_allow_html=True)


def render_oval_experience():
    """Show a selection of vegetarian and non-vegetarian specialties."""
    st.markdown('<div class="eyebrow">Two traditions, one table</div>', unsafe_allow_html=True)
    st.title("The ORDER DELICIOUS experience")
    selections = ["White Sauce Pasta", "Paneer Tikka", "Chicken Tikka", "Fish Fry"]
    cards = []
    for name in selections:
        dish = MENU[name]
        image_url = f"https://images.unsplash.com/{dish['image']}?auto=format&fit=crop&w=600&q=80"
        cards.append(
            f'<div class="oval-item"><img src="{image_url}" alt="{name}">'
            f'<p><b>{name}</b> · {format_price(dish["price"])}</p>'
            f'<p>{dish["description"]}</p></div>'
        )
    st.markdown(f'<div class="oval-shell"><div class="oval-grid">{"".join(cards)}</div></div>', unsafe_allow_html=True)
    st.write(" ")
    st.markdown("Made with care. Shared with joy. Remembered long after the last bite.")


def render_ingredients():
    """Let guests choose a dish and explore its unique ingredient set."""
    st.markdown('<div class="eyebrow">Good food begins with good ingredients</div>', unsafe_allow_html=True)
    st.title("A closer look at what goes in")
    chosen = st.selectbox("Choose a dish", list(MENU.keys()), key="ingredients_dish")
    ingredients = set(MENU[chosen]["ingredients"])  # A set demonstrates unique ingredients.
    st.markdown(f"### {chosen}")
    st.markdown('<div class="section-note">Every ingredient has a place. Tap through the menu to explore each recipe.</div>', unsafe_allow_html=True)
    st.markdown("".join(f'<span class="ingredient">{item}</span>' for item in sorted(ingredients)), unsafe_allow_html=True)


def render_cart():
    """Display cart rows, quantity controls, subtotal, and checkout action."""
    st.markdown('<div class="eyebrow">Your table is almost ready</div>', unsafe_allow_html=True)
    st.title("Your order")
    if not st.session_state.cart:
        st.info("Your cart is waiting for something delicious.")
        if st.button("Browse the menu", key="empty_cart_menu"):
            st.session_state.page = "Explore our menu"
            st.rerun()
        return

    for name in list(st.session_state.cart.keys()):
        dish = MENU[name]
        row = st.columns([3, 1, 1, 1, 1])
        row[0].markdown(f"**{name}**  \n{format_price(dish['price'])} each")
        if row[1].button("−", key=f"minus_{name}"):
            change_quantity(name, -1)
            st.rerun()
        row[2].markdown(f"**{st.session_state.cart[name]}**", help="Quantity")
        if row[3].button("+", key=f"plus_{name}"):
            change_quantity(name, 1)
            st.rerun()
        if row[4].button("Remove", key=f"remove_{name}"):
            st.session_state.cart.pop(name, None)
            st.rerun()
        st.divider()

    subtotal = cart_subtotal()
    st.metric("Subtotal", format_price(subtotal))
    st.caption("Taxes and delivery are included — no surprise fees.")
    if st.button("Place my order", key="checkout"):
        st.session_state.last_order = {
            "items": dict(st.session_state.cart),
            "total": subtotal,
        }
        st.session_state.cart.clear()
        st.rerun()


def render_about():
    """Share restaurant details, contact information, and guest reviews."""
    st.markdown('<div class="eyebrow">A seat at our table</div>', unsafe_allow_html=True)
    st.title("Our story")
    st.markdown(
        "ORDER DELICIOUS brings the warmth of Italian-inspired dining together with much-loved Indian favourites. "
        "We cook to order, make room for every appetite, and believe a memorable meal starts with a generous welcome."
    )
    st.markdown("### Our speciality")
    st.markdown("Hand-stretched pizzas, fragrant biryanis, and tandoor-kissed classics — prepared with fresh ingredients and care.")
    st.markdown("### Fresh, always")
    st.markdown("We choose seasonal produce, prepare ingredients daily, and keep our recipes simple enough for every flavour to shine.")
    st.markdown("### Come say hello")
    st.markdown("📍 24 Garden Lane, Bengaluru · ☎️ +91 80 4567 8900 · ✉️ hello@orderdelicious.example")
    st.markdown("### Kind words from our guests")
    reviews = st.columns(3)
    for column, quote, person in zip(
        reviews,
        ["“The biryani was fragrant and comforting — we'll be back.”", "“Beautifully balanced flavours and such a warm welcome.”", "“Our family found something for everyone. Lovely evening.”"],
        ["Aarav", "Mira", "Rohan"],
    ):
        with column:
            st.markdown(f"> {quote}  \n> — **{person}**")


st.sidebar.markdown("## ORDER DELICIOUS")
st.sidebar.caption("Where Every Bite Tells a Delicious Story")
pages = ["Home", "Explore our menu", "Flavour gallery", "Food experience", "Ingredients", "Your cart", "Our story"]
if "page" not in st.session_state:
    st.session_state.page = "Home"
current_index = pages.index(st.session_state.page) if st.session_state.page in pages else 0
st.session_state.page = st.sidebar.radio("Discover", pages, index=current_index)
cart_count = sum(st.session_state.cart.values())
st.sidebar.markdown(f"🛍️ **{cart_count}** item(s) in your cart")
st.sidebar.caption("Open a section above to explore. Your cart stays saved while you browse.")

if st.session_state.last_order:
    order = st.session_state.last_order
    st.success(f"Thank you! Your order is confirmed. Your total is {format_price(order['total'])}.")
    st.caption("Order summary: " + ", ".join(f"{name} × {qty}" for name, qty in order["items"].items()))

page_renderers = {
    "Home": render_home,
    "Explore our menu": render_menu,
    "Flavour gallery": render_gallery,
    "Food experience": render_oval_experience,
    "Ingredients": render_ingredients,
    "Your cart": render_cart,
    "Our story": render_about,
}
page_renderers[st.session_state.page]()

st.divider()
st.caption("ORDER DELICIOUS · Made with care, served with joy.")
