"""Custom presentation themes with different colors, gradients, and styles."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml
from lxml import etree


# ============================================================================
# THEME DEFINITIONS
# ============================================================================

THEMES = {
    "modern_dark": {
        "name": "Modern Dark",
        "bg_primary": (15, 23, 42),       # Slate 900
        "bg_secondary": (30, 41, 59),     # Slate 800
        "bg_accent": (249, 115, 22),      # Orange 500
        "text_primary": (255, 255, 255),
        "text_secondary": (148, 163, 184), # Slate 400
        "text_body": (226, 232, 240),     # Slate 200
        "accent": (249, 115, 22),         # Orange
        "accent_light": (254, 215, 170),  # Orange 200
        "gradient": True,
        "gradient_colors": [(15, 23, 42), (30, 58, 95)],  # Dark to blue-ish
    },
    "ocean_gradient": {
        "name": "Ocean Gradient",
        "bg_primary": (2, 6, 23),         # Very dark blue
        "bg_secondary": (15, 23, 42),
        "bg_accent": (6, 182, 212),       # Cyan 500
        "text_primary": (255, 255, 255),
        "text_secondary": (165, 243, 252), # Cyan 200
        "text_body": (224, 242, 254),     # Light cyan
        "accent": (6, 182, 212),          # Cyan
        "accent_light": (103, 232, 249),  # Cyan 300
        "gradient": True,
        "gradient_colors": [(2, 6, 23), (12, 74, 110)],  # Dark to ocean blue
    },
    "minimal_light": {
        "name": "Minimal Light",
        "bg_primary": (255, 255, 255),
        "bg_secondary": (248, 250, 252),  # Slate 50
        "bg_accent": (20, 184, 166),      # Teal 500
        "text_primary": (15, 23, 42),     # Slate 900
        "text_secondary": (100, 116, 139), # Slate 500
        "text_body": (51, 65, 85),        # Slate 700
        "accent": (20, 184, 166),         # Teal
        "accent_light": (204, 251, 241),  # Teal 100
        "gradient": False,
    },
    "sunset_warm": {
        "name": "Sunset Warm",
        "bg_primary": (30, 10, 30),       # Dark purple
        "bg_secondary": (50, 20, 40),
        "bg_accent": (251, 146, 60),      # Orange 400
        "text_primary": (255, 255, 255),
        "text_secondary": (253, 186, 116), # Orange 300
        "text_body": (254, 243, 199),     # Warm white
        "accent": (251, 146, 60),         # Orange
        "accent_light": (253, 224, 71),   # Yellow 300
        "gradient": True,
        "gradient_colors": [(30, 10, 30), (80, 30, 60)],  # Purple gradient
    },
}


# ============================================================================
# GRADIENT HELPER
# ============================================================================

def add_gradient_fill(shape, color1: tuple, color2: tuple, angle: int = 90):
    """Add a gradient fill to a shape. Angle: 0=left-right, 90=top-bottom."""
    fill = shape.fill
    fill.gradient()
    fill.gradient_angle = angle
    fill.gradient_stops[0].color.rgb = RGBColor(*color1)
    fill.gradient_stops[1].color.rgb = RGBColor(*color2)


def set_gradient_background(slide, color1: tuple, color2: tuple):
    """Set gradient background for a slide."""
    fill = slide.background.fill
    fill.gradient()
    fill.gradient_angle = 45  # Diagonal
    fill.gradient_stops[0].color.rgb = RGBColor(*color1)
    fill.gradient_stops[1].color.rgb = RGBColor(*color2)


def set_solid_background(slide, color: tuple):
    """Set solid background for a slide."""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*color)


# ============================================================================
# THEMED SLIDE FUNCTIONS
# ============================================================================

def add_title_slide_themed(prs: Presentation, title: str, subtitle: str, theme_name: str):
    """Create a title slide with theme styling."""
    theme = THEMES[theme_name]
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank

    # Background
    if theme.get("gradient"):
        set_gradient_background(slide, *theme["gradient_colors"])
    else:
        set_solid_background(slide, theme["bg_primary"])

    # Top accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.25))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(*theme["accent"])
    bar.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(8.4), Inches(1.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*theme["text_primary"])
    p.alignment = PP_ALIGN.CENTER

    # Accent line
    line = slide.shapes.add_shape(1, Inches(3.5), Inches(3.5), Inches(3), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(*theme["accent"])
    line.line.fill.background()

    # Subtitle
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(3.8), Inches(8.4), Inches(1))
        tf2 = sub_box.text_frame
        tf2.word_wrap = True
        p2 = tf2.paragraphs[0]
        p2.text = subtitle
        p2.font.size = Pt(22)
        p2.font.color.rgb = RGBColor(*theme["text_secondary"])
        p2.alignment = PP_ALIGN.CENTER

    return slide


def add_section_slide_themed(prs: Presentation, title: str, theme_name: str):
    """Create a section divider slide."""
    theme = THEMES[theme_name]
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Background
    if theme.get("gradient"):
        set_gradient_background(slide, *theme["gradient_colors"])
    else:
        set_solid_background(slide, theme["bg_secondary"])

    # Left accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.25), Inches(5.625))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(*theme["accent"])
    bar.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(8.5), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*theme["text_primary"])

    # Underline
    line = slide.shapes.add_shape(1, Inches(0.8), Inches(3.6), Inches(3), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(*theme["accent"])
    line.line.fill.background()

    return slide


def add_bullets_slide_themed(prs: Presentation, title: str, bullets: list, theme_name: str):
    """Create a bullet points slide."""
    theme = THEMES[theme_name]
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Background - use secondary or light for content slides
    if theme_name == "minimal_light":
        set_solid_background(slide, theme["bg_primary"])
    else:
        set_solid_background(slide, theme["bg_secondary"])

    # Left accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.25), Inches(5.625))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(*theme["accent"])
    bar.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*theme["text_primary"])

    # Title underline
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.0), Inches(1.5), Inches(0.06))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(*theme["accent"])
    line.line.fill.background()

    # Bullets
    content_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.3), Inches(8.8), Inches(4))
    tf = content_box.text_frame
    tf.word_wrap = True

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"●  {bullet}"
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(*theme["text_body"])
        p.space_before = Pt(8)
        p.space_after = Pt(8)

    return slide


def add_two_column_slide_themed(prs: Presentation, title: str, left: list, right: list, theme_name: str):
    """Create a two-column slide."""
    theme = THEMES[theme_name]
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Background
    if theme_name == "minimal_light":
        set_solid_background(slide, theme["bg_primary"])
    else:
        set_solid_background(slide, theme["bg_secondary"])

    # Left accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.25), Inches(5.625))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(*theme["accent"])
    bar.line.fill.background()

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.35), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(*theme["text_primary"])

    # Title underline
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.0), Inches(1.5), Inches(0.06))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(*theme["accent"])
    line.line.fill.background()

    # Center divider
    divider = slide.shapes.add_shape(1, Inches(4.95), Inches(1.3), Inches(0.03), Inches(3.8))
    divider.fill.solid()
    divider.fill.fore_color.rgb = RGBColor(*theme["accent"])
    divider.line.fill.background()

    # Left column
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.35), Inches(4.2), Inches(4))
    tf_left = left_box.text_frame
    tf_left.word_wrap = True

    for i, item in enumerate(left):
        if i == 0:
            p = tf_left.paragraphs[0]
        else:
            p = tf_left.add_paragraph()
        p.text = f"●  {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(*theme["text_body"])
        p.space_after = Pt(6)

    # Right column
    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.35), Inches(4.2), Inches(4))
    tf_right = right_box.text_frame
    tf_right.word_wrap = True

    for i, item in enumerate(right):
        if i == 0:
            p = tf_right.paragraphs[0]
        else:
            p = tf_right.add_paragraph()
        p.text = f"●  {item}"
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(*theme["text_body"])
        p.space_after = Pt(6)

    return slide


def add_big_number_slide_themed(prs: Presentation, number: str, description: str, theme_name: str):
    """Create a big number/stat highlight slide."""
    theme = THEMES[theme_name]
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Use accent color as background for impact
    set_solid_background(slide, theme["accent"])

    # Big number
    num_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(2.2))
    tf = num_box.text_frame
    p = tf.paragraphs[0]
    p.text = number
    p.font.size = Pt(96)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    # Description
    desc_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.8), Inches(9), Inches(1.2))
    tf2 = desc_box.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = description
    p2.font.size = Pt(26)
    p2.font.color.rgb = RGBColor(255, 255, 255)
    p2.alignment = PP_ALIGN.CENTER

    return slide


def add_quote_slide_themed(prs: Presentation, quote: str, attribution: str, theme_name: str):
    """Create a quote slide."""
    theme = THEMES[theme_name]
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Background
    if theme.get("gradient"):
        set_gradient_background(slide, *theme["gradient_colors"])
    else:
        set_solid_background(slide, theme["bg_secondary"])

    # Large quote mark (decorative)
    quote_mark = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(2), Inches(1.5))
    tf_mark = quote_mark.text_frame
    p_mark = tf_mark.paragraphs[0]
    p_mark.text = '"'
    p_mark.font.size = Pt(120)
    p_mark.font.color.rgb = RGBColor(*theme["accent"])
    p_mark.font.bold = True

    # Quote text
    quote_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(2.2))
    tf = quote_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = quote
    p.font.size = Pt(28)
    p.font.italic = True
    p.font.color.rgb = RGBColor(*theme["text_primary"])
    p.alignment = PP_ALIGN.CENTER

    # Attribution
    if attribution:
        attr_box = slide.shapes.add_textbox(Inches(1), Inches(4.3), Inches(8), Inches(0.6))
        tf2 = attr_box.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = f"— {attribution}"
        p2.font.size = Pt(18)
        p2.font.color.rgb = RGBColor(*theme["accent"])
        p2.alignment = PP_ALIGN.CENTER

    return slide


# ============================================================================
# THEME LAYOUT MAPPING
# ============================================================================

THEME_LAYOUT_FUNCTIONS = {
    "title": add_title_slide_themed,
    "section": add_section_slide_themed,
    "bullets": add_bullets_slide_themed,
    "two_column": add_two_column_slide_themed,
    "big_number": add_big_number_slide_themed,
    "quote": add_quote_slide_themed,
}


def get_available_themes():
    """Return list of available theme names."""
    return list(THEMES.keys())
