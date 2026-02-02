from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from pptx.oxml.ns import nsmap


# === COLOR THEME ===
# Modern professional palette (Mistral-inspired)
THEME = {
    # Backgrounds
    "bg_dark": (17, 24, 39),        # Deep navy
    "bg_light": (249, 250, 251),    # Off-white
    "bg_accent": (249, 115, 22),    # Orange accent
    "bg_section": (31, 41, 55),     # Dark slate

    # Text colors
    "text_light": (255, 255, 255),  # White
    "text_dark": (17, 24, 39),      # Navy
    "text_muted": (156, 163, 175),  # Gray
    "text_body": (55, 65, 81),      # Dark gray

    # Accents
    "accent": (249, 115, 22),       # Orange
    "accent_light": (255, 237, 213), # Light orange
}


def set_slide_background(slide, r, g, b):
    """Set solid background color for a slide."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(r, g, b)


def add_title_slide(prs, title: str, subtitle: str = ""):
    """Layout 1: Centered title with subtitle."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, *THEME["bg_dark"])

    # Accent bar at top
    top_bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.15))  # Rectangle
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    top_bar.line.fill.background()

    # Title - positioned higher with more height for wrapping
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(2))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*THEME["text_light"])
    p.alignment = PP_ALIGN.CENTER

    # Accent line under title
    accent_line = slide.shapes.add_shape(1, Inches(3.5), Inches(3.5), Inches(3), Inches(0.05))
    accent_line.fill.solid()
    accent_line.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    accent_line.line.fill.background()

    # Subtitle - positioned lower to avoid overlap
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1.2))
        tf2 = sub_box.text_frame
        tf2.word_wrap = True
        p2 = tf2.paragraphs[0]
        p2.text = subtitle
        p2.font.size = Pt(22)
        p2.font.color.rgb = RGBColor(*THEME["text_muted"])
        p2.alignment = PP_ALIGN.CENTER

    return slide


def add_bullets_slide(prs, title: str, bullets: list[str]):
    """Layout 2: Title with bullet points."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, *THEME["bg_light"])

    # Left accent bar
    left_bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.08), Inches(5.625))
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    left_bar.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*THEME["text_dark"])

    # Accent underline for title
    title_line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.1), Inches(1.5), Inches(0.04))
    title_line.fill.solid()
    title_line.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    title_line.line.fill.background()

    # Bullets
    content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.5), Inches(8.5), Inches(4.5))
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"•  {bullet}"
        p.font.size = Pt(22)
        p.font.color.rgb = RGBColor(*THEME["text_body"])
        p.space_after = Pt(14)

    return slide


def add_two_column_slide(prs, title: str, left: list[str], right: list[str]):
    """Layout 3: Title with two columns."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, *THEME["bg_light"])

    # Left accent bar
    left_bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.08), Inches(5.625))
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    left_bar.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*THEME["text_dark"])

    # Accent underline
    title_line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.1), Inches(1.5), Inches(0.04))
    title_line.fill.solid()
    title_line.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    title_line.line.fill.background()

    # Center divider line
    divider = slide.shapes.add_shape(1, Inches(4.9), Inches(1.5), Inches(0.02), Inches(3.5))
    divider.fill.solid()
    divider.fill.fore_color.rgb = RGBColor(*THEME["text_muted"])
    divider.line.fill.background()

    # Left column
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(4.2), Inches(4.5))
    tf_left = left_box.text_frame
    tf_left.word_wrap = True

    for i, item in enumerate(left):
        if i == 0:
            p = tf_left.paragraphs[0]
        else:
            p = tf_left.add_paragraph()
        p.text = f"•  {item}"
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(*THEME["text_body"])
        p.space_after = Pt(10)

    # Right column
    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.5), Inches(4.2), Inches(4.5))
    tf_right = right_box.text_frame
    tf_right.word_wrap = True

    for i, item in enumerate(right):
        if i == 0:
            p = tf_right.paragraphs[0]
        else:
            p = tf_right.add_paragraph()
        p.text = f"•  {item}"
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(*THEME["text_body"])
        p.space_after = Pt(10)

    return slide


def add_big_number_slide(prs, number: str, description: str):
    """Layout 4: Large stat/number with description."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, *THEME["bg_accent"])

    # Big number
    num_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(2))
    tf = num_box.text_frame
    p = tf.paragraphs[0]
    p.text = number
    p.font.size = Pt(96)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*THEME["text_light"])
    p.alignment = PP_ALIGN.CENTER

    # Description
    desc_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
    tf2 = desc_box.text_frame
    p2 = tf2.paragraphs[0]
    p2.text = description
    p2.font.size = Pt(28)
    p2.font.color.rgb = RGBColor(*THEME["text_light"])
    p2.alignment = PP_ALIGN.CENTER

    return slide


def add_section_slide(prs, title: str):
    """Layout 5: Section divider."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, *THEME["bg_section"])

    # Large accent bar on left
    left_bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.25), Inches(5.625))
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    left_bar.line.fill.background()

    # Section title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*THEME["text_light"])
    p.alignment = PP_ALIGN.LEFT

    # Accent line under title
    accent_line = slide.shapes.add_shape(1, Inches(0.5), Inches(3.8), Inches(2), Inches(0.06))
    accent_line.fill.solid()
    accent_line.fill.fore_color.rgb = RGBColor(*THEME["accent"])
    accent_line.line.fill.background()

    return slide


def add_quote_slide(prs, quote: str, attribution: str = ""):
    """Layout 6: Centered quote with attribution."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, *THEME["bg_light"])

    # Quote
    quote_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(2.5))
    tf = quote_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f'"{quote}"'
    p.font.size = Pt(32)
    p.font.italic = True
    p.font.color.rgb = RGBColor(*THEME["text_dark"])
    p.alignment = PP_ALIGN.CENTER

    # Attribution
    if attribution:
        attr_box = slide.shapes.add_textbox(Inches(1), Inches(4.5), Inches(8), Inches(0.6))
        tf2 = attr_box.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = f"— {attribution}"
        p2.font.size = Pt(20)
        p2.font.color.rgb = RGBColor(*THEME["accent"])
        p2.alignment = PP_ALIGN.CENTER

    return slide


LAYOUT_FUNCTIONS = {
    "title": add_title_slide,
    "bullets": add_bullets_slide,
    "two_column": add_two_column_slide,
    "big_number": add_big_number_slide,
    "section": add_section_slide,
    "quote": add_quote_slide,
}
