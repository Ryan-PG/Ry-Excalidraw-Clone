import streamlit as st
from streamlit_drawable_canvas import st_canvas

st.set_page_config(page_title="Minimal Excalidraw Clone", layout="wide")

if "bg_color" not in st.session_state:
    st.session_state["bg_color"] = "#121212"
if "stroke_color" not in st.session_state:
    st.session_state["stroke_color"] = "#ffffff"

st.title("️🎨 Ry-Excalidraw Clone")

col1, col2 = st.columns([3, 12])

with col1:
    st.subheader("Tools")
    
    drawing_mode = st.selectbox(
        "Drawing Tool",
        ("freedraw", "line", "rect", "circle", "transform")
    )
    
    stroke_width = st.slider("Stroke Width", 1, 20, 3)
    
    st.session_state["stroke_color"] = st.color_picker(
        "Stroke Color", 
        st.session_state["stroke_color"]
    )
    
    st.session_state["bg_color"] = st.color_picker(
        "Background Color", 
        st.session_state["bg_color"]
    )
    
    st.markdown("---")
    st.caption(
        "Use **freedraw** to sketch, **line/rect/circle** for shapes, "
        "and **transform** to select, move, or type text onto the canvas."
    )

with col2:
    canvas_result = st_canvas(
        fill_color="rgba(255, 255, 255, 0)",
        stroke_width=stroke_width,
        stroke_color=st.session_state["stroke_color"],
        background_color=st.session_state["bg_color"],
        height=600,
        width=1200,
        drawing_mode=drawing_mode,
        key="canvas",
    )