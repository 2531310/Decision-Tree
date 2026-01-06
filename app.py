import streamlit as st
import math

st.set_page_config(page_title="Entropy & Attribute Info", layout="centered")
st.title("Entropy – Info(D) & Info thuộc tính (ID3)")

# =========================
# Helper functions
# =========================
def entropy_from_counts(a, b):
    total = a + b
    if total == 0:
        return 0
    result = 0
    for x in (a, b):
        if x > 0:
            p = x / total
            result -= p * math.log2(p)
    return result


# =========================
# PART 1: Info(D)
# =========================
st.header("1️⃣ Tính Info(D)")

col1, col2 = st.columns(2)
with col1:
    a = int(st.number_input("Nhập a", min_value=0, step=1, value=9))
with col2:
    b = int(st.number_input("Nhập b", min_value=0, step=1, value=5))

total = a + b

if total == 0:
    st.error("a + b = 0 → Không thể tính Info(D)")
else:
    info_d = entropy_from_counts(a, b)

    st.markdown("**Công thức:**")
    st.latex(
        rf"""
        \text{{Info}}(D)
        = -\frac{{{a}}}{{{total}}}\log_2\left(\frac{{{a}}}{{{total}}}\right)
        - \frac{{{b}}}{{{total}}}\log_2\left(\frac{{{b}}}{{{total}}}\right)
        """
    )

    st.markdown("**Kết quả:**")
    st.latex(rf"\text{{Info}}(D) = {info_d:.3f}")


# =========================
# PART 2: Info Attribute
# =========================
st.divider()
st.header("2️⃣ Tính Info của thuộc tính")

attribute_name = st.text_input("Tên thuộc tính", value="age")

num_cases = int(
    st.number_input(
        "Số trường hợp của thuộc tính",
        min_value=1,
        step=1,
        value=3
    )
)

st.markdown("### Nhập dữ liệu từng trường hợp")

cases = []
total_attr_samples = 0

for i in range(num_cases):
    st.markdown(f"**Trường hợp {i+1}**")
    c1, c2, c3 = st.columns(3)

    with c1:
        case_name = st.text_input(
            f"Tên",
            value=f"case{i+1}",
            key=f"name{i}"
        )

    with c2:
        ai = int(st.number_input(
            f"a ({case_name})",
            min_value=0,
            step=1,
            key=f"a{i}"
        ))

    with c3:
        bi = int(st.number_input(
            f"b ({case_name})",
            min_value=0,
            step=1,
            key=f"b{i}"
        ))

    cases.append((case_name, ai, bi))
    total_attr_samples += ai + bi

if total_attr_samples == 0:
    st.error("Tổng số mẫu = 0 → Không thể tính Info thuộc tính")
else:
    info_attr = 0
    latex_terms = []

    for name, ai, bi in cases:
        subset = ai + bi
        weight = subset / total_attr_samples
        ent = entropy_from_counts(ai, bi)

        info_attr += weight * ent
        latex_terms.append(
            rf"\frac{{{subset}}}{{{total_attr_samples}}} I({ai},{bi})"
        )

    st.markdown("**Công thức:**")
        # --- Dòng 1: công thức tổng quát ---
    st.markdown("**Công thức:**")
    st.latex(
        rf"""
        \text{{Info}}_{{{attribute_name}}}(D)
        = {" + ".join(latex_terms)}
        """
    )

    # --- Dòng 2: khai triển I(a,b) ---
    detailed_terms = []

    for name, ai, bi in cases:
        subset = ai + bi
        if subset == 0:
            continue

        inner = []
        if ai > 0:
            inner.append(
                rf"-\frac{{{ai}}}{{{subset}}}\log_2\left(\frac{{{ai}}}{{{subset}}}\right)"
            )
        if bi > 0:
            inner.append(
                rf"-\frac{{{bi}}}{{{subset}}}\log_2\left(\frac{{{bi}}}{{{subset}}}\right)"
            )

        detailed_terms.append(
            rf"""
            \frac{{{subset}}}{{{total_attr_samples}}}
            \left(
            {" ".join(inner)}
            \right)
            """
        )

    st.latex(
        rf"""
        = {" + ".join(detailed_terms)}
        """
    )


    st.markdown("**Kết quả:**")
    st.latex(
        rf"\text{{Info}}_{{{attribute_name}}}(D) = {info_attr:.3f}"
    )

# =========================
# PART 3: Information Gain
# =========================
st.divider()
st.header("3️⃣ Information Gain")

if total == 0 or total_attr_samples == 0:
    st.error("Không thể tính Gain do thiếu dữ liệu.")
else:
    gain = info_d - info_attr

    st.markdown("**Công thức:**")
    st.latex(
        rf"""
        \text{{Gain}}({attribute_name})
        = \text{{Info}}(D) - \text{{Info}}_{{{attribute_name}}}(D)
        """
    )

    st.markdown("**Kết quả:**")
    st.latex(
        rf"\text{{Gain}}({attribute_name}) = {gain:.3f}"
    )
