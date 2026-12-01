"""
Build Professional Academic PowerPoint Presentation
Project: Customer Intelligence & Risk Profiling Platform for Banking Analytics
Degree: B.Sc. Computer Science (Honours) — Final Year Project
Institution: MIT-World Peace University (MIT-WPU), Pune
Student: Anuja
Output: Final_Project_Presentation.pptx
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# ---------------------------------------------------------
# CONSTANTS & PALETTE
# ---------------------------------------------------------
COLOR_NAVY       = RGBColor(0x1B, 0x36, 0x5D)  # #1B365D - Primary / Headers
COLOR_SLATE_BLUE = RGBColor(0x34, 0x98, 0xDB)  # #3498DB - Accents / Highlights
COLOR_GREEN      = RGBColor(0x2E, 0xCC, 0x71)  # #2ECC71 - Positive / Highlights
COLOR_RED        = RGBColor(0xE7, 0x4C, 0x3C)  # #E74C3C - Negative / Warnings
COLOR_WHITE      = RGBColor(0xFF, 0xFF, 0xFF)  # #FFFFFF - Backgrounds / Text
COLOR_DARK_GRAY  = RGBColor(0x33, 0x33, 0x33)  # #333333 - Body text
COLOR_LIGHT_GRAY = RGBColor(0xF2, 0xF2, 0xF2)  # #F2F2F2 - Alternating table rows
COLOR_CARD_BG    = RGBColor(0xF8, 0xFA, 0xFC)  # #F8FAFC - Card background
COLOR_BORDER     = RGBColor(0xD9, 0xE2, 0xEC)  # #D9E2EC - Card borders
COLOR_MUTED      = RGBColor(0x7F, 0x8C, 0x8D)  # #7F8C8D - Subtitles / captions
COLOR_HIGHLIGHT_BG = RGBColor(0xEA, 0xF2, 0xF8) # #EAF2F8 - Soft blue card fill
COLOR_GREEN_BG   = RGBColor(0xEA, 0xF7, 0xEE)  # #EAF7EE - Soft green card fill
COLOR_RED_BG     = RGBColor(0xFD, 0xED, 0xEC)  # #FDEDEC - Soft red card fill

FONT_FAMILY = "Calibri"

TOTAL_SLIDES = 16

def create_deck():
    prs = Presentation()
    # Set 16:9 Widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]  # Blank slide

    def add_header(slide, title_text, category="CUSTOMER INTELLIGENCE & RISK PROFILING"):
        """Adds top banner bar, category badge, and 28pt Navy slide title."""
        # Top accent bar (Navy / Slate Blue)
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = COLOR_NAVY
        top_bar.line.fill.background()

        # Accent bar right end
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.5), Inches(0), Inches(2.833), Inches(0.08))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = COLOR_SLATE_BLUE
        accent_bar.line.fill.background()

        # Header textbox
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.95))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        # Category tracker
        p_cat = tf.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.name = FONT_FAMILY
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = COLOR_SLATE_BLUE
        p_cat.space_after = Pt(2)

        # Main slide title
        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.name = FONT_FAMILY
        p_title.font.size = Pt(28)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_NAVY

    def add_footer(slide, slide_num):
        """Adds subtle footer with project context and slide number."""
        # Footer divider line
        divider = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.0), Inches(11.733), Inches(0.02))
        divider.fill.solid()
        divider.fill.fore_color.rgb = COLOR_BORDER
        divider.line.fill.background()

        # Left footer: Project & University
        tb_left = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(8.5), Inches(0.35))
        tf_left = tb_left.text_frame
        tf_left.word_wrap = True
        tf_left.margin_left = tf_left.margin_top = tf_left.margin_right = tf_left.margin_bottom = 0
        p_left = tf_left.paragraphs[0]
        p_left.text = "MIT-World Peace University | B.Sc. Computer Science (Honours) — Final Year Project"
        p_left.font.name = FONT_FAMILY
        p_left.font.size = Pt(9.5)
        p_left.font.color.rgb = COLOR_MUTED

        # Right footer: Slide Number
        tb_right = slide.shapes.add_textbox(Inches(9.8), Inches(7.05), Inches(2.733), Inches(0.35))
        tf_right = tb_right.text_frame
        tf_right.word_wrap = True
        tf_right.margin_left = tf_right.margin_top = tf_right.margin_right = tf_right.margin_bottom = 0
        p_right = tf_right.paragraphs[0]
        p_right.alignment = PP_ALIGN.RIGHT
        p_right.text = f"Slide {slide_num} of {TOTAL_SLIDES}"
        p_right.font.name = FONT_FAMILY
        p_right.font.size = Pt(9.5)
        p_right.font.bold = True
        p_right.font.color.rgb = COLOR_SLATE_BLUE

    def create_card(slide, left, top, width, height, bg_color=COLOR_CARD_BG, border_color=COLOR_BORDER):
        """Helper to create a neat container card."""
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # =========================================================================
    # SLIDE 1 — TITLE SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)

    # Decorative background card
    bg_card = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
    bg_card.fill.solid()
    bg_card.fill.fore_color.rgb = COLOR_CARD_BG
    bg_card.line.color.rgb = COLOR_BORDER
    bg_card.line.width = Pt(1.5)

    # Left colored accent stripe
    accent = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.8), Inches(0.2), Inches(5.9))
    accent.fill.solid()
    accent.fill.fore_color.rgb = COLOR_NAVY
    accent.line.fill.background()

    # Title box
    tb = slide1.shapes.add_textbox(Inches(1.5), Inches(1.3), Inches(10.3), Inches(4.8))
    tf = tb.text_frame
    tf.word_wrap = True

    # Pill badge
    p_badge = tf.paragraphs[0]
    p_badge.text = "ACADEMIC FINAL YEAR PROJECT  •  LCA3 END-TERM SUBMISSION"
    p_badge.font.name = FONT_FAMILY
    p_badge.font.size = Pt(11)
    p_badge.font.bold = True
    p_badge.font.color.rgb = COLOR_SLATE_BLUE
    p_badge.space_after = Pt(16)

    # Project Title
    p_title = tf.add_paragraph()
    p_title.text = "Customer Intelligence &\nRisk Profiling Platform"
    p_title.font.name = FONT_FAMILY
    p_title.font.size = Pt(36)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_NAVY
    p_title.space_after = Pt(6)

    # Project Subtitle Domain
    p_sub = tf.add_paragraph()
    p_sub.text = "for Banking Analytics: Predictive Modeling, Explainability (SHAP & LIME), and Business Intelligence"
    p_sub.font.name = FONT_FAMILY
    p_sub.font.size = Pt(16)
    p_sub.font.color.rgb = COLOR_SLATE_BLUE
    p_sub.space_after = Pt(28)

    # Meta Details Card
    meta_box = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(4.5), Inches(10.3), Inches(1.7))
    meta_box.fill.solid()
    meta_box.fill.fore_color.rgb = COLOR_WHITE
    meta_box.line.color.rgb = COLOR_BORDER
    meta_box.line.width = Pt(1)

    tb_meta = slide1.shapes.add_textbox(Inches(1.8), Inches(4.65), Inches(9.7), Inches(1.4))
    tf_m = tb_meta.text_frame
    tf_m.word_wrap = True
    tf_m.margin_left = tf_m.margin_top = tf_m.margin_right = tf_m.margin_bottom = 0

    p_m1 = tf_m.paragraphs[0]
    p_m1.text = "Student: Anuja"
    p_m1.font.name = FONT_FAMILY
    p_m1.font.size = Pt(16)
    p_m1.font.bold = True
    p_m1.font.color.rgb = COLOR_NAVY
    p_m1.space_after = Pt(4)

    p_m2 = tf_m.add_paragraph()
    p_m2.text = "Degree: B.Sc. Computer Science (Honours) — Final Year Project"
    p_m2.font.name = FONT_FAMILY
    p_m2.font.size = Pt(14)
    p_m2.font.color.rgb = COLOR_DARK_GRAY
    p_m2.space_after = Pt(4)

    p_m3 = tf_m.add_paragraph()
    p_m3.text = "Institution: MIT-World Peace University (MIT-WPU), Pune"
    p_m3.font.name = FONT_FAMILY
    p_m3.font.size = Pt(14)
    p_m3.font.bold = True
    p_m3.font.color.rgb = COLOR_SLATE_BLUE

    # =========================================================================
    # SLIDE 2 — PROBLEM STATEMENT
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header(slide2, "Business Problem", "BACKGROUND & MOTIVATION")
    add_footer(slide2, 2)

    # Card 1: Traditional Dilemma (Left)
    create_card(slide2, Inches(0.8), Inches(1.6), Inches(5.65), Inches(4.9), COLOR_RED_BG, RGBColor(0xF5, 0xC6, 0xCB))
    tb_c1 = slide2.shapes.add_textbox(Inches(1.1), Inches(1.8), Inches(5.05), Inches(4.5))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    tf_c1.margin_left = tf_c1.margin_top = tf_c1.margin_right = tf_c1.margin_bottom = 0

    p_c1_h = tf_c1.paragraphs[0]
    p_c1_h.text = "The Traditional Dilemma"
    p_c1_h.font.name = FONT_FAMILY
    p_c1_h.font.size = Pt(20)
    p_c1_h.font.bold = True
    p_c1_h.font.color.rgb = COLOR_RED
    p_c1_h.space_after = Pt(16)

    bullets_c1 = [
        "Banks run large-scale telephone marketing campaigns to promote term deposits.",
        "Traditional approach: Call customers randomly or rely on simplistic demographic filters.",
        "Resulting friction: High call-center operational overhead and severe resource wastage.",
        "Market impact: Low conversion rates accompanied by acute customer fatigue and dissatisfaction."
    ]
    for b in bullets_c1:
        p = tf_c1.add_paragraph()
        p.text = f"•  {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(15.5)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(12)

    # Card 2: Data-Driven Solution (Right)
    create_card(slide2, Inches(6.8), Inches(1.6), Inches(5.733), Inches(4.9), COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF))
    tb_c2 = slide2.shapes.add_textbox(Inches(7.1), Inches(1.8), Inches(5.133), Inches(4.5))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    tf_c2.margin_left = tf_c2.margin_top = tf_c2.margin_right = tf_c2.margin_bottom = 0

    p_c2_h = tf_c2.paragraphs[0]
    p_c2_h.text = "Our Strategic Solution"
    p_c2_h.font.name = FONT_FAMILY
    p_c2_h.font.size = Pt(20)
    p_c2_h.font.bold = True
    p_c2_h.font.color.rgb = COLOR_NAVY
    p_c2_h.space_after = Pt(16)

    bullets_c2 = [
        "Core Project Goal: Identify high-propensity subscribers BEFORE making outbound calls.",
        "Paradigm Shift: Transition from blind cold calling to precision predictive intelligence.",
        "Risk Profiling: Screen customer profiles across financial stability and campaign exposure.",
        "Value Creation: Maximize conversion yield while significantly lowering contact expenditure."
    ]
    for b in bullets_c2:
        p = tf_c2.add_paragraph()
        p.text = f"•  {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(15.5)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(12)

    # =========================================================================
    # SLIDE 3 — WHY THIS MATTERS
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header(slide3, "Business Relevance", "COMMERCIAL & ACADEMIC VALUE")
    add_footer(slide3, 3)

    pillars = [
        ("Financial Impact", "Direct marketing represents a substantial retail banking expense. Every wasted call directly erodes margin; intelligent filtering protects capital.", COLOR_NAVY, COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF)),
        ("Customer Retention", "Repeated unwanted calls generate customer frustration and brand fatigue. Precision outreach preserves brand trust and customer relationships.", COLOR_RED, COLOR_RED_BG, RGBColor(0xF5, 0xC6, 0xCB)),
        ("Conversion Lift", "Data-driven targeting dramatically increases campaign conversion efficiency while simultaneously slashing agent calling volume.", COLOR_GREEN, COLOR_GREEN_BG, RGBColor(0xC3, 0xE6, 0xCB)),
        ("Applied Analytics", "Synthesizes modern customer analytics, machine learning classification, and explainability into an end-to-end production decision framework.", COLOR_SLATE_BLUE, COLOR_CARD_BG, COLOR_BORDER),
    ]

    for idx, (title, desc, color_text, bg_col, b_col) in enumerate(pillars):
        x = Inches(0.8 + idx * 3.0)
        card = create_card(slide3, x, Inches(1.6), Inches(2.75), Inches(3.8), bg_col, b_col)
        tb = slide3.shapes.add_textbox(x + Inches(0.2), Inches(1.85), Inches(2.35), Inches(3.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = f"0{idx+1}"
        p1.font.name = FONT_FAMILY
        p1.font.size = Pt(28)
        p1.font.bold = True
        p1.font.color.rgb = color_text
        p1.space_after = Pt(4)

        p2 = tf.add_paragraph()
        p2.text = title
        p2.font.name = FONT_FAMILY
        p2.font.size = Pt(16)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_NAVY
        p2.space_after = Pt(10)

        p3 = tf.add_paragraph()
        p3.text = desc
        p3.font.name = FONT_FAMILY
        p3.font.size = Pt(13.5)
        p3.font.color.rgb = COLOR_DARK_GRAY

    # Bottom Banner
    banner = create_card(slide3, Inches(0.8), Inches(5.65), Inches(11.733), Inches(0.95), COLOR_NAVY, COLOR_NAVY)
    tb_b = slide3.shapes.add_textbox(Inches(1.1), Inches(5.75), Inches(11.133), Inches(0.75))
    tf_b = tb_b.text_frame
    tf_b.word_wrap = True
    tf_b.margin_left = tf_b.margin_top = tf_b.margin_right = tf_b.margin_bottom = 0
    p_b = tf_b.paragraphs[0]
    p_b.text = "Core Takeaway: Translating statistical learning into tangible commercial ROI and actionable recommendations for banking executive leadership."
    p_b.font.name = FONT_FAMILY
    p_b.font.size = Pt(14)
    p_b.font.bold = True
    p_b.font.color.rgb = COLOR_WHITE

    # =========================================================================
    # SLIDE 4 — PROJECT OBJECTIVES
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header(slide4, "Objectives & Scope", "PROJECT DEFINITION")
    add_footer(slide4, 4)

    # Left Container: In-Scope Objectives
    create_card(slide4, Inches(0.8), Inches(1.5), Inches(7.5), Inches(5.1))
    tb_obj = slide4.shapes.add_textbox(Inches(1.1), Inches(1.75), Inches(6.9), Inches(4.6))
    tf_obj = tb_obj.text_frame
    tf_obj.word_wrap = True
    tf_obj.margin_left = tf_obj.margin_top = tf_obj.margin_right = tf_obj.margin_bottom = 0

    p_oh = tf_obj.paragraphs[0]
    p_oh.text = "Key Project Objectives"
    p_oh.font.name = FONT_FAMILY
    p_oh.font.size = Pt(18)
    p_oh.font.bold = True
    p_oh.font.color.rgb = COLOR_NAVY
    p_oh.space_after = Pt(12)

    objs = [
        "Analyze customer demographics, financial profiles, and campaign history.",
        "Identify high-conviction behavioral patterns distinguishing subscribers from non-subscribers.",
        "Develop and evaluate four classification models to accurately predict deposit uptake.",
        "Deliver model transparency using SHAP (global portfolio) and LIME (local individual).",
        "Formulate data-backed tactical marketing recommendations for campaign teams.",
        "Design a 4-page interactive Power BI dashboard for business stakeholders."
    ]
    for o in objs:
        p = tf_obj.add_paragraph()
        p.text = f"✔  {o}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(10)

    # Right Container: Explicit Scope Exclusions
    create_card(slide4, Inches(8.6), Inches(1.5), Inches(3.933), Inches(5.1), COLOR_RED_BG, RGBColor(0xF5, 0xC6, 0xCB))
    tb_scope = slide4.shapes.add_textbox(Inches(8.85), Inches(1.75), Inches(3.433), Inches(4.6))
    tf_sc = tb_scope.text_frame
    tf_sc.word_wrap = True
    tf_sc.margin_left = tf_sc.margin_top = tf_sc.margin_right = tf_sc.margin_bottom = 0

    p_sh = tf_sc.paragraphs[0]
    p_sh.text = "Explicit Scope Exclusions"
    p_sh.font.name = FONT_FAMILY
    p_sh.font.size = Pt(18)
    p_sh.font.bold = True
    p_sh.font.color.rgb = COLOR_RED
    p_sh.space_after = Pt(14)

    exclusions = [
        ("Not a Fraud Detection Project", "Focus is strictly customer propensity and engagement profiling, not transaction anomaly or AML tracking."),
        ("Not a Customer Churn Project", "Model targets prospective acquisition of term deposits rather than attrition risk."),
        ("Not a Credit Default Scoring Model", "Balances risk indicators against sales conversion without underwriting loan default risk.")
    ]
    for title, note in exclusions:
        p_t = tf_sc.add_paragraph()
        p_t.text = f"✖  {title}"
        p_t.font.name = FONT_FAMILY
        p_t.font.size = Pt(13.5)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_RED
        p_t.space_after = Pt(2)

        p_n = tf_sc.add_paragraph()
        p_n.text = f"    → {note}"
        p_n.font.name = FONT_FAMILY
        p_n.font.size = Pt(12)
        p_n.font.color.rgb = COLOR_DARK_GRAY
        p_n.space_after = Pt(10)

    # =========================================================================
    # SLIDE 5 — DATASET OVERVIEW
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header(slide5, "Dataset: bank.csv", "DATASET & METADATA")
    add_footer(slide5, 5)

    # Table on Left
    table_shape = slide5.shapes.add_table(9, 2, Inches(0.8), Inches(1.5), Inches(8.0), Inches(4.3))
    table = table_shape.table
    table.columns[0].width = Inches(3.0)
    table.columns[1].width = Inches(5.0)

    table_data = [
        ("Property", "Value"),
        ("Source", "Portuguese Retail Bank — Direct Marketing Campaign"),
        ("Records", "11,162 customer interactions"),
        ("Features", "16 input features + 1 target variable"),
        ("Target Variable", "deposit (yes / no) — Binary Classification"),
        ("Yes (Subscribers)", "5,289 (47.4%)"),
        ("No (Non-Subscribers)", "5,873 (52.6%)"),
        ("Missing Values", "0 actual NaN values"),
        ("Duplicate Rows", "0 duplicate rows")
    ]

    for row_idx, (prop, val) in enumerate(table_data):
        for col_idx, text in enumerate([prop, val]):
            cell = table.cell(row_idx, col_idx)
            cell.text = text
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.font.name = FONT_FAMILY
            if row_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLOR_NAVY
                p.font.size = Pt(13)
                p.font.bold = True
                p.font.color.rgb = COLOR_WHITE
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLOR_LIGHT_GRAY if row_idx % 2 == 1 else COLOR_WHITE
                p.font.size = Pt(12)
                p.font.bold = (col_idx == 0)
                p.font.color.rgb = COLOR_DARK_GRAY

    # Right Side Callout Card
    create_card(slide5, Inches(9.1), Inches(1.5), Inches(3.433), Inches(4.3), COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF))
    tb_side = slide5.shapes.add_textbox(Inches(9.3), Inches(1.75), Inches(3.033), Inches(3.8))
    tf_s = tb_side.text_frame
    tf_s.word_wrap = True
    tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0

    p_sh1 = tf_s.paragraphs[0]
    p_sh1.text = "Target Balance Check"
    p_sh1.font.name = FONT_FAMILY
    p_sh1.font.size = Pt(17)
    p_sh1.font.bold = True
    p_sh1.font.color.rgb = COLOR_NAVY
    p_sh1.space_after = Pt(12)

    bullets_side = [
        "Subscribers: 47.4%",
        "Non-Subscribers: 52.6%",
        "Target distribution is naturally well-balanced.",
        "Critical modeling implication: SMOTE or synthetic oversampling is NOT required.",
        "Minimizes distortion of genuine underlying feature distributions."
    ]
    for b in bullets_side:
        p = tf_s.add_paragraph()
        p.text = f"• {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(8)

    # Note card at bottom
    note_box = create_card(slide5, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.75), COLOR_GREEN_BG, RGBColor(0xC3, 0xE6, 0xCB))
    tb_n = slide5.shapes.add_textbox(Inches(1.1), Inches(6.1), Inches(11.133), Inches(0.55))
    tf_n = tb_n.text_frame
    tf_n.word_wrap = True
    tf_n.margin_left = tf_n.margin_top = tf_n.margin_right = tf_n.margin_bottom = 0
    p_n = tf_n.paragraphs[0]
    p_n.text = "Key Insight: Classes are balanced (47.4% vs 52.6%) — Standard evaluation metrics and cross-entropy loss functions operate without synthetic distribution bias."
    p_n.font.name = FONT_FAMILY
    p_n.font.size = Pt(13)
    p_n.font.bold = True
    p_n.font.color.rgb = COLOR_NAVY

    # =========================================================================
    # SLIDE 6 — DATA PREPROCESSING
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header(slide6, "Data Cleaning & Feature Engineering", "DATA PREPARATION")
    add_footer(slide6, 6)

    # Left Container: Feature Engineering
    create_card(slide6, Inches(0.8), Inches(1.5), Inches(6.0), Inches(5.1))
    tb_prep = slide6.shapes.add_textbox(Inches(1.05), Inches(1.75), Inches(5.5), Inches(4.6))
    tf_p = tb_prep.text_frame
    tf_p.word_wrap = True
    tf_p.margin_left = tf_p.margin_top = tf_p.margin_right = tf_p.margin_bottom = 0

    p_ph = tf_p.paragraphs[0]
    p_ph.text = "Feature Transformation & Encoding"
    p_ph.font.name = FONT_FAMILY
    p_ph.font.size = Pt(18)
    p_ph.font.bold = True
    p_ph.font.color.rgb = COLOR_NAVY
    p_ph.space_after = Pt(12)

    prep_bullets = [
        "'Unknown' Values as Informative Categories: Kept distinct rather than imputed (e.g., poutcome='unknown' denotes first-time prospects).",
        "Engineered Feature (was_previously_contacted): Derived binary flag from pdays (-1 indicating new contact).",
        "Age Cohort Segmentation: Binned into Young (18-35), Middle-aged (36-55), Senior (56-70), Elder (71+).",
        "Systematic Feature Encoding: Binary mapping, Ordinal encoding, and One-Hot encoding expanding to 34 model-ready features.",
        "Stratified Scaling: Standardized continuous financial variables for consistent gradient updates."
    ]
    for b in prep_bullets:
        p = tf_p.add_paragraph()
        p.text = f"• {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13.5)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(9)

    # Right Container: Data Leakage Guardrail
    create_card(slide6, Inches(7.1), Inches(1.5), Inches(5.433), Inches(5.1), COLOR_RED_BG, RGBColor(0xF5, 0xC6, 0xCB))
    tb_leak = slide6.shapes.add_textbox(Inches(7.35), Inches(1.75), Inches(4.933), Inches(4.6))
    tf_l = tb_leak.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_top = tf_l.margin_right = tf_l.margin_bottom = 0

    p_lh = tf_l.paragraphs[0]
    p_lh.text = "CRITICAL: Preventing Data Leakage"
    p_lh.font.name = FONT_FAMILY
    p_lh.font.size = Pt(18)
    p_lh.font.bold = True
    p_lh.font.color.rgb = COLOR_RED
    p_lh.space_after = Pt(12)

    leak_items = [
        ("The 'duration' Feature Excluded", "Call duration in seconds is heavily correlated with deposit conversion but was explicitly removed from all predictive models."),
        ("Methodological Rationale", "Call duration is strictly known ONLY AFTER a call concludes. Using it beforehand creates fatal look-ahead bias."),
        ("Realistic Operational Setting", "Bank marketers must prioritize who to call prior to lifting the phone. Retaining duration creates a fictitious 90%+ accuracy that collapses in production."),
        ("Strict Analytical Boundary", "Call duration was strictly analyzed within EDA for duration benchmarks with prominent leak warnings.")
    ]
    for title, note in leak_items:
        p_t = tf_l.add_paragraph()
        p_t.text = f"⚠  {title}"
        p_t.font.name = FONT_FAMILY
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_RED
        p_t.space_after = Pt(2)

        p_n = tf_l.add_paragraph()
        p_n.text = f"    → {note}"
        p_n.font.name = FONT_FAMILY
        p_n.font.size = Pt(12.5)
        p_n.font.color.rgb = COLOR_DARK_GRAY
        p_n.space_after = Pt(8)

    # =========================================================================
    # SLIDE 7 — CUSTOMER INSIGHTS (EDA)
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header(slide7, "Key Customer Insights", "EXPLORATORY DATA ANALYSIS (EDA)")
    add_footer(slide7, 7)

    # Box 1: Demographic Patterns (Left)
    create_card(slide7, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.1))
    tb_c1 = slide7.shapes.add_textbox(Inches(1.05), Inches(1.75), Inches(5.2), Inches(4.6))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    tf_c1.margin_left = tf_c1.margin_top = tf_c1.margin_right = tf_c1.margin_bottom = 0

    p_dh = tf_c1.paragraphs[0]
    p_dh.text = "Demographic Findings & Age U-Curve"
    p_dh.font.name = FONT_FAMILY
    p_dh.font.size = Pt(18)
    p_dh.font.bold = True
    p_dh.font.color.rgb = COLOR_NAVY
    p_dh.space_after = Pt(12)

    demo_bullets = [
        ("The Age U-Curve Phenomenon", "Young (<35) and Senior/Elder (71+) cohorts exhibit the highest willingness to subscribe; Middle-aged (36-55) subscribe least."),
        ("Elder Cohort (71+)", "Outstanding 80.6% subscription rate — high capital preservation preference."),
        ("Students & Retirees", "Students reach 74.7% conversion and Retirees achieve 66.3% conversion."),
        ("Blue-Collar Disparity", "Blue-collar workers convert at only 36.4%, showing lower term liquidity.")
    ]
    for title, note in demo_bullets:
        p = tf_c1.add_paragraph()
        p.text = f"• {title}:"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_NAVY
        p.space_after = Pt(2)

        p_sub = tf_c1.add_paragraph()
        p_sub.text = f"   → {note}"
        p_sub.font.name = FONT_FAMILY
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = COLOR_DARK_GRAY
        p_sub.space_after = Pt(8)

    # Box 2: Financial Profile (Right)
    create_card(slide7, Inches(6.8), Inches(1.5), Inches(5.733), Inches(5.1))
    tb_c2 = slide7.shapes.add_textbox(Inches(7.05), Inches(1.75), Inches(5.233), Inches(4.6))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    tf_c2.margin_left = tf_c2.margin_top = tf_c2.margin_right = tf_c2.margin_bottom = 0

    p_fh = tf_c2.paragraphs[0]
    p_fh.text = "Financial Profile & Balance Liquidity"
    p_fh.font.name = FONT_FAMILY
    p_fh.font.size = Pt(18)
    p_fh.font.bold = True
    p_fh.font.color.rgb = COLOR_NAVY
    p_fh.space_after = Pt(12)

    fin_bullets = [
        ("Average Account Balance Premium", "Subscribers hold an average balance of EUR 1,804 vs EUR 1,280 for non-subscribers (+41% capital buffer)."),
        ("Debt-Free Customers", "Achieve a strong 57.2% subscription rate, having discretionary funds unencumbered by debt service."),
        ("Dual-Loan Burden", "Customers holding both housing and personal loans plunge to only 29.8% conversion."),
        ("Risk Profiling Strategy", "Financial liquidity and lack of existing debt obligations are prime preconditions for term deposit allocation.")
    ]
    for title, note in fin_bullets:
        p = tf_c2.add_paragraph()
        p.text = f"• {title}:"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_NAVY
        p.space_after = Pt(2)

        p_sub = tf_c2.add_paragraph()
        p_sub.text = f"   → {note}"
        p_sub.font.name = FONT_FAMILY
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = COLOR_DARK_GRAY
        p_sub.space_after = Pt(8)

    # =========================================================================
    # SLIDE 8 — CAMPAIGN INSIGHTS (EDA)
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header(slide8, "Campaign Behavior Insights", "EXPLORATORY DATA ANALYSIS (EDA)")
    add_footer(slide8, 8)

    cards_data = [
        ("Contact Saturation", "Sharp drop after 4 contacts", [
            "1 contact yields 54.8% conversion.",
            "6+ contacts drop to only 34.2%.",
            "→ Fatigue sets in rapidly; persistent calling destroys campaign ROI."
        ], COLOR_RED, COLOR_RED_BG, RGBColor(0xF5, 0xC6, 0xCB)),

        ("Seasonal Disparity", "High volume ≠ High efficiency", [
            "March: 86.5% conversion yield.",
            "September: 84.3% | October: 82.1%.",
            "→ May has peak calls (2,824) but only 39.8% conversion (misallocated effort)."
        ], COLOR_NAVY, COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF)),

        ("Prior Campaign Success", "Strongest positive predictive signal", [
            "Previous campaign subscribers convert at 91.3% in current campaign.",
            "Historical response is the #1 lead indicator for term deposit uptake.",
            "→ Must re-engage past responders first."
        ], COLOR_GREEN, COLOR_GREEN_BG, RGBColor(0xC3, 0xE6, 0xCB)),

        ("Channel Effectiveness", "Direct digital touchpoint superiority", [
            "Cellular channel delivers 54.3% conversion.",
            "Unknown contact channels achieve only 22.6%.",
            "→ Verified direct communication channels double marketing conversion."
        ], COLOR_SLATE_BLUE, COLOR_CARD_BG, COLOR_BORDER)
    ]

    for idx, (title, sub, bullets, col_accent, bg_col, b_col) in enumerate(cards_data):
        row = idx // 2
        col = idx % 2
        left = Inches(0.8 + col * 5.95)
        top = Inches(1.5 + row * 2.65)
        create_card(slide8, left, top, Inches(5.78), Inches(2.45), bg_col, b_col)

        tb = slide8.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), Inches(5.38), Inches(2.15))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = title
        p1.font.name = FONT_FAMILY
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = col_accent
        p1.space_after = Pt(2)

        p_sub = tf.add_paragraph()
        p_sub.text = sub.upper()
        p_sub.font.name = FONT_FAMILY
        p_sub.font.size = Pt(10.5)
        p_sub.font.bold = True
        p_sub.font.color.rgb = COLOR_MUTED
        p_sub.space_after = Pt(6)

        for b in bullets:
            p = tf.add_paragraph()
            p.text = f"• {b}"
            p.font.name = FONT_FAMILY
            p.font.size = Pt(12.5)
            p.font.color.rgb = COLOR_DARK_GRAY
            p.space_after = Pt(3)

    # =========================================================================
    # SLIDE 9 — METHODOLOGY
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header(slide9, "End-to-End Project Architecture", "METHODOLOGY & WORKFLOW PIPELINE")
    add_footer(slide9, 9)

    steps = [
        ("Phase 1: Raw Data Ingestion", "11,162 customer records loaded from Portuguese bank marketing campaigns (bank.csv)."),
        ("Phase 2: Cleaning & Engineering", "Exclusion of duration leak; encoding and engineering 34 clean model features."),
        ("Phase 3: Exploratory Analytics", "Uncovered Age U-curve, debt saturation thresholds, and seasonal conversion variances."),
        ("Phase 4: Stratified Train-Test Split", "80/20 balanced split preserving class ratio: 8,929 train / 2,233 test records."),
        ("Phase 5: Multi-Model Benchmark", "Systematic evaluation: Logistic Regression → Decision Tree → Random Forest → XGBoost."),
        ("Phase 6: Multi-Metric Evaluation", "Comprehensive rigor: Accuracy, Precision, Recall, F1-Score, and ROC-AUC metrics."),
        ("Phase 7: Dual Explainability", "Global feature significance via SHAP + individual decision reasoning via LIME."),
        ("Phase 8: Business Intelligence", "Executive Power BI dashboard & actionable 7-point marketing optimization playbook.")
    ]

    # Two-column layout of 4 pipeline stages each with arrows
    for idx, (title, desc) in enumerate(steps):
        col = 0 if idx < 4 else 1
        row = idx % 4
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 1.3)

        card = create_card(slide9, x, y, Inches(5.78), Inches(1.15), COLOR_WHITE, COLOR_BORDER)
        # Left status bar
        accent_color = COLOR_GREEN if idx >= 4 else COLOR_SLATE_BLUE
        st_bar = slide9.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(0.12), Inches(1.15))
        st_bar.fill.solid()
        st_bar.fill.fore_color.rgb = accent_color
        st_bar.line.fill.background()

        tb = slide9.shapes.add_textbox(x + Inches(0.25), y + Inches(0.12), Inches(5.35), Inches(0.9))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = f"{title}"
        p1.font.name = FONT_FAMILY
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_NAVY
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = f"→ {desc}"
        p2.font.name = FONT_FAMILY
        p2.font.size = Pt(12)
        p2.font.color.rgb = COLOR_DARK_GRAY

    # =========================================================================
    # SLIDE 10 — MODEL COMPARISON
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header(slide10, "Model Evaluation Results", "MODEL PERFORMANCE & BENCHMARKING")
    add_footer(slide10, 10)

    # Comparison Table
    table_shape10 = slide10.shapes.add_table(5, 6, Inches(0.8), Inches(1.5), Inches(11.733), Inches(3.3))
    t10 = table_shape10.table
    t10.columns[0].width = Inches(2.933)
    for c in range(1, 6):
        t10.columns[c].width = Inches(1.76)

    table10_data = [
        ["Model", "Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"],
        ["Logistic Regression", "0.6776", "0.6886", "0.5832", "0.6315", "0.7313"],
        ["Decision Tree", "0.6686", "0.8206", "0.3847", "0.5238", "0.7323"],
        ["Random Forest", "0.7147", "0.7539", "0.5907", "0.6624", "0.7770"],
        ["XGBoost (Best)", "0.7385", "0.7718", "0.6361", "0.6974", "0.7898"]
    ]

    for r_idx, row in enumerate(table10_data):
        for c_idx, val in enumerate(row):
            cell = t10.cell(r_idx, c_idx)
            cell.text = val
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.font.name = FONT_FAMILY

            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLOR_NAVY
                p.font.size = Pt(14)
                p.font.bold = True
                p.font.color.rgb = COLOR_WHITE
                p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            elif r_idx == 4:  # XGBoost (Best)
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLOR_GREEN_BG
                p.font.size = Pt(13.5)
                p.font.bold = True
                p.font.color.rgb = COLOR_NAVY
                p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLOR_LIGHT_GRAY if r_idx % 2 == 1 else COLOR_WHITE
                p.font.size = Pt(13)
                p.font.bold = (c_idx == 0)
                p.font.color.rgb = COLOR_DARK_GRAY
                p.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER

    # Bottom Notes
    card_note1 = create_card(slide10, Inches(0.8), Inches(5.1), Inches(5.7), Inches(1.6), COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF))
    tb_n1 = slide10.shapes.add_textbox(Inches(1.05), Inches(5.25), Inches(5.2), Inches(1.3))
    tf_n1 = tb_n1.text_frame
    tf_n1.word_wrap = True
    tf_n1.margin_left = tf_n1.margin_top = tf_n1.margin_right = tf_n1.margin_bottom = 0
    p1 = tf_n1.paragraphs[0]
    p1.text = "Primary Metric: F1-Score"
    p1.font.name = FONT_FAMILY
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_NAVY
    p1.space_after = Pt(4)
    p2 = tf_n1.add_paragraph()
    p2.text = "• F1-Score provides the harmonic mean between Precision and Recall.\n• Balances the cost of wasted outbound calls against lost term deposit revenue."
    p2.font.name = FONT_FAMILY
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_DARK_GRAY

    card_note2 = create_card(slide10, Inches(6.8), Inches(5.1), Inches(5.733), Inches(1.6), COLOR_GREEN_BG, RGBColor(0xC3, 0xE6, 0xCB))
    tb_n2 = slide10.shapes.add_textbox(Inches(7.05), Inches(5.25), Inches(5.233), Inches(1.3))
    tf_n2 = tb_n2.text_frame
    tf_n2.word_wrap = True
    tf_n2.margin_left = tf_n2.margin_top = tf_n2.margin_right = tf_n2.margin_bottom = 0
    p1 = tf_n2.paragraphs[0]
    p1.text = "Champion Model: XGBoost"
    p1.font.name = FONT_FAMILY
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_NAVY
    p1.space_after = Pt(4)
    p2 = tf_n2.add_paragraph()
    p2.text = "• XGBoost outperforms across both F1 (0.6974) and ROC-AUC (0.7898).\n• Highest recall (63.6%) ensures the minimum number of missed deposit opportunities."
    p2.font.name = FONT_FAMILY
    p2.font.size = Pt(13)
    p2.font.color.rgb = COLOR_DARK_GRAY

    # =========================================================================
    # SLIDE 11 — EVALUATION METRICS EXPLAINED
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header(slide11, "Understanding Evaluation Metrics", "THEORETICAL FOUNDATIONS")
    add_footer(slide11, 11)

    metrics = [
        ("Accuracy", "Percentage of all predictions (both Yes and No) that were correct.", "→ Useful baseline, but insufficient alone in unbalanced or cost-asymmetric settings."),
        ("Precision", "Of customers flagged as 'Yes', how many actually subscribed?", "→ High Precision = Fewer wasted call-center hours and reduced operational overhead."),
        ("Recall", "Of all actual subscribers in the portfolio, how many did the model find?", "→ High Recall = Fewer missed conversion opportunities and maximized deposits captured."),
        ("F1-Score", "Harmonic mean of Precision and Recall, measuring optimal balance.", "→ Avoids extreme edge-case models that predict all 'No' or all 'Yes'."),
        ("ROC-AUC", "Discriminative capability: How reliably the model ranks subscribers above non-subscribers.", "→ 0.5 denotes random guessing; 1.0 represents flawless ranking separation (Our XGBoost: 0.7898).")
    ]

    for idx, (name, definition, business_impact) in enumerate(metrics):
        y = Inches(1.45 + idx * 1.05)
        card = create_card(slide11, Inches(0.8), y, Inches(11.733), Inches(0.95), COLOR_CARD_BG, COLOR_BORDER)

        tb = slide11.shapes.add_textbox(Inches(1.05), y + Inches(0.12), Inches(11.233), Inches(0.75))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = f"{name}: "
        p1.font.name = FONT_FAMILY
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_NAVY

        # Add definition inline
        run1 = p1.add_run()
        run1.text = definition
        run1.font.bold = False
        run1.font.color.rgb = COLOR_DARK_GRAY
        p1.space_after = Pt(2)

        p2 = tf.add_paragraph()
        p2.text = business_impact
        p2.font.name = FONT_FAMILY
        p2.font.size = Pt(12)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_SLATE_BLUE

    # Bottom summary box
    summary_box = create_card(slide11, Inches(0.8), Inches(6.25), Inches(11.733), Inches(0.65), COLOR_NAVY, COLOR_NAVY)
    tb_sb = slide11.shapes.add_textbox(Inches(1.05), Inches(6.32), Inches(11.233), Inches(0.5))
    tf_sb = tb_sb.text_frame
    tf_sb.word_wrap = True
    tf_sb.margin_left = tf_sb.margin_top = tf_sb.margin_right = tf_sb.margin_bottom = 0
    p_sb = tf_sb.paragraphs[0]
    p_sb.text = "Why prioritize F1? In banking analytics, wasting calls (low precision) AND missing depositors (low recall) both carry severe financial penalties."
    p_sb.font.name = FONT_FAMILY
    p_sb.font.size = Pt(12.5)
    p_sb.font.bold = True
    p_sb.font.color.rgb = COLOR_WHITE

    # =========================================================================
    # SLIDE 12 — SHAP & LIME EXPLAINABILITY
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header(slide12, "Model Explainability: SHAP & LIME", "TRANSPARENCY & XAI FRAMEWORK")
    add_footer(slide12, 12)

    # Column 1: SHAP (Global Portfolio)
    create_card(slide12, Inches(0.8), Inches(1.5), Inches(5.7), Inches(4.5))
    tb_shap = slide12.shapes.add_textbox(Inches(1.05), Inches(1.7), Inches(5.2), Inches(4.1))
    tf_sh = tb_shap.text_frame
    tf_sh.word_wrap = True
    tf_sh.margin_left = tf_sh.margin_top = tf_sh.margin_right = tf_sh.margin_bottom = 0

    p_s_h = tf_sh.paragraphs[0]
    p_s_h.text = "SHAP: Global Portfolio View"
    p_s_h.font.name = FONT_FAMILY
    p_s_h.font.size = Pt(18)
    p_s_h.font.bold = True
    p_s_h.font.color.rgb = COLOR_NAVY
    p_s_h.space_after = Pt(10)

    shap_bullets = [
        "Theoretical Grounding: Rigorous cooperative game theory (Shapley values).",
        "Portfolio Importance: Quantifies which features drive outcomes across ALL predictions.",
        "Top Ranked Features: month (0.34), prior campaign success (0.27), contact channel (0.24), day (0.22), balance (0.21).",
        "Executive Utility: Answers bank leadership question: 'Which macro levers determine overall retail deposit volume?'"
    ]
    for b in shap_bullets:
        p = tf_sh.add_paragraph()
        p.text = f"• {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(8)

    # Column 2: LIME (Local Individual)
    create_card(slide12, Inches(6.8), Inches(1.5), Inches(5.733), Inches(4.5))
    tb_lime = slide12.shapes.add_textbox(Inches(7.05), Inches(1.7), Inches(5.233), Inches(4.1))
    tf_li = tb_lime.text_frame
    tf_li.word_wrap = True
    tf_li.margin_left = tf_li.margin_top = tf_li.margin_right = tf_li.margin_bottom = 0

    p_l_h = tf_li.paragraphs[0]
    p_l_h.text = "LIME: Local Individual Customer"
    p_l_h.font.name = FONT_FAMILY
    p_l_h.font.size = Pt(18)
    p_l_h.font.bold = True
    p_l_h.font.color.rgb = COLOR_NAVY
    p_l_h.space_after = Pt(10)

    lime_bullets = [
        "Local Surrogate Modeling: Builds sparse linear approximations around ONE specific customer prediction.",
        "Granular Driver Attribution: Highlights exact positive and negative feature pushes for that profile.",
        "Agent Enablement: Equips call-center agents with transparent context: 'THIS prospect is primed due to high balance, no loan, and retiree status.'",
        "Operational Value: Converts complex machine learning into explainable customer conversation scripts."
    ]
    for b in lime_bullets:
        p = tf_li.add_paragraph()
        p.text = f"• {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(8)

    # Bottom Callout: Key Distinction
    bottom_dist = create_card(slide12, Inches(0.8), Inches(6.15), Inches(11.733), Inches(0.75), COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF))
    tb_dist = slide12.shapes.add_textbox(Inches(1.05), Inches(6.25), Inches(11.233), Inches(0.55))
    tf_dist = tb_dist.text_frame
    tf_dist.word_wrap = True
    tf_dist.margin_left = tf_dist.margin_top = tf_dist.margin_right = tf_dist.margin_bottom = 0
    p_dist = tf_dist.paragraphs[0]
    p_dist.text = "Core Distinction: SHAP = Portfolio Strategy & Executive Governance  |  LIME = Individual Tactical Action & Agent Conversation Guidance"
    p_dist.font.name = FONT_FAMILY
    p_dist.font.size = Pt(13.5)
    p_dist.font.bold = True
    p_dist.font.color.rgb = COLOR_NAVY

    # =========================================================================
    # SLIDE 13 — BUSINESS RECOMMENDATIONS
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    add_header(slide13, "Actionable Marketing Recommendations", "STRATEGIC RECOMMENDATIONS")
    add_footer(slide13, 13)

    recs = [
        ("1. Prioritize Past Campaign Responders", "Re-target previous successes first; converts at an outstanding 91.3% with minimal cost.", COLOR_GREEN),
        ("2. Enforce Contact Cap of 4 Calls", "Cap outreach at 4 touches per customer; diminishing returns and customer fatigue escalate sharply beyond.", COLOR_RED),
        ("3. Reallocate Monthly Campaign Budgets", "Shift call-center capacity away from May (lowest conversion: 39.8%) into peak months: March, September, October.", COLOR_NAVY),
        ("4. Tailor Offerings for Elder & Student Segments", "Design custom preservation accounts for retirees (66.3%) and starter savings plans for students (74.7%).", COLOR_SLATE_BLUE),
        ("5. Filter on Debt-Free & High-Balance Profiles", "Focus outbound calls on debt-free customers (57.2% conversion) maintaining balances above EUR 1,500.", COLOR_NAVY),
        ("6. Mandate Verified Cellular Communication", "Prioritize cellular channels (54.3% conversion) and phase out unverified/unknown communication channels (22.6%).", COLOR_SLATE_BLUE),
        ("7. Deploy Model Scoring Before Outreach Waves", "Run XGBoost scoring prior to every campaign wave — restrict calling exclusively to the top deciles of scored prospects.", COLOR_GREEN)
    ]

    for idx, (rec_title, rec_detail, badge_color) in enumerate(recs):
        y = Inches(1.4 + idx * 0.77)
        card = create_card(slide13, Inches(0.8), y, Inches(11.733), Inches(0.70), COLOR_WHITE, COLOR_BORDER)

        # Number pill / accent bar
        bar = slide13.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y, Inches(0.12), Inches(0.70))
        bar.fill.solid()
        bar.fill.fore_color.rgb = badge_color
        bar.line.fill.background()

        tb = slide13.shapes.add_textbox(Inches(1.05), y + Inches(0.08), Inches(11.3), Inches(0.55))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p = tf.paragraphs[0]
        p.text = f"{rec_title}: "
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_NAVY

        run = p.add_run()
        run.text = rec_detail
        run.font.bold = False
        run.font.size = Pt(13)
        run.font.color.rgb = COLOR_DARK_GRAY

    # =========================================================================
    # SLIDE 14 — POWER BI DASHBOARD
    # =========================================================================
    slide14 = prs.slides.add_slide(blank_layout)
    add_header(slide14, "Power BI Dashboard Design", "BUSINESS INTELLIGENCE & VISUALIZATION")
    add_footer(slide14, 14)

    pages = [
        ("Page 1: Customer Overview", [
            "Demographics & job segment breakdown.",
            "Balance distribution and liquidity tiers.",
            "Visual balance verification of target class."
        ]),
        ("Page 2: Subscription Analysis", [
            "Conversion rates binned by job role & age cohort.",
            "Impact of debt status (housing vs personal loans).",
            "Comparative customer balance profiles."
        ]),
        ("Page 3: Campaign Performance", [
            "Monthly call volume vs conversion yield.",
            "Call saturation curve (1 through 10+ touches).",
            "Communication channel efficacy comparison."
        ]),
        ("Page 4: Model & Explainability", [
            "Multi-model performance comparison scorecard.",
            "SHAP global feature importance ranking.",
            "High-propensity target segment filters."
        ])
    ]

    for idx, (p_title, p_bullets) in enumerate(pages):
        col = idx % 2
        row = idx // 2
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 2.3)

        create_card(slide14, x, y, Inches(5.78), Inches(2.1), COLOR_CARD_BG, COLOR_BORDER)
        tb = slide14.shapes.add_textbox(x + Inches(0.2), y + Inches(0.15), Inches(5.38), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = p_title
        p1.font.name = FONT_FAMILY
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_NAVY
        p1.space_after = Pt(6)

        for b in p_bullets:
            p = tf.add_paragraph()
            p.text = f"• {b}"
            p.font.name = FONT_FAMILY
            p.font.size = Pt(12.5)
            p.font.color.rgb = COLOR_DARK_GRAY
            p.space_after = Pt(2)

    # Bottom specs
    spec_card = create_card(slide14, Inches(0.8), Inches(6.15), Inches(11.733), Inches(0.75), COLOR_HIGHLIGHT_BG, RGBColor(0xBD, 0xDA, 0xEF))
    tb_sp = slide14.shapes.add_textbox(Inches(1.05), Inches(6.25), Inches(11.233), Inches(0.55))
    tf_sp = tb_sp.text_frame
    tf_sp.word_wrap = True
    tf_sp.margin_left = tf_sp.margin_top = tf_sp.margin_right = tf_sp.margin_bottom = 0
    p_sp = tf_sp.paragraphs[0]
    p_sp.text = "Data Pipeline: 4 clean CSV extracts with business-friendly nomenclature  |  Comprehensive Dashboard Specification Guide included for reproducible deployment."
    p_sp.font.name = FONT_FAMILY
    p_sp.font.size = Pt(13)
    p_sp.font.bold = True
    p_sp.font.color.rgb = COLOR_NAVY

    # =========================================================================
    # SLIDE 15 — LIMITATIONS & FUTURE SCOPE
    # =========================================================================
    slide15 = prs.slides.add_slide(blank_layout)
    add_header(slide15, "Limitations & Future Work", "CRITICAL EVALUATION & ROADMAP")
    add_footer(slide15, 15)

    # Column 1: Limitations
    create_card(slide15, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.1), COLOR_RED_BG, RGBColor(0xF5, 0xC6, 0xCB))
    tb_lim = slide15.shapes.add_textbox(Inches(1.05), Inches(1.75), Inches(5.2), Inches(4.6))
    tf_lim = tb_lim.text_frame
    tf_lim.word_wrap = True
    tf_lim.margin_left = tf_lim.margin_top = tf_lim.margin_right = tf_lim.margin_bottom = 0

    p_lh = tf_lim.paragraphs[0]
    p_lh.text = "Current Limitations"
    p_lh.font.name = FONT_FAMILY
    p_lh.font.size = Pt(18)
    p_lh.font.bold = True
    p_lh.font.color.rgb = COLOR_RED
    p_lh.space_after = Pt(12)

    limitations = [
        ("Single Financial Institution", "Data reflects a Portuguese retail bank; cultural, macroeconomic, and regional dynamics may limit direct generalization."),
        ("Absence of Cost & Volume Financials", "Dataset omits explicit deposit amounts and call operational costs; exact net dollar ROI cannot be computed."),
        ("Single-Product Scope", "Constrained strictly to term deposit subscriptions; cannot assess multi-product cross-sell potential (e.g., credit cards or wealth products)."),
        ("Probabilistic Model Nature", "Predictions denote likelihood scores, not binding consumer commitments; macroeconomic shifts can alter real-world behavior.")
    ]
    for title, note in limitations:
        p = tf_lim.add_paragraph()
        p.text = f"• {title}:"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_RED
        p.space_after = Pt(2)

        p_sub = tf_lim.add_paragraph()
        p_sub.text = f"   → {note}"
        p_sub.font.name = FONT_FAMILY
        p_sub.font.size = Pt(12.5)
        p_sub.font.color.rgb = COLOR_DARK_GRAY
        p_sub.space_after = Pt(8)

    # Column 2: Future Scope
    create_card(slide15, Inches(6.8), Inches(1.5), Inches(5.733), Inches(5.1), COLOR_GREEN_BG, RGBColor(0xC3, 0xE6, 0xCB))
    tb_fut = slide15.shapes.add_textbox(Inches(7.05), Inches(1.75), Inches(5.233), Inches(4.6))
    tf_fut = tb_fut.text_frame
    tf_fut.word_wrap = True
    tf_fut.margin_left = tf_fut.margin_top = tf_fut.margin_right = tf_fut.margin_bottom = 0

    p_fh = tf_fut.paragraphs[0]
    p_fh.text = "Future Scope & Extensions"
    p_fh.font.name = FONT_FAMILY
    p_fh.font.size = Pt(18)
    p_fh.font.bold = True
    p_fh.font.color.rgb = COLOR_GREEN
    p_fh.space_after = Pt(12)

    futures = [
        ("Real-Time CRM API Integration", "Embed XGBoost scoring engine directly into bank telephony systems (Salesforce / Genesys) for dynamic agent routing."),
        ("Cost-Benefit Optimization Matrix", "Incorporate cost-per-minute and customer lifetime value (LTV) matrices to establish optimal call cutoff thresholds."),
        ("Multi-Product Recommendation Engine", "Extend binary classifier into multi-task recommendation architecture across consumer banking products."),
        ("Production A/B Field Testing", "Conduct randomized champion-challenger campaign trials to empirically quantify revenue lift over random dialing.")
    ]
    for title, note in futures:
        p = tf_fut.add_paragraph()
        p.text = f"• {title}:"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(13.5)
        p.font.bold = True
        p.font.color.rgb = COLOR_NAVY
        p.space_after = Pt(2)

        p_sub = tf_fut.add_paragraph()
        p_sub.text = f"   → {note}"
        p_sub.font.name = FONT_FAMILY
        p_sub.font.size = Pt(12.5)
        p_sub.font.color.rgb = COLOR_DARK_GRAY
        p_sub.space_after = Pt(8)

    # =========================================================================
    # SLIDE 16 — CONCLUSION & THANK YOU
    # =========================================================================
    slide16 = prs.slides.add_slide(blank_layout)
    add_header(slide16, "Conclusion", "PROJECT SUMMARY & CLOSING")
    add_footer(slide16, 16)

    # Left Container: Key Highlights
    create_card(slide16, Inches(0.8), Inches(1.5), Inches(7.5), Inches(5.1))
    tb_con = slide16.shapes.add_textbox(Inches(1.05), Inches(1.7), Inches(7.0), Inches(4.7))
    tf_con = tb_con.text_frame
    tf_con.word_wrap = True
    tf_con.margin_left = tf_con.margin_top = tf_con.margin_right = tf_con.margin_bottom = 0

    p_ch = tf_con.paragraphs[0]
    p_ch.text = "Summary of Completed Work"
    p_ch.font.name = FONT_FAMILY
    p_ch.font.size = Pt(18)
    p_ch.font.bold = True
    p_ch.font.color.rgb = COLOR_NAVY
    p_ch.space_after = Pt(10)

    con_bullets = [
        "Analyzed 11,162 customer records from a real-world bank marketing campaign without data leakage.",
        "Identified key customer and campaign patterns: Age U-curve, 4-call saturation, and seasonal variances.",
        "Engineered 34 model-ready features; benchmarked Logistic Regression, Decision Tree, Random Forest, XGBoost.",
        "XGBoost established as champion model: F1 = 0.6974 and ROC-AUC = 0.7898.",
        "Integrated dual-level explainability: SHAP for executive governance, LIME for frontline agent enablement.",
        "Formulated an actionable 7-point targeting strategy prioritizing past responders, retirees, and affluent clients.",
        "Designed and specified a 4-page interactive Power BI dashboard for business stakeholders."
    ]
    for b in con_bullets:
        p = tf_con.add_paragraph()
        p.text = f"✔  {b}"
        p.font.name = FONT_FAMILY
        p.font.size = Pt(12.8)
        p.font.color.rgb = COLOR_DARK_GRAY
        p.space_after = Pt(6)

    # Key Takeaway Box
    kt_box = create_card(slide16, Inches(1.05), Inches(5.6), Inches(7.0), Inches(0.8), COLOR_NAVY, COLOR_NAVY)
    tb_kt = slide16.shapes.add_textbox(Inches(1.15), Inches(5.65), Inches(6.8), Inches(0.7))
    tf_kt = tb_kt.text_frame
    tf_kt.word_wrap = True
    tf_kt.margin_left = tf_kt.margin_top = tf_kt.margin_right = tf_kt.margin_bottom = 0
    p_kt = tf_kt.paragraphs[0]
    p_kt.text = "Core Takeaway: Data-driven targeting replaces random outreach — higher conversion, lower operational costs, and superior customer experience."
    p_kt.font.name = FONT_FAMILY
    p_kt.font.size = Pt(12)
    p_kt.font.bold = True
    p_kt.font.color.rgb = COLOR_WHITE

    # Right Container: Thank You & Questions
    create_card(slide16, Inches(8.6), Inches(1.5), Inches(3.933), Inches(5.1), COLOR_CARD_BG, COLOR_BORDER)
    tb_ty = slide16.shapes.add_textbox(Inches(8.85), Inches(2.2), Inches(3.433), Inches(4.0))
    tf_ty = tb_ty.text_frame
    tf_ty.word_wrap = True
    tf_ty.margin_left = tf_ty.margin_top = tf_ty.margin_right = tf_ty.margin_bottom = 0

    p_ty1 = tf_ty.paragraphs[0]
    p_ty1.text = "Thank You!"
    p_ty1.font.name = FONT_FAMILY
    p_ty1.font.size = Pt(32)
    p_ty1.font.bold = True
    p_ty1.font.color.rgb = COLOR_NAVY
    p_ty1.space_after = Pt(10)

    p_ty2 = tf_ty.add_paragraph()
    p_ty2.text = "Questions & Discussion"
    p_ty2.font.name = FONT_FAMILY
    p_ty2.font.size = Pt(18)
    p_ty2.font.bold = True
    p_ty2.font.color.rgb = COLOR_SLATE_BLUE
    p_ty2.space_after = Pt(24)

    p_ty3 = tf_ty.add_paragraph()
    p_ty3.text = "Student: Anuja\nB.Sc. Computer Science (Honours)\nMIT-World Peace University, Pune"
    p_ty3.font.name = FONT_FAMILY
    p_ty3.font.size = Pt(13)
    p_ty3.font.color.rgb = COLOR_DARK_GRAY

    # ---------------------------------------------------------
    # SAVE PRESENTATION
    # ---------------------------------------------------------
    output_path = r"c:\Users\anuja\OneDrive\Desktop\Customer_Intelligence_Risk_Profiling\Final_Project_Presentation.pptx"
    prs.save(output_path)
    file_size_kb = os.path.getsize(output_path) / 1024
    print(f"SUCCESS: Generated {output_path} ({file_size_kb:.1f} KB)")

if __name__ == "__main__":
    create_deck()
