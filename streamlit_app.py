import streamlit as st
from agent_graph import run_agent

st.set_page_config(page_title="Agentic AI", layout="wide")

st.title("🚀 Agentic AI System")

query = st.text_input("Ask a technical question:")

if st.button("Run"):
    if query.strip() == "":
        st.warning("Enter a question")
    else:
        with st.spinner("Processing..."):
            res = run_agent(query)

        st.subheader("Answer")
        st.write(res["answer"])

        if res.get("code"):
            st.subheader("Code")
            st.code(res["code"], language="python")

        if res.get("execution_output"):
            st.subheader("Execution Output")
            st.write(res["execution_output"])

        if res.get("sources"):
            st.subheader("Sources")
            for s in res["sources"]:
                st.write(f"- {s}")