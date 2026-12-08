import math
import random
import re
import string
import time
from functools import lru_cache
import streamlit as st

st.set_page_config(page_title="مشروع جامعي - BUC | تطبيق دوال بايثون", layout="wide")


def apply_theme(theme_mode):
    if theme_mode == "Dark Mode":
        bg_color = "#0e1117"
        secondary_bg = "#161b22"
        text_color = "#f0f6fc"
        border_color = "#30363d"
        input_bg = "#1f242d"
        css = f"""
        <style>
            .stApp {{
                background-color: {bg_color};
                color: {text_color};
            }}
            [data-testid="stHeader"] {{
                background-color: {bg_color};
            }}
            .stMarkdown, .stText, p, span, label, h1, h2, h3, h4, .stCaption {{
                color: {text_color} !important;
            }}
            div[data-baseweb="input"] > div,
            div[data-baseweb="select"] > div,
            .stNumberInput input,
            .stTextInput input {{
                background-color: {input_bg} !important;
                color: {text_color} !important;
                border-color: {border_color} !important;
            }}
            .stButton > button {{
                background-color: {secondary_bg};
                color: {text_color};
                border: 1px solid {border_color};
            }}
            .stButton > button:hover {{
                border-color: #58a6ff;
                color: #58a6ff;
            }}
            hr {{
                border-color: {border_color} !important;
            }}
        </style>
        """
        st.markdown(css, unsafe_allow_html=True)
    elif theme_mode == "Light Mode":
        bg_color = "#ffffff"
        secondary_bg = "#f4f6f9"
        text_color = "#111827"
        border_color = "#d1d5db"
        input_bg = "#ffffff"
        css = f"""
        <style>
            .stApp {{
                background-color: {bg_color};
                color: {text_color};
            }}
            [data-testid="stHeader"] {{
                background-color: {bg_color};
            }}
            .stMarkdown, .stText, p, span, label, h1, h2, h3, h4, .stCaption {{
                color: {text_color} !important;
            }}
            div[data-baseweb="input"] > div,
            div[data-baseweb="select"] > div,
            .stNumberInput input,
            .stTextInput input {{
                background-color: {input_bg} !important;
                color: {text_color} !important;
                border-color: {border_color} !important;
            }}
            .stButton > button {{
                background-color: {secondary_bg};
                color: {text_color};
                border: 1px solid {border_color};
            }}
            .stButton > button:hover {{
                border-color: #2563eb;
                color: #2563eb;
            }}
            hr {{
                border-color: {border_color} !important;
            }}
        </style>
        """
        st.markdown(css, unsafe_allow_html=True)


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


if "boot_done" not in st.session_state:
    run_splash_screen()
    st.session_state.boot_done = True

st.caption("جامعة بدر في القاهرة (BUC) • كلية الهندسة والتكنولوجيا • مشروع مادة البرمجة ببايثون")
st.title("تطبيق دوال بايثون — مشروع جامعي (BUC)")

theme_choice = st.radio(
    "اختر مظهر الموقع (Theme):",
    ["تلقائي (Default)", "Dark Mode", "Light Mode"],
    horizontal=True,
    key="theme_selector",
)
apply_theme(theme_choice)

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

st.divider()

# 8. دوال الحدوديات والجذور والأقواس و ln والزوايا
st.header("8. دوال الحدوديات والجذور والأقواس و ln والزوايا")


def polynomial_quadratic(a, b, c, x):
    return round(a * (x ** 2) + b * x + c, 4)


def nth_root(value, n):
    n = int(n)
    if n == 0:
        raise ValueError("رتبة الجذر لا يمكن أن تساوي صفر")
    if value < 0 and n % 2 == 0:
        raise ValueError("لا يوجد جذر زوجي حقيقي لعدد سالب")
    if value < 0:
        return round(-((-value) ** (1 / n)), 4)
    return round(value ** (1 / n), 4)


def eval_expression(expr):
    cleaned = expr.replace("^", "**").strip()
    if not cleaned:
        raise ValueError("اكتب تعبيراً رياضياً")
    if not re.fullmatch(r"[0-9+\-*/().\s*]+", cleaned):
        raise ValueError("مسموح فقط بالأرقام والأقواس والعمليات (+ - * / **)")
    return round(float(eval(cleaned, {"__builtins__": {}}, {})), 4)


def natural_ln(x):
    if x <= 0:
        raise ValueError("اللوغاريتم الطبيعي ln(x) معرف للأرقام الأكبر من 0 فقط")
    return round(math.log(x), 4)


def trig_from_angle(angle, unit="degrees"):
    rad = math.radians(angle) if unit == "degrees" else angle
    sin_val = round(math.sin(rad), 4)
    cos_val = round(math.cos(rad), 4)
    if abs(math.cos(rad)) < 1e-12:
        tan_val = "غير معرف (∞)"
    else:
        tan_val = round(math.tan(rad), 4)
    return sin_val, cos_val, tan_val


tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "حدودية ax²+bx+c",
    "الجذور (ⁿ√x)",
    "الأقواس (...)",
    "ln(x)",
    "الزوايا (sin/cos/tan)",
])

with tab1:
    p1, p2, p3, p4 = st.columns(4)
    a_val = p1.number_input("معامل x² (a)", value=1.0, step=1.0)
    b_val = p2.number_input("معامل x (b)", value=2.0, step=1.0)
    c_val = p3.number_input("الحد الثابت (c)", value=1.0, step=1.0)
    x_poly = p4.number_input("قيمة x", value=3.0, step=1.0)
    if st.button("احسب الحدودية"):
        st.success(f"P({x_poly}) = {polynomial_quadratic(a_val, b_val, c_val, x_poly)}")

with tab2:
    r1, r2 = st.columns(2)
    root_num = r1.number_input("العدد داخل الجذر", value=27.0, step=1.0)
    root_deg = r2.number_input("رتبة الجذر (مثلاً 2 للتربيعي، 3 للتكعيبي)", value=3, step=1)
    if st.button("احسب الجذر"):
        try:
            st.success(f"النتيجة: {nth_root(root_num, root_deg)}")
        except ValueError as err:
            st.error(str(err))

with tab3:
    expr_input = st.text_input("اكتب تعبيراً بأقواس", value="(10 + 5) * (8 - 3) / 2")
    if st.button("احسب الأقواس"):
        try:
            st.success(f"الناتج: {eval_expression(expr_input)}")
        except Exception as err:
            st.error(str(err))

with tab4:
    ln_input = st.number_input("قيمة x لحساب ln(x)", value=2.7183, step=0.5)
    if st.button("احسب ln"):
        try:
            st.success(f"ln({ln_input}) = {natural_ln(ln_input)}")
        except ValueError as err:
            st.error(str(err))

with tab5:
    ang1, ang2 = st.columns(2)
    angle_val = ang1.number_input("قيمة الزاوية", value=60.0, step=15.0)
    angle_unit = ang2.selectbox("وحدة الزاوية", ["degrees", "radians"])
    if st.button("احسب الدوال المثلثية"):
        s_v, c_v, t_v = trig_from_angle(angle_val, angle_unit)
        st.write(f"**sin:** {s_v} | **cos:** {c_v} | **tan:** {t_v}")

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


def calculate_installment(total_amount, months, annual_interest_rate=0.0):
    if months <= 0:
        raise ValueError("عدد الأشهر يجب أن يكون أكبر من 0")
    if annual_interest_rate == 0:
        monthly = total_amount / months
        return round(monthly, 2), round(total_amount, 2)
    monthly_rate = (annual_interest_rate / 100) / 12
    monthly = total_amount * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    return round(monthly, 2), round(monthly * months, 2)


def check_password_strength(password):
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    score = sum([len(password) >= 8, has_upper, has_lower, has_digit, has_symbol])
    if score >= 4:
        return "قوية جداً"
    if score == 3:
        return "متوسطة"
    return "ضعيفة"


def convert_temperature(value, scale="C_to_F"):
    if scale == "C_to_F":
        return round((value * 9 / 5) + 32, 2)
    if scale == "F_to_C":
        return round((value - 32) * 5 / 9, 2)
    if scale == "C_to_K":
        return round(value + 273.15, 2)
    raise ValueError("وحدة تحويل غير مدعومة")


def generate_promo_code(prefix="BUC", length=6):
    chars = string.ascii_uppercase + string.digits
    code = "".join(random.choices(chars, k=length))
    return f"{prefix}-{code}"