from hf import generate_response
import streamlit as st

system_prompt = (
    "You are a mathematics mastermind. You will answer the user's question "
    "with detailed steps and explanations, and you will use LaTeX to format "
    "mathematical expressions. If the user asks for a solution, provide step-by-step. "
    "If explanation, be clear and concise with examples."
)

def math_generate(problem: str) -> str:
    prompt = f"{system_prompt}\n\nUser: {problem}\n\nAssistant:"
    return generate_response(prompt)

def export_txt(history):
    export = "\n\n".join(
        [f"Q{i+1}: {h['q']}\nA{i+1}: {h['a']}" for i, h in enumerate(history)]
    )
    return export

def setup_ui():
    st.set_page_config(page_title="MathGPT", page_icon=":math:", layout="centered")

    st.title("MathGPT :math:")
    st.write("Ask any math question and get detailed solutions with LaTeX formatting!")

    with st.expander("Examples"):
        st.markdown(
            '- Algebra: "Solve 2x² + 5x − 3 = 0"\n'
            '- Calculus: "Derivative of sin(x²) + ln(x)"\n'
            '- Geometry: "Area of triangle (0,0),(3,4),(6,0)"\n'
            '- Probability: "P(sum=7 with two dice)"\n'
        )

    if "history" not in st.session_state:
        st.session_state.history = []

    c1, c2 = st.columns([1, 2])

    if c1.button("Clear"):
        st.session_state.history = []
        st.rerun()

    c2.download_button(
        label="Export",
        data=export_txt(st.session_state.history),
        file_name="math_solutions.txt",
        mime="text/plain"
    )

    with st.form("input_form", clear_on_submit=True):
        q = st.text_area(
            "Enter your math question:",
            height=100,
            placeholder="Solve x^2 + 3x + 5 = 0"
        )

        submit = st.form_submit_button("Submit")

        if submit:
            if not q.strip():
                st.warning("Enter a problem first")
            else:
                with st.spinner("Solving..."):
                    a = math_generate(q.strip())
                    st.session_state.history.insert(0, {
                        "q": q,
                        "a": a
                    })
                    st.rerun()

    if not st.session_state.history:
        return

    st.markdown("### 🧾 Solution History (Latest First)")

    st.markdown("""
    <style>
    .box{
        max-height:500px;
        overflow-y:auto;
        border:2px solid #4CAF50;
        padding:12px;
        background:#f7fbff;
        border-radius:10px
    }
    .q{
        font-weight:700;
        color:#2E7D32;
        margin-top:12px
    }
    .a{
        white-space:pre-wrap;
        color:#1B5E20;
        background:#fff;
        padding:10px;
        border-radius:8px;
        border-left:4px solid #4CAF50;
        margin:6px 0 14px
    }
    </style>
    """, unsafe_allow_html=True)

    html = '<div class="box">'
    for i, h in enumerate(st.session_state.history, 1):
        html += f'<div class="q">Q{i}: {h["q"]}</div>'
        html += f'<div class="a">{h["a"]}</div>'
    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

if __name__ == "__main__":
    setup_ui()