import streamlit as st
import pandas as pd
from supabase import create_client
import uuid
import os
import json

BUCKET_NAME = "menu_images"

@st.cache_resource
def init_connection():
    try:
        url = st.secrets["supabase"]["SUPABASE_URL"]
        key = st.secrets["supabase"]["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception as e:
        st.error(f"เชื่อมต่อฐานข้อมูลไม่สำเร็จ: {e}")
        st.stop()

supabase = init_connection()

# --- ฟังก์ชันสำหรับหน้า ADMIN (จัดการเมนูและรูปภาพ) ---

def upload_image_to_storage(uploaded_file):
    """อัปโหลดรูปภาพไปยัง Supabase Storage และคืนค่า URL"""
    try:
        file_extension = os.path.splitext(uploaded_file.name)[1]
        file_name = f"{uuid.uuid4()}{file_extension}"
        file_bytes = uploaded_file.getvalue()
        supabase.storage.from_(BUCKET_NAME).upload(file_name, file_bytes)
        return supabase.storage.from_(BUCKET_NAME).get_public_url(file_name)
    except Exception as e:
        st.error(f"อัปโหลดรูปไม่สำเร็จ: {e}")
        return None

def add_menu_item_to_db(name, price, category, image_url):
    """เพิ่มรายการเมนูใหม่ลง Table menu"""
    data = {'name': name, 'price': price, 'category': category, 'image_url': image_url}
    return supabase.from_('menu').insert(data).execute()

@st.cache_data(ttl=10)
def load_menu_data_from_db():
    """ดึงข้อมูลเมนูทั้งหมดมาแสดง"""
    res = supabase.from_('menu').select('*').order('id', desc=False).execute()
    return pd.DataFrame(res.data)

# --- ฟังก์ชันสำหรับหน้า SERVICE (จัดการออเดอร์) ---

def load_active_orders():
    """ดึงออเดอร์ที่สถานะเป็น New Order หรือ In Service"""
    res = supabase.from_('orders').select('*').in_('status', ['New Order', 'In Service']).order('created_at', desc=False).execute()
    return res.data

def update_order_status(order_id, new_status):
    """อัปเดตสถานะออเดอร์ (เช่น จาก New เป็น In Service)"""
    return supabase.from_('orders').update({'status': new_status}).eq('id', order_id).execute()

def delete_order_from_db(order_id):
    """ลบออเดอร์เมื่อเสร็จสิ้นงาน"""
    return supabase.from_('orders').delete().eq('id', order_id).execute()

# --- ฟังก์ชันสำหรับหน้า MENU (ลูกค้าสั่งอาหาร) ---

def place_order_to_db(table_number, customer_name, cart):
    """ส่งออเดอร์จากตะกร้าลง Table orders"""
    order_items = [{'name': v['name'], 'quantity': v['quantity'], 'price': v['price']} for v in cart.values()]
    data = {
        'table_number': table_number,
        'customer_name': customer_name,
        'items': json.dumps(order_items),
        'status': 'New Order'
    }
    return supabase.from_('orders').insert(data).execute()
def update_menu_item_in_db(item_id, name, price, category, image_url):
    """แก้ไขข้อมูลเมนูเดิมใน Table menu"""
    try:
        data = {
            'name': name, 
            'price': price, 
            'category': category, 
            'image_url': image_url
        }
        return supabase.from_('menu').update(data).eq('id', item_id).execute()
    except Exception as e:
        st.error(f"แก้ไขข้อมูลไม่สำเร็จ: {e}")
        return None

def delete_menu_item_from_db(item_id):
    """ลบรายการเมนูออกจาก Table menu"""
    try:
        return supabase.from_('menu').delete().eq('id', item_id).execute()
    except Exception as e:
        st.error(f"ลบเมนูไม่สำเร็จ: {e}")
        return None