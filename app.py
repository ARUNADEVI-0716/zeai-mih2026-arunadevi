"""ASTRA-KG — supplied HTML design connected to the frozen inference pipeline."""
import sys
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from run_inference import initialize_pipeline, run_inference
from ui_query import parse_ui_question, requires_review, graph_payload

st.set_page_config(page_title="ASTRA-KG — Space Mission Knowledge Graph", page_icon="🌙", layout="wide")
# Keep the custom design full-viewport; leave Streamlit's core Python backend untouched.
st.markdown("""
<style>
.stApp {background:#fbf8ff;}
[data-testid="stHeader"] {display:none;}
[data-testid="stMainBlockContainer"], .block-container {
    padding:0!important;max-width:none!important;width:100%!important;
}
[data-testid="stAppViewContainer"], [data-testid="stMain"] {overflow:hidden;}
[data-testid="stVerticalBlock"] {gap:0!important;}
[data-testid="stElementContainer"]:has(style) {display:none!important;}
iframe {display:block!important;width:100%!important;height:100dvh!important;border:0!important;}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_pipeline():
    return initialize_pipeline(ROOT)

try:
    pipeline = load_pipeline()
except Exception as exc:
    st.error("Unable to initialize the original model and graph. Check project files and fingerprints.")
    st.exception(exc)
    st.stop()

ui = components.declare_component("astra_glass_workspace", path=str(ROOT / "ui"))
if "astra_packet" not in st.session_state:
    st.session_state.astra_packet = None
if "astra_last_request" not in st.session_state:
    st.session_state.astra_last_request = None

event = ui(graph=graph_payload(pipeline), packet=st.session_state.astra_packet,
           key="astra_glass_workspace", default=None)

if isinstance(event, dict):
    request_id = event.get("request_id")
    question = event.get("question")
    if isinstance(request_id, str) and 0 < len(request_id) <= 100 and request_id != st.session_state.astra_last_request:
        # The request ID prevents duplicate inference when Streamlit reruns.
        st.session_state.astra_last_request = request_id
        record = None
        try:
            record = parse_ui_question(question, pipeline, ROOT)
        except ValueError as exc:
            response = {"record_id": None, "question": question if isinstance(question, str) else "",
                        "status": "unsupported_question", "answer": None, "paths": [],
                        "evidence_ids": [], "error": str(exc)}
        else:
            try:
                response = run_inference(record, pipeline["adjacency"],
                                         pipeline["card_index"], pipeline["entity_names"])
            except Exception as exc:
                # No fallbacks or fabricated answers. Check the Streamlit terminal for details.
                import traceback
                traceback.print_exc()
                response = {"record_id": record.get("record_id"), "question": question,
                            "status": "error", "answer": None, "paths": [], "evidence_ids": [],
                            "error": "Inference failed. Check the Streamlit terminal."}
        packet = {"request_id": request_id, "record": record, "response": response,
                  "review_required": requires_review(response)}
        # Ensure the component receives JSON-serializable values.
        st.session_state.astra_packet = json.loads(json.dumps(packet))
        st.rerun()
