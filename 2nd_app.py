# Scientific Streamlit Calculator
# File: app.py
# Single-file Streamlit app implementing a scientific calculator UI,
# expression mode, memory (M+, M-, MR, MC), history, and export options.
# Run with:
#   pip install -r requirements.txt
#   streamlit run app.py

import streamlit as st
import math
from typing import List

st.set_page_config(page_title="Scientific Calculator", page_icon="🔬", layout="centered")

# ------------------ Helpers ------------------

SAFE_MATH = {
    name: getattr(math, name)
    for name in dir(math)
    if not name.startswith("__")
}
# Add some friendly aliases
SAFE_MATH.update({
    "ln": math.log,
    "log": lambda x, base=10: math.log(x, base),
    "sqrt": math.sqrt,
    "fact": math.factorial,
    "pi": math.pi,
    "e": math.e,
})


def safe_eval(expr: str, ans=None):
    """Evaluate an arithmetic/scientific expression safely-ish.
    Exposed names: the math module functions in SAFE_MATH, and 'ans' for last result.
    Restrictions: disallow double-underscore, __import__, and attribute access via dot on
    builtins (basic filtering).
    """
    # Basic sanitation
    if "__" in expr:
        raise ValueError("Invalid token in expression")
    banned = ["import", "open", "exec", "eval", "os.", "sys.", "subprocess", "sh."]
    for b in banned:
        if b in expr:
            raise ValueError("Use of unsafe token detected")

    globals_dict = {"__builtins__": {}}
    locals_dict = dict(SAFE_MATH)
    locals_dict["ans"] = ans
    # Allow usage of '^' as power by replacing with '**' but don't break bitwise xor intent
    expr = expr.replace("^", "**")
    return eval(expr, globals_dict, locals_dict)


def format_val(v):
    try:
        if isinstance(v, float) and abs(v - int(v)) < 1e-12:
            return str(int(v))
        return str(v)
    except Exception:
        return str(v)


# ------------------ Session state ------------------
if "history" not in st.session_state:
    st.session_state.history: List[str] = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "memory" not in st.session_state:
    st.session_state.memory = 0.0

# ------------------ UI ------------------
st.title("🔬 Scientific Calculator — Streamlit")
st.caption("Basic + scientific functions, expression mode, memory buttons, and history.")

col_top = st.columns([3, 1])[0]
with col_top:
    mode = st.selectbox("Mode", ["Basic", "Scientific", "Expression"], index=1)

# Clear history and memory actions
col_buttons = st.columns([1, 1, 1])
with col_buttons[0]:
    if st.button("Clear history"):
        st.session_state.history.clear()
        st.success("History cleared")
with col_buttons[1]:
    if st.button("MC (Clear Memory)"):
        st.session_state.memory = 0.0
        st.info("Memory cleared")
with col_buttons[2]:
    if st.button("Export history"):
        txt = "\n".join(st.session_state.history)
        st.download_button("Download .txt", txt, file_name="calc_history.txt")

st.write("---")

# --------------- Basic / Scientific UI ---------------
if mode in ("Basic", "Scientific"):
    st.subheader(f"{mode} mode — use inputs or the expression box")
    # Two-number inputs (for quick operations)
    a = st.number_input("a", value=0.0, format="%f")
    b = st.number_input("b", value=0.0, format="%f")

    cols = st.columns([1, 1, 1, 1])
    with cols[0]:
        if st.button("+"):
            res = a + b
            s = f"{format_val(a)} + {format_val(b)} = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
        if st.button("sin(a)") and mode == "Scientific":
            res = math.sin(a)
            s = f"sin({format_val(a)}) = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
    with cols[1]:
        if st.button("-"):
            res = a - b
            s = f"{format_val(a)} - {format_val(b)} = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
        if st.button("cos(a)") and mode == "Scientific":
            res = math.cos(a)
            s = f"cos({format_val(a)}) = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
    with cols[2]:
        if st.button("*"):
            res = a * b
            s = f"{format_val(a)} * {format_val(b)} = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
        if st.button("tan(a)") and mode == "Scientific":
            res = math.tan(a)
            s = f"tan({format_val(a)}) = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
    with cols[3]:
        if st.button("/"):
            try:
                res = a / b
                s = f"{format_val(a)} / {format_val(b)} = {format_val(res)}"
                st.session_state.history.insert(0, s)
                st.session_state.last_result = res
                st.success(s)
            except Exception as e:
                st.error(e)
        if st.button("^ (pow)") and mode == "Scientific":
            res = a ** b
            s = f"{format_val(a)} ** {format_val(b)} = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)

    # More scientific buttons
    if mode == "Scientific":
        st.write("### Scientific functions")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            if st.button("ln(a)"):
                try:
                    res = math.log(a)
                    s = f"ln({format_val(a)}) = {format_val(res)}"
                    st.session_state.history.insert(0, s)
                    st.session_state.last_result = res
                    st.success(s)
                except Exception as e:
                    st.error(e)
            if st.button("log10(a)"):
                try:
                    res = math.log10(a)
                    s = f"log10({format_val(a)}) = {format_val(res)}"
                    st.session_state.history.insert(0, s)
                    st.session_state.last_result = res
                    st.success(s)
                except Exception as e:
                    st.error(e)
        with c2:
            if st.button("sqrt(a)"):
                try:
                    res = math.sqrt(a)
                    s = f"sqrt({format_val(a)}) = {format_val(res)}"
                    st.session_state.history.insert(0, s)
                    st.session_state.last_result = res
                    st.success(s)
                except Exception as e:
                    st.error(e)
            if st.button("abs(a)"):
                res = abs(a)
                s = f"abs({format_val(a)}) = {format_val(res)}"
                st.session_state.history.insert(0, s)
                st.session_state.last_result = res
                st.success(s)
        with c3:
            if st.button("fact(a)"):
                try:
                    ai = int(a)
                    res = math.factorial(ai)
                    s = f"{ai}! = {format_val(res)}"
                    st.session_state.history.insert(0, s)
                    st.session_state.last_result = res
                    st.success(s)
                except Exception as e:
                    st.error(e)
            if st.button("deg->rad"):
                res = math.radians(a)
                s = f"radians({format_val(a)}) = {format_val(res)}"
                st.session_state.history.insert(0, s)
                st.session_state.last_result = res
                st.success(s)
        with c4:
            if st.button("rad->deg"):
                res = math.degrees(a)
                s = f"degrees({format_val(a)}) = {format_val(res)}"
                st.session_state.history.insert(0, s)
                st.session_state.last_result = res
                st.success(s)
            if st.button("recip (1/a)"):
                try:
                    res = 1.0 / a
                    s = f"1/{format_val(a)} = {format_val(res)}"
                    st.session_state.history.insert(0, s)
                    st.session_state.last_result = res
                    st.success(s)
                except Exception as e:
                    st.error(e)

    st.write("---")
    st.write("### Memory controls")
    mcol = st.columns(4)
    with mcol[0]:
        if st.button("M+"):
            try:
                st.session_state.memory += float(st.session_state.last_result or 0)
                st.success(f"Memory: {format_val(st.session_state.memory)}")
            except Exception:
                st.error("No numeric last result to add")
    with mcol[1]:
        if st.button("M-"):
            try:
                st.session_state.memory -= float(st.session_state.last_result or 0)
                st.success(f"Memory: {format_val(st.session_state.memory)}")
            except Exception:
                st.error("No numeric last result to subtract")
    with mcol[2]:
        if st.button("MR"):
            st.info(f"Memory recall: {format_val(st.session_state.memory)}")
            st.session_state.last_result = st.session_state.memory
    with mcol[3]:
        if st.button("MC"):
            st.session_state.memory = 0.0
            st.info("Memory cleared")

# --------------- Expression mode ---------------
else:
    st.subheader("Expression mode")
    expr = st.text_input("Enter expression (use 'ans' for last result)")
    st.markdown("Allowed: math functions (sin, cos, tan, sqrt, ln/log, factorial via fact), pi, e. Use '^' for power.")
    if st.button("Evaluate"):
        try:
            res = safe_eval(expr, ans=st.session_state.last_result)
            s = f"{expr} = {format_val(res)}"
            st.session_state.history.insert(0, s)
            st.session_state.last_result = res
            st.success(s)
        except Exception as e:
            st.error(f"Error: {e}")

# --------------- History ---------------
st.write("---")
st.subheader("History")
if st.session_state.history:
    for i, h in enumerate(st.session_state.history[:30]):
        st.write(f"{i+1}. {h}")
else:
    st.info("No calculations yet — do one!")

# Quick actions
qa = st.columns(3)
with qa[0]:
    if st.button("Copy last to clipboard (shows) "):
        if st.session_state.last_result is not None:
            st.write(format_val(st.session_state.last_result))
        else:
            st.warning("No last result")
with qa[1]:
    if st.button("Clear last result"):
        st.session_state.last_result = None
        st.info("Cleared last result")
with qa[2]:
    if st.button("Swap history top 2"):
        if len(st.session_state.history) >= 2:
            st.session_state.history[0], st.session_state.history[1] = st.session_state.history[1], st.session_state.history[0]
            st.success("Swapped top 2 history items")
        else:
            st.warning("Need 2 history items")

# ------------------ Embedded README & requirements ------------------
README = r'''
# Scientific Streamlit Calculator

Single-file Streamlit app implementing a scientific calculator with:
- Basic operations (+ - * /)
- Scientific functions (sin, cos, tan, ln, log10, sqrt, factorial, degrees/radians)
- Expression mode with safe-ish eval (exposes math functions & 'ans')
- Memory buttons: M+, M-, MR, MC
- History, export to text

## Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run locally:

```bash
streamlit run app.py
```

## Notes
- Expression evaluation attempts to be safe by restricting builtins and banning unsafe tokens, but do not run untrusted code on servers you don't control.
- This app is intended for demos and learning.
'''

REQUIREMENTS = "streamlit\n"

with st.expander("Show README & requirements"):
    st.code(README, language="markdown")
    st.code(REQUIREMENTS, language="text")

if st.button("Create README & requirements files (server)"):
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(README)
    with open("requirements.txt", "w", encoding="utf-8") as f:
        f.write(REQUIREMENTS)
    st.success("Files created in current working directory")

# End of file
