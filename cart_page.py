import streamlit as st
from translations import T
from database import place_order_to_db

def show_cart_page(set_page):
    st.markdown(f"## {T('title_cart')}")
    
    if not st.session_state.cart:
        st.info(T('cart_empty'))
        if st.button(T('back_to_menu')): set_page("Menu")
        return

    total = 0
    for item_id, details in list(st.session_state.cart.items()):
        with st.container(border=True):
            c1, c2 = st.columns([4, 1])
            subtotal = details['price'] * details['quantity']
            total += subtotal
            c1.markdown(f"**{details['name']}**")
            c1.write(f"{T('price_label')}: {details['price']} x {details['quantity']} = {subtotal} {T('baht')}")
            if c2.button("❌", key=f"del_{item_id}"):
                st.session_state.cart.pop(item_id)
                st.rerun()

    st.subheader(f"{T('total')} {total:,.0f} {T('baht')}")
    
    with st.form("checkout"):
        st.markdown(f"### {T('table_number')}")
        table = st.text_input(T('table_number'), label_visibility="collapsed")
        name = st.text_input(T('customer_name'))
        
        if st.form_submit_button(T('confirm_order'), width='stretch'):
            if table:
                place_order_to_db(table, name, st.session_state.cart)
                st.session_state.cart = {}
                st.success(T('order_success'))
                st.balloons()
            else:
                st.error(T('required_table'))
    
    if st.button(T('back_to_menu')): set_page("Menu")