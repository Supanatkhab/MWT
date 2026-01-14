import streamlit as st
from database import load_menu_data_from_db

# ======================
# CART UPDATE
# ======================
def update_cart(row_id, row_name, row_price):
    qty = st.session_state[f"qty_{row_id}"]

    if qty > 0:
        st.session_state.cart[row_id] = {
            "name": row_name,
            "price": row_price,
            "quantity": qty
        }
    else:
        st.session_state.cart.pop(row_id, None)


# ======================
# MENU PAGE
# ======================
def show_menu_page(CATEGORIES, set_page):

    # ---------- INIT ----------
    if "cart" not in st.session_state:
        st.session_state.cart = {}

    if "language" not in st.session_state:
        st.session_state.language = "th"

    # ---------- CSS ----------
    st.markdown("""
    <style>
    h1 { text-shadow: 2px 2px 10px #000; }

    /* ===== CATEGORY ===== */
    div[data-testid="stRadio"] > div {
        background: rgba(200,200,200,0.25);
        backdrop-filter: blur(10px);
        border-radius: 40px;
        padding: 10px 20px;
    }

    div[role="radiogroup"] label {
        color: white !important;
        font-weight: 600;
    }

    /* ===== MENU CARD ===== */
    div[data-testid="stVerticalBlock"]:has(img) {
        background: rgba(255,255,255,0.15);
        backdrop-filter: blur(8px);
        border-radius: 16px;
        padding: 16px;
        margin-bottom: 14px;
        border: 1px solid rgba(255,255,255,0.25);
    }

    .food-title {
        color: white;
        font-size: 1.6rem;
        font-weight: bold;
        margin: 0;
    }

    .food-sub {
        color: #FFD700;
        font-size: 1rem;
        margin: 0;
    }

    .food-price {
        color: #00FF7F;
        font-size: 1.5rem;
        font-weight: bold;
        margin-top: 8px;
    }

    img { border-radius: 15px; }

    /* ===== FLOAT CART ===== */
    .cart-wrapper {
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 99999;
    }

    .cart-wrapper button {
        background: rgba(0,0,0,0.85) !important;
        backdrop-filter: blur(10px);
        border-radius: 16px !important;
        box-shadow: 0 6px 20px rgba(0,0,0,0.5);
        padding: 14px 18px !important;
        color: white !important;
        font-size: 1rem;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

    # ---------- FLOAT CART ----------
    total_items = sum(i["quantity"] for i in st.session_state.cart.values())
    total_price = sum(i["quantity"] * i["price"] for i in st.session_state.cart.values())

    st.markdown('<div class="cart-wrapper">', unsafe_allow_html=True)

    if st.button(f"🛒 {total_items} รายการ | 💰 {total_price:,} ฿"):
        set_page("Cart")

    st.markdown('</div>', unsafe_allow_html=True)

    # ---------- TITLE ----------
    st.markdown(
        '<h1 style="text-align:center; color:white;">🍽️ MIDWINTER MENU</h1>',
        unsafe_allow_html=True
    )

    # ---------- CATEGORY ----------
    df = load_menu_data_from_db()
    category = st.radio("", CATEGORIES, horizontal=True, label_visibility="collapsed")
    items = df[df["category"] == category]

    # ---------- MENU ----------
    for _, row in items.iterrows():
        th, en = row["name"].split("/", 1) if "/" in row["name"] else (row["name"], "")
        name_main = th.strip() if st.session_state.language == "th" else en.strip()
        name_sub = en.strip() if st.session_state.language == "th" else th.strip()

        default_qty = st.session_state.cart.get(row["id"], {}).get("quantity", 0)

        with st.container():
            col1, col2, col3 = st.columns([1.3, 3, 1.2])

            with col1:
                st.image(row["image_url"], use_container_width=True)

            with col2:
                st.markdown(f'<p class="food-title">{name_main}</p>', unsafe_allow_html=True)
                if name_sub:
                    st.markdown(f'<p class="food-sub">{name_sub}</p>', unsafe_allow_html=True)
                st.markdown(f'<p class="food-price">{row["price"]} ฿</p>', unsafe_allow_html=True)

            with col3:
                st.markdown(
                    '<p style="color:white; text-align:center; font-weight:bold;">จำนวน</p>',
                    unsafe_allow_html=True
                )
                st.number_input(
                    "",
                    0, 20,
                    value=default_qty,
                    key=f"qty_{row['id']}",
                    on_change=update_cart,
                    args=(row["id"], row["name"], row["price"]),
                    label_visibility="collapsed"
                )
import streamlit as st
from database import load_menu_data_from_db

# ======================
# CART UPDATE
# ======================
def update_cart(row_id, row_name, row_price):
    qty = st.session_state[f"qty_{row_id}"]

    if qty > 0:
        st.session_state.cart[row_id] = {
            "name": row_name,
            "price": row_price,
            "quantity": qty
        }
    else:
        st.session_state.cart.pop(row_id, None)


# ======================
# MENU PAGE
# ======================
def show_menu_page(CATEGORIES, set_page):

    # ---------- INIT ----------
    if "cart" not in st.session_state:
        st.session_state.cart = {}

    if "language" not in st.session_state:
        st.session_state.language = "th"

    # ---------- CSS ----------
    st.markdown("""
    <style>
    h1 { text-shadow: 2px 2px 10px #000; }

    /* ===== CATEGORY ===== */
    div[data-testid="stRadio"] > div {
        background: rgba(200,200,200,0.25);
        backdrop-filter: blur(10px);
        border-radius: 40px;
        padding: 10px 20px;
    }

    div[role="radiogroup"] label {
        color: white !important;
        font-weight: 600;
    }

    /* ===== MENU CARD ===== */
    div[data-testid="stVerticalBlock"]:has(img) {
        background: rgba(255,255,255,0.15);
        backdrop-filter: blur(8px);
        border-radius: 16px;
        padding: 16px;
        margin-bottom: 14px;
        border: 1px solid rgba(255,255,255,0.25);
    }

    .food-title {
        color: white;
        font-size: 1.6rem;
        font-weight: bold;
        margin: 0;
    }

    .food-sub {
        color: #FFD700;
        font-size: 1rem;
        margin: 0;
    }

    .food-price {
        color: #00FF7F;
        font-size: 1.5rem;
        font-weight: bold;
        margin-top: 8px;
    }

    img { border-radius: 15px; }

    /* ===== FLOAT CART ===== */
    .cart-wrapper {
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 99999;
    }

    .cart-wrapper button {
        background: rgba(0,0,0,0.85) !important;
        backdrop-filter: blur(10px);
        border-radius: 16px !important;
        box-shadow: 0 6px 20px rgba(0,0,0,0.5);
        padding: 14px 18px !important;
        color: white !important;
        font-size: 1rem;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

    # ---------- FLOAT CART ----------
    total_items = sum(i["quantity"] for i in st.session_state.cart.values())
    total_price = sum(i["quantity"] * i["price"] for i in st.session_state.cart.values())

    st.markdown('<div class="cart-wrapper">', unsafe_allow_html=True)

    if st.button(f"🛒 {total_items} รายการ | 💰 {total_price:,} ฿"):
        set_page("Cart")

    st.markdown('</div>', unsafe_allow_html=True)

    # ---------- TITLE ----------
    st.markdown(
        '<h1 style="text-align:center; color:white;">🍽️ MIDWINTER MENU</h1>',
        unsafe_allow_html=True
    )

    # ---------- CATEGORY ----------
    df = load_menu_data_from_db()
    category = st.radio("", CATEGORIES, horizontal=True, label_visibility="collapsed")
    items = df[df["category"] == category]

    # ---------- MENU ----------
    for _, row in items.iterrows():
        th, en = row["name"].split("/", 1) if "/" in row["name"] else (row["name"], "")
        name_main = th.strip() if st.session_state.language == "th" else en.strip()
        name_sub = en.strip() if st.session_state.language == "th" else th.strip()

        default_qty = st.session_state.cart.get(row["id"], {}).get("quantity", 0)

        with st.container():
            col1, col2, col3 = st.columns([1.3, 3, 1.2])

            with col1:
                st.image(row["image_url"], use_container_width=True)

            with col2:
                st.markdown(f'<p class="food-title">{name_main}</p>', unsafe_allow_html=True)
                if name_sub:
                    st.markdown(f'<p class="food-sub">{name_sub}</p>', unsafe_allow_html=True)
                st.markdown(f'<p class="food-price">{row["price"]} ฿</p>', unsafe_allow_html=True)

            with col3:
                st.markdown(
                    '<p style="color:white; text-align:center; font-weight:bold;">จำนวน</p>',
                    unsafe_allow_html=True
                )
                st.number_input(
                    "",
                    0, 20,
                    value=default_qty,
                    key=f"qty_{row['id']}",
                    on_change=update_cart,
                    args=(row["id"], row["name"], row["price"]),
                    label_visibility="collapsed"
                )
