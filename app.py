from flask import Flask, render_template, request, flash, redirect, url_for

# تهيئة تطبيق Flask
app = Flask(__name__)

# Secret Key ضروري لتشغيل الـ Flash Messages والـ Sessions
# في بيئة الإنتاج، استخدم مفتاحاً طويلاً ومعقداً
app.secret_key = 'tasswik_dz_secret_key_secure_123'

# ---------------------------------------------------------
# إعدادات وهيكلة المشروع (للنشر على PythonAnywhere)
# ---------------------------------------------------------
# ليعمل هذا الكود بشكل صحيح، يجب أن تكون هيكلة المجلدات كالتالي:
# /mysite (أو اسم مجلد المشروع)
#    |-- app.py
#    |-- templates/
#         |-- index.html  (ضع كود HTML هنا)
#    |-- static/
#         |-- css/ (اختياري إذا كنت تستخدم ملفات خارجية)
#         |-- js/
#         |-- images/
# ---------------------------------------------------------

@app.route('/')
def home():
    """
    الصفحة الرئيسية: تعرض ملف index.html
    """
    return render_template('index.html')

@app.route('/contact', methods=['POST'])
def contact():
    """
    معالجة نموذج التواصل
    """
    if request.method == 'POST':
        # استقبال البيانات من النموذج
        name = request.form.get('name')
        email = request.form.get('email')
        service = request.form.get('service')
        message = request.form.get('message')

        # التحقق من البيانات (Server-side Validation)
        if not name or not email or not message:
            flash('الرجاء ملء جميع الحقول المطلوبة', 'error')
            return redirect(url_for('home', _anchor='contact'))

        # هنا يمكنك إضافة كود لإرسال إيميل لك بالبيانات
        # أو حفظ البيانات في قاعدة بيانات
        
        # طباعة البيانات في الكونسول (لأغراض التجربة)
        print(f"New Lead: {name}, Email: {email}, Service: {service}")

        # رسالة نجاح تظهر للمستخدم
        flash('تم استلام رسالتك بنجاح! سنتواصل معك قريباً.', 'success')
        
        # إعادة التوجيه للصفحة الرئيسية مع التمرير لقسم التواصل
        return redirect(url_for('home', _anchor='contact'))

if __name__ == '__main__':
    # تشغيل التطبيق محلياً
    app.run(debug=True)