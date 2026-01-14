import streamlit as st
import pandas as pd
import json
from database import load_active_orders, update_order_status, delete_order_from_db
from streamlit_autorefresh import st_autorefresh
from datetime import timedelta

def show_service_page():
    # อัปเดตหน้าจออัตโนมัติทุก 5 วินาที
    st_autorefresh(interval=5000, key="service_refresh_key")
    
    # --- CSS สำหรับ Mobile & Tab Styling ---
    st.markdown("""
        <style>
        /* ปรับแต่งหน้าตาของ Tabs ให้ใหญ่และกดง่าย */
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
            justify-content: center;
        }
        .stTabs [data-baseweb="tab"] {
            height: 60px;
            background-color: rgba(255, 255, 255, 0.05);
            border-radius: 10px 10px 0px 0px;
            padding: 0px 30px;
            font-size: 1.2rem;
        }
        .stTabs [aria-selected="true"] {
            background-color: rgba(255, 255, 255, 0.2) !important;
            border-bottom: 3px solid #00FF7F !important;
        }

        /* ปุ่มกดขนาดใหญ่สำหรับมือถือ */
        .stButton > button {
            width: 100% !important;
            height: 60px !important;
            font-size: 1.2rem !important;
            border-radius: 15px !important;
            margin-top: 5px !important;
        }

        /* การ์ดออเดอร์เน้นความชัดเจน */
        .order-card-service {
            background-color: rgba(0, 0, 0, 0.8) !important;
            border: 1px solid rgba(255, 255, 255, 0.2) !important;
            padding: 20px !important;
            border-radius: 20px !important;
            margin-bottom: 15px !important;
        }
        
        .cust-name { color: #00FF00; font-weight: bold; font-size: 1.3rem; }
        .item-text { font-size: 1.1rem; color: white; margin-bottom: 8px; }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("<h2 style='text-align: center; color: white;'>📋 ระบบจัดการออเดอร์</h2>", unsafe_allow_html=True)

    orders = load_active_orders()
    df_orders = pd.DataFrame(orders) if orders else pd.DataFrame()

    # --- สร้าง 2 Tabs ---
    tab1, tab2 = st.tabs(["🔔 ออเดอร์ใหม่", "⏳ กำลังบริการ"])

    def format_item_name(full_name):
        if "/" in full_name:
            th, en = full_name.split("/", 1)
            return f"<b>{th.strip()}</b> <small style='color:#BBB;'>({en.strip()})</small>"
        return f"<b>{full_name}</b>"

    # ฟังก์ชันสำหรับแสดงเนื้อหาในการ์ด
    def render_order_list(status_type, btn_label, next_status):
        if df_orders.empty:
            st.info("ไม่มีรายการออเดอร์")
            return

        filtered = df_orders[df_orders['status'] == status_type]
        if filtered.empty:
            st.write("<p style='text-align:center; padding:20px; color:gray;'>ไม่มีออเดอร์ในส่วนนี้</p>", unsafe_allow_html=True)
            return

        for _, order in filtered.iterrows():
            time_th = pd.to_datetime(order['created_at']) + timedelta(hours=7)
            items_json = json.loads(order['items'])
            cust_name = order.get('customer_name', 'ไม่ระบุชื่อ')
            
            items_html = "".join([f"<div class='item-text'>• {format_item_name(item['name'])} <b style='color:#00FF7F;'>x{item['quantity']}</b></div>" for item in items_json])

            st.markdown(f"""
                <div class="order-card-service">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.5rem; color:#FFD700; font-weight:bold;">โต๊ะ: {order['table_number']}</span>
                        <span style="color:#888;">{time_th.strftime('%H:%M')}</span>
                    </div>
                    <div class="cust-name">👤 {cust_name}</div>
                    <hr style="border:0.1px solid #333; margin:15px 0;">
                    {items_html}
                </div>
            """, unsafe_allow_html=True)

            # ปุ่มจัดการสถานะ
            if btn_label == "✅ เสร็จสิ้น":
                if st.button(btn_label, key=f"done_{order['id']}", type="primary"):
                    delete_order_from_db(order['id'])
                    st.rerun()
            else:
                if st.button(btn_label, key=f"rec_{order['id']}"):
                    update_order_status(order['id'], next_status)
                    st.rerun()

    # --- เนื้อหาในแต่ละ Tab ---
    with tab1:
        render_order_list('New Order', "▶️ รับออเดอร์", 'In Service')

    with tab2:
        render_order_list('In Service', "✅ เสร็จสิ้น", 'Delete')