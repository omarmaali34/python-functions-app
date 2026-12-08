import math
import time
from functools import lru_cache
import streamlit as st

st.set_page_config(page_title="تطبيق دوال بايثون", layout="wide")

st.title("تطبيق دوال بايثون")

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