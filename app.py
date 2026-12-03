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
from functools import lru_cache
import time


# 1. دالة متغيرة المعاملات (*args و **kwargs) لحساب فاتورة بخصم وضريبة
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


# 2. دالة عودية (Recursion) مع ذاكرة (lru_cache) لحساب فيبوناتشي بسرعة
@lru_cache(maxsize=None)
def fast_fibonacci(n):
    if n < 0:
        raise ValueError("الرقم يجب أن يكون أكبر من أو يساوي 0")
    if n in (0, 1):
        return n
    return fast_fibonacci(n - 1) + fast_fibonacci(n - 2)


# 3. Closure: دالة تولّد دوال خصم مخصصة بنسبة ثابتة
def make_discount_fn(percent):
    def apply(amount):
        return round(amount * (1 - percent / 100), 2)
    return apply


# 4. Higher-Order Function: تمرير دالة كمعامل لتطبيق فلترة وتحويل على قائمة
def transform_and_filter(items, predicate_fn, transform_fn):
    return [transform_fn(x) for x in items if predicate_fn(x)]


# 5. Decorator: قياس زمن تنفيذ أي دالة بالمللي ثانية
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


# --- أمثلة تشغيل جاهزة للتجربة ---
print("Invoice:", calculate_invoice(150, 250, 100, tax_rate=0.14, discount=0.10, shipping=25))
print("Fibonacci(35):", fast_fibonacci(35))

discount_15 = make_discount_fn(15)
print("Discount 15% on 400:", discount_15(400))

filtered_even_squared = transform_and_filter(
    [1, 2, 3, 4, 5, 6],
    lambda x: x % 2 == 0,
    lambda x: x ** 2,
)
print("Even squared:", filtered_even_squared)

total_sq, elapsed = slow_sum_squares(100000)
print(f"Sum of squares: {total_sq} | Time: {elapsed} ms")
import time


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


total_sq, elapsed = slow_sum_squares(100000)
print(f"Sum of squares: {total_sq} | Time: {elapsed} ms")