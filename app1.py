import streamlit as st
import base64
from menu_page import show_menu_page
from cart_page import show_cart_page
from admin_page import show_admin_page
from service_page import show_service_page

# ปรับ Layout เป็น centered เพื่อให้การ์ดเมนูดูเป็นระเบียบในมือถือ
st.set_page_config(layout="centered", page_title="Midwinter Menu")

def get_base64(file_path):
    try:
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except: return ""

img_b64 = get_base64("MWT1.jpg")

# --- CSS หลัก (Background & Common UI) ---
st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{img_b64}");
        background-size: cover !important;
        background-position: center !important;
        background-attachment: fixed !important;
    }}
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(0, 0, 0, 0.65); 
        z-index: -1;
    }}

    /* จัดการ Mobile Responsive */
    @media only screen and (max-width: 768px) {{
        [data-testid="column"] {{
            width: 100% !important;
            flex: none !important;
            display: block !important;
            margin-bottom: 10px !important;
        }}
        .main .block-container {{
            padding: 10px 15px !important;
        }}
    }}

    /* สไตล์ฟอนต์ทั่วไป */
    [data-testid="stMain"] .stMarkdown p, h1, h2, h3, label {{
        color: white !important;
        text-shadow: 2px 2px 4px #000 !important;
    }}
    </style>
""", unsafe_allow_html=True)

# --- 1. Session State Initialization ---
if 'page' not in st.session_state: st.session_state.page = "Menu"
if 'cart' not in st.session_state: st.session_state.cart = {}
if 'language' not in st.session_state: st.session_state.language = "th"
if 'authenticated' not in st.session_state: st.session_state.authenticated = False
if 'user_role' not in st.session_state: st.session_state.user_role = None

CATEGORIES = ["อาหาร/Food", "เครื่องดื่ม/Drink", "ขนมหวาน/Dessrets", "พิซซ่า/Pizza"]

# --- 2. Sidebar & Authentication Logic ---
with st.sidebar:
    if img_b64: st.image("MWTLogo.jpg", width=150)
    
    
    
    st.divider()

    # ระบบ Login / Logout
    if not st.session_state.authenticated:
        st.subheader("🔑 Staff Login")
        u = st.text_input("Username", key="login_u")
        p = st.text_input("Password", type="password", key="login_p")
        
        if st.button("Login"):
            if u == "service" and p == "service123":
                st.session_state.authenticated = True
                st.session_state.user_role = "service"
                st.session_state.page = "Service"
                st.rerun()
            elif u == "admin" and p == "admin123":
                st.session_state.authenticated = True
                st.session_state.user_role = "admin"
                st.session_state.page = "Admin"
                st.rerun()
            else:
                st.error("ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")
    else:
        st.success(f"Logged in as: {st.session_state.user_role.upper()}")
        if st.button("🚪 Logout"):
            st.session_state.authenticated = False
            st.session_state.user_role = None
            st.session_state.page = "Menu"
            st.rerun()

    st.divider()
    
    # ปุ่มกลับหน้าหลัก (แสดงตลอด)
    if st.button("🍽️ กลับไปหน้าเมนูอาหาร"): 
        st.session_state.page = "Menu"
        st.rerun()

# --- 3. Navigation Functions ---
def set_page(p):
    st.session_state.page = p
    st.rerun()

# --- 4. Page Rendering Logic ---
if st.session_state.page == "Service" and st.session_state.user_role == "service":
    show_service_page()
elif st.session_state.page == "Admin" and st.session_state.user_role == "admin":
    show_admin_page(CATEGORIES)
elif st.session_state.page == "Cart":
    show_cart_page(set_page)
else:
    # หน้า Default คือหน้า Menu
    show_menu_page(CATEGORIES, set_page)
