import streamlit as st

TRANSLATIONS = {
    "price_label": {'th': "ราคา", 'en': "Price"},
    "qty_label": {'th': "จำนวน", 'en': "Qty"},
    "empty": {'th': "ว่างเปล่า", 'en': "empty"},
    "total_label": {'th': "ยอดรวม", 'en': "Total"},
    "baht": {'th': "฿", 'en': "THB"},
    'title_menu': {'th': "🍽️ เมนูอาหาร", 'en': "🍽️ Food Menu"},
    'subtitle_restaurant': {'th': "ร้าน Midwinter Khaoyai", 'en': "Midwinter Khaoyai Restaurant"},
    'title_cart': {'th': "🛒 สรุปรายการสั่งซื้อ", 'en': "🛒 Shopping Cart Summary"},
    'cart_empty': {'th': "ตะกร้าสินค้าว่างเปล่า! 🧐", 'en': "Your shopping cart is empty! 🧐"},
    'back_to_menu': {'th': "<< กลับไปหน้าเมนู", 'en': "<< Back to Menu"},
    'items_ordered': {'th': "รายการที่สั่งซื้อ", 'en': "Items Ordered"},
    'total': {'th': "รวมทั้งสิ้น:", 'en': "Total:"},
    'table_number': {'th': "หมายเลขโต๊ะ 🔢", 'en': "Table Number 🔢"},
    'customer_name': {'th': "ชื่อลูกค้า 👤", 'en': "Customer Name 👤"},
    'confirm_order': {'th': "✅ ยืนยันการสั่งซื้อ", 'en': "✅ Confirm Order"},
    'order_success': {'th': "🎉 สั่งซื้อสำเร็จ!", 'en': "🎉 Order Placed!"},
    'required_table': {'th': "กรุณากรอกหมายเลขโต๊ะ", 'en': "Please enter table number."},
    'cart_button': {'th': "🛒 ตะกร้าสินค้า", 'en': "🛒 Shopping Cart"},
}

def T(key):
    lang = st.session_state.get('language', 'th')
    return TRANSLATIONS.get(key, {}).get(lang, key)