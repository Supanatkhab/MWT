import streamlit as st
import json
import pandas as pd
from database import (
    load_menu_data_from_db, 
    upload_image_to_storage, 
    add_menu_item_to_db, 
    delete_menu_item_from_db, 
    update_menu_item_in_db
)

def show_admin_page(CATEGORIES):
    st.markdown('<h2 style="color:white;">⚙️ ระบบจัดการหลังบ้าน (Admin)</h2>', unsafe_allow_html=True)

    if "edit_item" not in st.session_state:
        st.session_state.edit_item = None

    # ==========================================
    # --- ส่วนที่ 1: เพิ่มเมนูผ่านไฟล์ JSON (Batch Import) ---
    # ==========================================
    with st.expander("📂 นำเข้าข้อมูลผ่านไฟล์ JSON (เพิ่มทีละหลายรายการ)"):
        st.write("รูปแบบไฟล์: `[{ 'name': '...', 'price': 0, 'category': '...', 'image_url': '...' }]`")
        uploaded_json = st.file_uploader("เลือกไฟล์ JSON", type=['json'], key="json_uploader")
        
        if uploaded_json:
            try:
                data = json.load(uploaded_json)
                df_preview = pd.DataFrame(data)
                st.write("🔍 ตรวจสอบข้อมูลก่อนบันทึก:")
                st.dataframe(df_preview, use_container_width=True)
                
                if st.button("✅ ยืนยันเพิ่มข้อมูลทั้งหมด", type="primary"):
                    for item in data:
                        # ตรวจสอบว่ามีคีย์ครบไหมก่อนเพิ่ม
                        add_menu_item_to_db(
                            item.get('name', 'ไม่ระบุชื่อ'),
                            item.get('price', 0),
                            item.get('category', CATEGORIES[0]),
                            item.get('image_url', '')
                        )
                    st.success(f"🎉 เพิ่มเมนูสำเร็จ {len(data)} รายการ!")
                    st.cache_data.clear()
                    st.rerun()
            except Exception as e:
                st.error(f"❌ ไฟล์ JSON รูปแบบไม่ถูกต้อง: {e}")

    st.divider()

    # ==========================================
    # --- ส่วนที่ 2: ฟอร์ม (เพิ่ม/แก้ไข แบบปกติ) ---
    # ==========================================
    mode_label = "📝 แก้ไขเมนู" if st.session_state.edit_item else "➕ เพิ่มเมนูใหม่"
    
    with st.form("admin_form", clear_on_submit=True):
        st.subheader(mode_label)
        
        default_name = st.session_state.edit_item['name'] if st.session_state.edit_item else ""
        default_price = int(st.session_state.edit_item['price']) if st.session_state.edit_item else 0
        default_cat = st.session_state.edit_item['category'] if st.session_state.edit_item else CATEGORIES[0]

        name = st.text_input("ชื่ออาหาร (ไทย/English)", value=default_name)
        price = st.number_input("ราคา (บาท)", min_value=0, value=default_price)
        category = st.selectbox("หมวดหมู่", CATEGORIES, index=CATEGORIES.index(default_cat) if default_cat in CATEGORIES else 0)
        file = st.file_uploader("รูปภาพอาหาร (ปล่อยว่างได้หากไม่เปลี่ยนรูป)", type=['jpg', 'jpeg', 'png'])
        
        col_sub1, col_sub2 = st.columns(2)
        with col_sub1:
            if st.form_submit_button("💾 บันทึกข้อมูล"):
                if name and (file or st.session_state.edit_item):
                    img_url = upload_image_to_storage(file) if file else (st.session_state.edit_item['image_url'] if st.session_state.edit_item else "")
                    
                    if st.session_state.edit_item:
                        update_menu_item_in_db(st.session_state.edit_item['id'], name, price, category, img_url)
                        st.session_state.edit_item = None
                    else:
                        add_menu_item_to_db(name, price, category, img_url)
                    
                    st.cache_data.clear()
                    st.rerun()
                else:
                    st.error("กรุณากรอกชื่อและเลือกรูปภาพ")
        
        with col_sub2:
            if st.session_state.edit_item:
                if st.form_submit_button("❌ ยกเลิกการแก้ไข"):
                    st.session_state.edit_item = None
                    st.rerun()

    st.divider()

    # ==========================================
    # --- ส่วนที่ 3: ตารางรายการ (ลบ/แก้ไข) ---
    # ==========================================
    st.subheader("📋 รายการเมนูทั้งหมด")
    df = load_menu_data_from_db()

    if not df.empty:
        for index, row in df.iterrows():
            with st.container():
                st.markdown("""<style> [data-testid="stVerticalBlock"] > div:has(div.admin-card) { background: rgba(255,255,255,0.1); padding:15px; border-radius:10px; margin-bottom:10px; } </style>""", unsafe_allow_html=True)
                st.markdown('<div class="admin-card"></div>', unsafe_allow_html=True)
                
                c1, c2, c3 = st.columns([1, 2, 1])
                with c1:
                    st.image(row['image_url'], width=100)
                with c2:
                    st.markdown(f"**{row['name']}**")
                    st.caption(f"ราคา: {row['price']} ฿ | หมวดหมู่: {row['category']}")
                with c3:
                    if st.button("📝 แก้ไข", key=f"edit_btn_{row['id']}"):
                        st.session_state.edit_item = row.to_dict()
                        st.rerun()
                    if st.button("🗑️ ลบ", key=f"del_btn_{row['id']}"):
                        delete_menu_item_from_db(row['id'])
                        st.cache_data.clear()
                        st.rerun()
    else:
        st.info("ยังไม่มีข้อมูลเมนูในฐานข้อมูล")