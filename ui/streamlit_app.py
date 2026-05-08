import streamlit as st
import httpx
import json

API_BASE = "http://localhost:8000"

st.set_page_config(
    page_title="IDEP — Document Extraction",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Intelligent Document Extraction Platform")
st.markdown("Upload a document and extract structured data using OCR + AI")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Upload Document")
    doc_type = st.selectbox(
        "Document Type",
        ["aadhaar", "driving_licence", "passport", "invoice"],
        help="Select the type of document you are uploading"
    )
    uploaded = st.file_uploader(
        "Choose a file",
        type=["png", "jpg", "jpeg", "pdf"],
        help="Max 10MB"
    )

    if uploaded:
        st.image(uploaded, caption="Preview", use_column_width=True)

    if uploaded and st.button("🚀 Extract", type="primary"):
        with st.spinner("Running OCR + AI extraction..."):
            try:
                response = httpx.post(
                    f"{API_BASE}/documents/upload",
                    files={"file": (uploaded.name, uploaded.getvalue(), uploaded.type)},
                    data={"doc_type": doc_type},
                    timeout=60,
                )
                if response.status_code == 200:
                    st.session_state["result"] = response.json()
                    st.success("✅ Extraction complete!")
                else:
                    st.error(f"❌ Error: {response.text}")
            except httpx.ConnectError:
                st.error("❌ Cannot connect to API. Make sure the FastAPI server is running on port 8000.")

with col2:
    st.subheader("Extracted Fields")
    if "result" in st.session_state:
        r = st.session_state["result"]
        st.markdown(f"**Document ID:** `{r['id']}`")
        st.markdown(f"**Status:** `{r['status']}`")
        st.json(r["fields"])
        st.download_button(
            "⬇️ Download JSON",
            data=json.dumps(r["fields"], indent=2),
            file_name=f"{r['id']}_extracted.json",
            mime="application/json",
        )
    else:
        st.info("Upload a document and click Extract to see results here.")

st.divider()
st.subheader("📋 Past Extractions")
try:
    docs = httpx.get(f"{API_BASE}/documents/", timeout=5).json()
    if docs:
        import pandas as pd
        df = pd.DataFrame(docs)[["id", "filename", "doc_type", "status"]]
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No extractions yet.")
except:
    st.warning("Could not load past extractions — API may not be running yet.")