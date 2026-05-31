import os
import sys
import json
import uuid
import webbrowser
import threading
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from slides_data import get_default_slides


def get_base_dir():
    if getattr(sys, 'frozen', False):
        exe_dir = os.path.dirname(sys.executable)
        if '.app/Contents/MacOS' in exe_dir.replace('\\', '/'):
            return os.path.join(os.path.dirname(exe_dir), 'Resources')
        return exe_dir
    return os.path.dirname(os.path.abspath(__file__))


BASE_DIR = get_base_dir()

app = Flask(__name__,
            template_folder=os.path.join(BASE_DIR, 'templates'),
            static_folder=os.path.join(BASE_DIR, 'static'))

current_slides = get_default_slides()
undo_stack = []
redo_stack = []


def open_browser():
    webbrowser.open('http://127.0.0.1:5000')


def save_state():
    undo_stack.append(json.dumps(current_slides))
    if len(undo_stack) > 50:
        undo_stack.pop(0)
    redo_stack.clear()


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 8:
        hex_color = hex_color[:6]
    if len(hex_color) != 6:
        hex_color = "FFFFFF"
    try:
        return RGBColor(int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16))
    except ValueError:
        return RGBColor(0xFF, 0xFF, 0xFF)


def align_map(align_str):
    mapping = {
        "left": PP_ALIGN.LEFT,
        "center": PP_ALIGN.CENTER,
        "right": PP_ALIGN.RIGHT,
    }
    return mapping.get(align_str, PP_ALIGN.LEFT)


def generate_pptx(slides_data):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    for slide_data in slides_data:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = hex_to_rgb(slide_data.get("background", "#FFFFFF"))

        for el in slide_data.get("elements", []):
            el_type = el.get("type", "text")
            left = Inches(el["x"] * 13.333 / 100)
            top = Inches(el["y"] * 7.5 / 100)
            width = Inches(el["width"] * 13.333 / 100)
            height = Inches(el["height"] * 7.5 / 100)

            if el_type == "text":
                txBox = slide.shapes.add_textbox(left, top, width, height)
                tf = txBox.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.text = el.get("content", "")
                p.font.size = Pt(el.get("fontSize", 16))
                p.font.color.rgb = hex_to_rgb(el.get("color", "#000000"))
                p.font.bold = el.get("bold", False)
                p.font.italic = el.get("italic", False)
                p.font.name = el.get("fontFamily", "Calibri")
                p.alignment = align_map(el.get("alignment", "left"))

            elif el_type == "card":
                border_color = hex_to_rgb(el.get("borderColor", "#FFB347"))
                bg_color = hex_to_rgb(el.get("backgroundColor", "#FFFFFF"))
                shape = slide.shapes.add_shape(
                    MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
                )
                shape.fill.solid()
                shape.fill.fore_color.rgb = bg_color
                shape.line.color.rgb = border_color
                shape.line.width = Pt(3)

                tf = shape.text_frame
                tf.word_wrap = True
                tf.margin_left = Inches(0.15)
                tf.margin_right = Inches(0.15)
                tf.margin_top = Inches(0.1)
                tf.margin_bottom = Inches(0.1)

                lines = el.get("content", "").split("\n")
                for i, line in enumerate(lines):
                    if i == 0:
                        p = tf.paragraphs[0]
                    else:
                        p = tf.add_paragraph()
                    p.text = line
                    p.font.size = Pt(el.get("fontSize", 14))
                    p.font.color.rgb = hex_to_rgb(el.get("color", "#000000"))
                    p.font.bold = el.get("bold", False)
                    p.font.name = el.get("fontFamily", "Calibri")
                    p.alignment = align_map(el.get("alignment", "left"))
                    p.space_before = Pt(2)
                    p.space_after = Pt(2)

            elif el_type == "shape":
                shape_type = MSO_SHAPE.RECTANGLE
                if el.get("shapeType") == "oval":
                    shape_type = MSO_SHAPE.OVAL
                shape = slide.shapes.add_shape(shape_type, left, top, width, height)
                shape.fill.solid()
                shape.fill.fore_color.rgb = hex_to_rgb(el.get("backgroundColor", "#FFB347"))
                shape.line.fill.background()

    return prs


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/slides", methods=["GET"])
def get_slides():
    return jsonify(current_slides)


@app.route("/api/slides", methods=["POST"])
def update_slides():
    global current_slides
    save_state()
    current_slides = request.json
    return jsonify({"status": "ok"})


@app.route("/api/undo", methods=["POST"])
def undo():
    global current_slides
    if undo_stack:
        redo_stack.append(json.dumps(current_slides))
        current_slides = json.loads(undo_stack.pop())
        return jsonify({"status": "ok"})
    return jsonify({"status": "nothing to undo"})


@app.route("/api/redo", methods=["POST"])
def redo():
    global current_slides
    if redo_stack:
        undo_stack.append(json.dumps(current_slides))
        current_slides = json.loads(redo_stack.pop())
        return jsonify({"status": "ok"})
    return jsonify({"status": "nothing to redo"})


@app.route("/api/export/pptx", methods=["POST"])
def export_pptx():
    slides_data = request.json if request.is_json else current_slides
    prs = generate_pptx(slides_data)
    filename = f"lion_king_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pptx"
    filepath = os.path.join(BASE_DIR, "exports", filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    prs.save(filepath)
    return send_file(filepath, as_attachment=True, download_name="lion_king_presentation.pptx")


@app.route("/api/import/json", methods=["POST"])
def import_json():
    global current_slides
    save_state()
    try:
        data = request.json
        if isinstance(data, list):
            current_slides = data
            return jsonify({"status": "ok"})
        return jsonify({"status": "error", "message": "Expected array of slides"}), 400
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400


@app.route("/api/slides/<slide_id>/background", methods=["PUT"])
def update_bg(slide_id):
    global current_slides
    save_state()
    bg = request.json.get("background")
    for s in current_slides:
        if s["id"] == slide_id:
            s["background"] = bg
            return jsonify({"status": "ok"})
    return jsonify({"status": "not found"}), 404


@app.route("/api/slides/<slide_id>/elements", methods=["POST"])
def add_element(slide_id):
    global current_slides
    save_state()
    element = request.json
    element["id"] = f"el-{uuid.uuid4().hex[:8]}"
    for s in current_slides:
        if s["id"] == slide_id:
            s["elements"].append(element)
            return jsonify({"status": "ok", "element": element})
    return jsonify({"status": "not found"}), 404


@app.route("/api/slides/<slide_id>/elements/<el_id>", methods=["PUT"])
def update_element(slide_id, el_id):
    global current_slides
    save_state()
    updates = request.json
    for s in current_slides:
        if s["id"] == slide_id:
            for el in s["elements"]:
                if el["id"] == el_id:
                    el.update(updates)
                    return jsonify({"status": "ok"})
    return jsonify({"status": "not found"}), 404


@app.route("/api/slides/<slide_id>/elements/<el_id>", methods=["DELETE"])
def delete_element(slide_id, el_id):
    global current_slides
    save_state()
    for s in current_slides:
        if s["id"] == slide_id:
            s["elements"] = [e for e in s["elements"] if e["id"] != el_id]
            return jsonify({"status": "ok"})
    return jsonify({"status": "not found"}), 404


if __name__ == "__main__":
    print("=" * 50)
    print("  Lion King Presentation Builder")
    print("  Opening: http://127.0.0.1:5000")
    print("  Press Ctrl+C to stop")
    print("=" * 50)
    threading.Timer(1.5, open_browser).start()
    app.run(debug=False, port=5000)
