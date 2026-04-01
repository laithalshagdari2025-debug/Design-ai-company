# ============================================
# ملف: app.py
# الوصف: السيرفر الرئيسي لتطبيق التصميم
# ============================================

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
from datetime import datetime

# إعداد التطبيق
app = Flask(__name__)
CORS(app)

# التأكد من وجود المجلدات الضرورية
for folder in ['static/images', 'templates', 'database', 'logs']:
    if not os.path.exists(folder):
        os.makedirs(folder)

print("🚀 تم تهيئة السيرفر بنجاح!")

# ============================================
# الصفحة الرئيسية
# ============================================

@app.route('/')
def home():
    return render_template('index.html')

# ============================================
# API تسجيل عميل جديد
# ============================================

@app.route('/api/register_client', methods=['POST'])
def register_client():
    try:
        data = request.json
        name = data.get('name', 'عميل')
        phone = data.get('phone', '0000000000')
        
        # حفظ بيانات العميل في ملف بسيط (للتبسيط)
        client_data = {
            'id': datetime.now().strftime('%Y%m%d%H%M%S'),
            'name': name,
            'phone': phone,
            'created_at': datetime.now().isoformat()
        }
        
        # حفظ في ملف JSON
        with open('database/clients.json', 'a', encoding='utf-8') as f:
            f.write(json.dumps(client_data, ensure_ascii=False) + '\n')
        
        return jsonify({
            'success': True,
            'client_id': client_data['id'],
            'message': 'تم التسجيل بنجاح'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============================================
# API طلب تصميم جديد
# ============================================

@app.route('/api/create_order', methods=['POST'])
def create_order():
    try:
        data = request.json
        client_id = data.get('client_id')
        description = data.get('description')
        request_type = data.get('request_type', 'general')
        
        # حفظ الطلب
        order_data = {
            'id': datetime.now().strftime('%Y%m%d%H%M%S'),
            'client_id': client_id,
            'type': request_type,
            'description': description,
            'status': 'received',
            'created_at': datetime.now().isoformat()
        }
        
        with open('database/orders.json', 'a', encoding='utf-8') as f:
            f.write(json.dumps(order_data, ensure_ascii=False) + '\n')
        
        return jsonify({
            'success': True,
            'order_id': order_data['id'],
            'message': 'تم استلام طلبك وسنتواصل معك قريباً'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============================================
# API حالة النظام
# ============================================

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify({
        'success': True,
        'status': 'online',
        'message': 'النظام يعمل بشكل طبيعي'
    })

# ============================================
# تشغيل السيرفر
# ============================================

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🏢 شركة التصميم بالذكاء الاصطناعي")
    print("="*50)
    print("🌐 العنوان: http://127.0.0.1:5000")
    print("="*50)
    print("\n🚀 جاري تشغيل السيرفر...\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
