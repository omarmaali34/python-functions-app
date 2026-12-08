import math
import time
from functools import lru_cache
import streamlit as st

st.set_page_config(page_title="مشروع جامعي - BUC | تطبيق دوال بايثون", layout="wide")


def run_splash_screen():
    placeholder = st.empty()
    steps = [
        (15, "جاري الاتصال بخادم BUC..."),
        (40, "جاري تحميل واجهة المشروع الجامعي..."),
        (70, "جاري تجهيز دوال بايثون والرسوم البيانية..."),
        (95, "جاري تهيئة المتجر وحاسبة الخصومات..."),
        (100, "اكتمل التحميل — جاري الدخول..."),
    ]

    with placeholder.container():
        st.markdown("<br><br>", unsafe_allow_html=True)
        _, center, _ = st.columns([1, 2.2, 1])
        with center:
            st.caption("جامعة بدر في القاهرة (BUC) • كلية الهندسة والتكنولوجيا")
            st.markdown("## تطبيق دوال بايثون — مشروع جامعي")
            st.markdown("### مرحباً بك، جاري تحضير بيئة العمل...")
            progress_bar = st.progress(0)
            status_text = st.empty()

            for percent, msg in steps:
                progress_bar.progress(percent)
                status_text.write(msg)
                time.sleep(0.45)

            time.sleep(0.35)

    placeholder.empty()


# تشغيل شاشة التحميل مرة واحدة عند بدء الجلسة أو التحديث
if "boot_done" not in st.session_state:
    run_splash_screen()
    st.session_state.boot_done = True

st.caption("جامعة بدر في القاهرة (BUC) • كلية الهندسة والتكنولوجيا • مشروع مادة البرمجة ببايثون")
st.title("تطبيق دوال بايثون — مشروع جامعي (BUC)")
st.markdown("---")

# 1. حساب إجمالي الطلب مع رسوم التوصيل
st.header("1. إجمالي الطلب")
price = st.number_input("سعر المنتج", value=200.0, step=10.0)
fee = st.number_input("رسوم التوصيل (الافتراضي 30)", value=30.0, step=5.0)

if st.button("احسب الإجمالي"):
    st.success(f"الإجمالي: {price + fee}")

st.divider()

# 2. حساب الخصم (20%)
st.header("2. حساب الخصم")
disc_price = st.number_input("السعر قبل الخصم (20%)", value=100.0, step=10.0)

if st.button("احسب الخصم"):
    st.info(f"السعر بعد الخصم: {disc_price * 0.8}")

st.divider()

# 3. فحص العدد الأولي
st.header("3. فحص العدد الأولي")

def is_prime(n):
    n = int(n)
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

num_check = st.number_input("رقم لفحص هل هو أولي", value=29, step=1)

if st.button("فحص العدد الأولي"):
    st.write("هل هو عدد أولي؟", is_prime(num_check))

st.divider()

# 4. حساب المتوسط وخط الأنابيب
st.header("4. المتوسط وخط الأنابيب")
avg_input = st.text_input("أرقام لحساب المتوسط (افصل بينهم بفاصلة)", value="1, 2, 3, 4, 5")

if st.button("احسب المتوسط"):
    nums = [float(x.strip()) for x in avg_input.split(",") if x.strip()]
    avg_val = sum(nums) / len(nums) if nums else 0
    st.success(f"المتوسط: {avg_val}")

pipe_num = st.number_input("رقم لخط الأنابيب (×2 ثم +5)", value=4, step=1)

if st.button("شغّل خط الأنابيب"):
    step1 = pipe_num * 2
    step2 = step1 + 5
    st.write(f"الخطوة الأولى (×2): {step1} | النتيجة النهائية (+5): {step2}")

st.divider()

# 5. الأعداد الأولية في نطاق مع حد
st.header("5. الأعداد الأولية في نطاق")
start_n = st.number_input("بداية النطاق", value=10, step=1)
end_n = st.number_input("نهاية النطاق", value=100, step=1)
limit_n = st.number_input("الحد الأقصى للأعداد الأولية", value=5, min_value=0, step=1)

if st.button("هات الأعداد الأولية في النطاق"):
    primes_in_range = [x for x in range(int(start_n), int(end_n) + 1) if is_prime(x)]
    st.write("كل الأعداد الأولية في النطاق:", primes_in_range)
    st.success(f"أول {int(limit_n)} أعداد أولية: {primes_in_range[:int(limit_n)]}")

st.divider()

# 6. رسم الدوال الرياضية (x^2, x^3, sqrt(x), ...)
st.header("6. رسم الدوال الرياضية")

def evaluate_math_function(func_name, x_min, x_max, points=200):
    step = (x_max - x_min) / points
    data = {}
    for i in range(points + 1):
        x = round(x_min + i * step, 3)
        if func_name == "تربيعية: f(x) = x²":
            data[x] = x ** 2
        elif func_name == "تكعيبية: f(x) = x³":
            data[x] = x ** 3
        elif func_name == "جذر تربيعي: f(x) = √x":
            if x >= 0:
                data[x] = math.sqrt(x)
        elif func_name == "خطية: f(x) = 2x + 1":
            data[x] = 2 * x + 1
        elif func_name == "جيبية: f(x) = sin(x)":
            data[x] = math.sin(x)
    return data

selected_func = st.selectbox(
    "اختر الدالة لرسمها",
    [
        "تربيعية: f(x) = x²",
        "تكعيبية: f(x) = x³",
        "جذر تربيعي: f(x) = √x",
        "خطية: f(x) = 2x + 1",
        "جيبية: f(x) = sin(x)",
    ],
)

col1, col2 = st.columns(2)
with col1:
    x_start = st.number_input("من x =", value=-10.0, step=1.0)
with col2:
    x_end = st.number_input("إلى x =", value=10.0, step=1.0)

if x_start >= x_end:
    st.warning("خلي قيمة البداية أصغر من قيمة النهاية عشان الدالة تترسم.")
elif selected_func == "جذر تربيعي: f(x) = √x" and x_end < 0:
    st.warning("الجذر التربيعي بيشتغل للأرقام الموجبة فقط، خلي النهاية أكبر من أو تساوي 0.")
else:
    chart_data = evaluate_math_function(selected_func, x_start, x_end)
    st.line_chart(chart_data)

st.divider()

# 7. متجر المنتجات والخصومات وتوصيل المحافظات
st.header("7. متجر المنتجات والخصومات والتوصيل")

PRODUCTS = {
    "سماعة لاسلكية": 850.0,
    "كيبورد ميكانيكي": 1450.0,
    "ماوس قيمنق": 650.0,
    "حامل لابتوب": 400.0,
    "باور بانك 20000mAh": 1100.0,
}

GOVERNORATES = {
    "القاهرة": 40.0,
    "الجيزة": 45.0,
    "الشرقية": 60.0,
    "الإسكندرية": 70.0,
    "الدقهلية": 75.0,
    "محافظات أخرى": 90.0,
}

DISCOUNTS = {
    "بدون خصم (0%)": 0.0,
    "عرض الترحيب (10%)": 0.10,
    "خصم الطالب (15%)": 0.15,
    "عرض نهاية الأسبوع (25%)": 0.25,
}

def calc_subtotal(unit_price, qty):
    return unit_price * qty

def apply_promo_discount(amount, discount_rate):
    discount_value = amount * discount_rate
    return amount - discount_value, discount_value

def checkout_pipeline(unit_price, qty, discount_rate, shipping_fee):
    subtotal = calc_subtotal(unit_price, qty)
    after_discount, discount_value = apply_promo_discount(subtotal, discount_rate)
    final_total = after_discount + shipping_fee
    return {
        "subtotal": round(subtotal, 2),
        "discount_value": round(discount_value, 2),
        "after_discount": round(after_discount, 2),
        "shipping_fee": round(shipping_fee, 2),
        "final_total": round(final_total, 2),
    }

c1, c2 = st.columns(2)
with c1:
    chosen_product = st.selectbox("اختر المنتج", list(PRODUCTS.keys()))
    qty = st.number_input("الكمية", value=1, min_value=1, step=1)
with c2:
    chosen_gov = st.selectbox("اختر المحافظة", list(GOVERNORATES.keys()))
    chosen_discount = st.selectbox("اختر الخصم المتاح", list(DISCOUNTS.keys()))

unit_price = PRODUCTS[chosen_product]
shipping_fee = GOVERNORATES[chosen_gov]
discount_rate = DISCOUNTS[chosen_discount]

st.caption(f"سعر الوحدة: {unit_price} | توصيل {chosen_gov}: {shipping_fee}")

if st.button("إتمام الحساب"):
    summary = checkout_pipeline(unit_price, qty, discount_rate, shipping_fee)
    st.write(f"إجمالي المنتجات قبل الخصم: **{summary['subtotal']}**")
    st.write(f"قيمة الخصم: **-{summary['discount_value']}** (السعر بعد الخصم: **{summary['after_discount']}**)")
    st.write(f"مصاريف التوصيل ({chosen_gov}): **+{summary['shipping_fee']}**")
    st.success(f"الإجمالي النهائي المطلوب: {summary['final_total']}")

# --- دوال إضافية متقدمة في الكود ---
def calculate_invoice(*items, tax_rate=0.14, discount=0.0, **extras):
    subtotal = sum(items)
    after_discount = subtotal * (1 - discount)
    tax_amount = after_discount * tax_rate
    extras_total = sum(extras.values())
    grand_total = after_discount + tax_amount + extras_total
    return {
        "subtotal": round(subtotal, 2),
        "after_discount": round(after_discount, 2),
        "tax_amount": round(tax_amount, 2),
        "extras_total": round(extras_total, 2),
        "grand_total": round(grand_total, 2),
    }

@lru_cache(maxsize=None)
def fast_fibonacci(n):
    if n < 0:
        raise ValueError("الرقم يجب أن يكون أكبر من أو يساوي 0")
    if n in (0, 1):
        return n
    return fast_fibonacci(n - 1) + fast_fibonacci(n - 2)

def make_discount_fn(percent):
    def apply(amount):
        return round(amount * (1 - percent / 100), 2)
    return apply

def transform_and_filter(items, predicate_fn, transform_fn):
    return [transform_fn(x) for x in items if predicate_fn(x)]

def measure_time(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        return result, round(elapsed_ms, 4)
    return wrapper

@measure_time
def slow_sum_squares(limit):
    return sum(i * i for i in range(limit))