# Ry-Excalidraw Clone

A minimal, web-based collaborative drawing board built using Streamlit and `streamlit-drawable_canvas`. This application mimics core Excalidraw functionalities, enabling users to sketch, draw geometric shapes, and manipulate canvas objects within a dark-mode friendly web interface.

---

## 📷 Demo Picture

<div align="center">
  <img src="assets/demo.png" alt="Demo Image" width="900" style="center">
</div>

---

## 🚀 Live Demo

You can try out the live application directly in your browser here:
👉 **[View Live App on GitHub Pages](https://ls.ryanheida.com/gh-ry-excalidraw-clone)**

---

## ✨ Features

- **Multiple Drawing Tools:** Freehand sketching, lines, rectangles, and circles.
- **Object Transformation:** Select, move, resize, or scale elements using the transform tool.
- **Customization:** Interactive sliders and color pickers to dynamically change stroke width, stroke color, and canvas background color.
- **Responsive Layout:** A clean, wide-screen sidebar control panel paired with an expansive drawing canvas.

---

## 🛠️ Installation and Setup

Follow these steps to set up and run the project locally.

### Prerequisites

Ensure you have Python 3.8+ installed on your system.

### 1. Clone the Repository

```bash
git clone https://github.com/Ryan-PG/Ry-Excalidraw-Clone
cd Ry-Excalidraw-Clone
```

### 2. Install Dependencies

Install the required Python packages using `pip`:

```bash
pip install streamlit streamlit-drawable-canvas
```

### 3. Run the Application

Launch the Streamlit server from your terminal:

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`.

---

## 🎨 How to Use

1. **Select a Tool:** Use the dropdown menu in the **Tools** sidebar to choose your mode:

- `freedraw`: For freehand sketching and writing.
- `line` / `rect` / `circle`: For geometric shapes.
- `transform`: For selecting, moving, or modifying existing elements on the canvas.

2. **Adjust Styling:** Use the slider to modify the `Stroke Width` and the color pickers to customize the `Stroke Color` and `Background Color`.
3. **Interact with Canvas:** Draw directly inside the large grid container on the right side of the screen.
