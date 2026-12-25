
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Create PowerPoint presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Professional theme colors
NAVY = RGBColor(17, 32, 58)
BLUE = RGBColor(35, 111, 190)
CYAN = RGBColor(34, 190, 210)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(235, 243, 250)
GREEN = RGBColor(40, 160, 110)

# Background
def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = NAVY
    shape.line.fill.background()

# Text function
def add_text(slide, text, x, y, w, h,
             size=22, color=WHITE, bold=False,
             align=PP_ALIGN.LEFT):

    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )

    frame = box.text_frame
    frame.word_wrap = True

    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.alignment = align
    paragraph.font.name = "Aptos"
    paragraph.font.size = Pt(size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = color

    return box

# Slide heading
def add_title(slide, title, number):
    add_text(slide, title, 0.7, 0.4, 12, 0.6,
             29, WHITE, True)

    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.7), Inches(1.15),
        Inches(1.5), Inches(0.06)
    )

    line.fill.solid()
    line.fill.fore_color.rgb = CYAN
    line.line.fill.background()

    add_text(slide, "COGNISTREAM | SLIDE " + str(number),
             9.5, 7.05, 3.2, 0.25,
             10, CYAN, True, PP_ALIGN.RIGHT)

# Bullet point
def add_bullet(slide, text, y, size=20):
    add_text(slide, "• " + text,
             1.0, y, 11.2, 0.6,
             size, LIGHT)

# Information card
def add_card(slide, x, y, w, h, heading, value):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(29, 49, 78)
    shape.line.color.rgb = CYAN

    add_text(slide, heading, x + 0.1, y + 0.2,
             w - 0.2, 0.4, 15, LIGHT, True,
             PP_ALIGN.CENTER)

    add_text(slide, value, x + 0.1, y + 0.8,
             w - 0.2, 0.6, 26, CYAN, True,
             PP_ALIGN.CENTER)

# ---------------------------------
# SLIDE 1: TITLE
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

add_text(slide, "COGNISTREAM",
         0.8, 1.7, 11.7, 0.9,
         44, CYAN, True, PP_ALIGN.CENTER)

add_text(slide,
         "Developer Flow-State & Cognitive Load Analytics",
         1.0, 2.8, 11.3, 0.8,
         25, WHITE, False, PP_ALIGN.CENTER)

add_text(slide,
         "Python-Based Developer Analytics Application",
         1.0, 3.8, 11.3, 0.5,
         19, LIGHT, False, PP_ALIGN.CENTER)

add_text(slide, "PROJECT DEMONSTRATION",
         1.0, 5.2, 11.3, 0.5,
         21, CYAN, True, PP_ALIGN.CENTER)

add_text(slide, "Presented by: [Your Name] | [College Name]",
         1.0, 6.4, 11.3, 0.4,
         14, LIGHT, False, PP_ALIGN.CENTER)

# ---------------------------------
# SLIDE 2: INTRODUCTION
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Project Introduction", 2)

add_bullet(slide,
    "CogniStream analyzes developer activity and work patterns.", 1.7)

add_bullet(slide,
    "It calculates flow-state performance and cognitive load indicators.", 2.6)

add_bullet(slide,
    "It presents results through an interactive Streamlit dashboard.", 3.5)

add_bullet(slide,
    "FastAPI provides endpoints to retrieve analytics data.", 4.4)

add_bullet(slide,
    "SQLite stores developer analytics records.", 5.3)

# ---------------------------------
# SLIDE 3: PROBLEM STATEMENT
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Problem Statement", 3)

add_bullet(slide,
    "Developer activity data can be difficult to understand.", 1.7)

add_bullet(slide,
    "Frequent task switching and idle time affect work patterns.", 2.6)

add_bullet(slide,
    "Teams need clear indicators of focus and workload.", 3.5)

add_bullet(slide,
    "Raw records do not provide an easy visual summary.", 4.4)

add_text(slide,
    "CogniStream converts activity records into understandable analytics.",
    1.0, 5.7, 11.3, 0.8,
    20, CYAN, True, PP_ALIGN.CENTER)

# ---------------------------------
# SLIDE 4: OBJECTIVES
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Project Objectives", 4)

objectives = [
    "Collect developer activity data.",
    "Clean and validate input data.",
    "Calculate flow-state and cognitive load indicators.",
    "Store analytics in an SQLite database.",
    "Provide analytics through a FastAPI backend.",
    "Visualize results using a Streamlit dashboard."
]

for i, item in enumerate(objectives):
    add_bullet(slide, item, 1.5 + i * 0.8, 19)

# ---------------------------------
# SLIDE 5: TECHNOLOGIES
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Technologies Used", 5)

technologies = [
    ("Python", "Core programming language"),
    ("Pandas and NumPy", "Data processing and calculations"),
    ("Streamlit", "Interactive dashboard"),
    ("FastAPI", "REST API backend"),
    ("SQLite", "Database storage"),
    ("Pytest", "Automated testing"),
    ("Git and GitHub", "Version control and project hosting")
]

for i, item in enumerate(technologies):
    y = 1.45 + i * 0.72

    add_text(slide, item[0],
             1.0, y, 3.0, 0.45,
             19, CYAN, True)

    add_text(slide, item[1],
             4.0, y, 8.0, 0.45,
             18, LIGHT)

# ---------------------------------
# SLIDE 6: ARCHITECTURE
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "System Architecture", 6)

architecture = [
    ("Raw Activity Data", 0.8, 1.7, BLUE),
    ("Preprocessing", 3.4, 1.7, BLUE),
    ("Analytics Engine", 6.0, 1.7, BLUE),
    ("Processed CSV", 8.6, 1.7, GREEN),
    ("SQLite Database", 1.8, 4.0, GREEN),
    ("FastAPI Backend", 5.0, 4.0, GREEN),
    ("Streamlit Dashboard", 8.2, 4.0, CYAN)
]

for label, x, y, color in architecture:

    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y),
        Inches(2.2), Inches(0.9)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = WHITE

    frame = shape.text_frame
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE

    paragraph = frame.paragraphs[0]
    paragraph.text = label
    paragraph.alignment = PP_ALIGN.CENTER
    paragraph.font.size = Pt(14)
    paragraph.font.bold = True
    paragraph.font.color.rgb = WHITE

add_text(slide,
    "The dashboard reads the processed analytics CSV. "
    "The API provides separate database-backed endpoints.",
    0.9, 5.7, 11.5, 0.8,
    16, CYAN, False, PP_ALIGN.CENTER)

# ---------------------------------
# SLIDE 7: DASHBOARD RESULTS
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Interactive Dashboard", 7)

add_card(slide, 0.8, 1.6, 2.7, 1.7,
         "DEVELOPERS", "3")

add_card(slide, 3.8, 1.6, 2.7, 1.7,
         "AVERAGE FLOW", "75.69")

add_card(slide, 6.8, 1.6, 2.7, 1.7,
         "AVERAGE LOAD", "30.13")

add_card(slide, 9.8, 1.6, 2.7, 1.7,
         "TOTAL COMMITS", "11")

add_text(slide, "Flow-State Performance Ranking",
         1.0, 4.0, 10.5, 0.5,
         22, CYAN, True)

add_bullet(slide, "1. D003 - 80.83", 4.8, 18)
add_bullet(slide, "2. D001 - 74.79", 5.5, 18)
add_bullet(slide, "3. D002 - 71.46", 6.2, 18)

# ---------------------------------
# SLIDE 8: API AND DATABASE
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "FastAPI and SQLite Database", 8)

add_bullet(slide,
    "FastAPI provides REST endpoints for analytics.", 1.7)

add_bullet(slide,
    "SQLite stores developer analytics records.", 2.6)

add_bullet(slide,
    "The API supports developer count and analytics retrieval.", 3.5)

add_bullet(slide,
    "Swagger UI provides interactive API documentation.", 4.4)

add_text(slide, "API Documentation: /docs",
         1.0, 5.7, 11.2, 0.6,
         23, CYAN, True, PP_ALIGN.CENTER)

# ---------------------------------
# SLIDE 9: TESTING
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Testing and Validation", 9)

add_card(slide, 1.2, 1.8, 3.5, 2.0,
         "AUTOMATED TESTS", "19")

add_card(slide, 6.0, 1.8, 3.5, 2.0,
         "TEST RESULT", "PASSED")

add_bullet(slide,
    "Pytest validates project functionality.", 4.5, 20)

add_bullet(slide,
    "Tests cover analytics, preprocessing, validation, database and API.",
    5.4, 18)

add_text(slide,
    "Previously verified project test run: 19 passed",
    1.0, 6.4, 11.2, 0.4,
    15, CYAN, True, PP_ALIGN.CENTER)

# ---------------------------------
# SLIDE 10: CONCLUSION
# ---------------------------------
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)
add_title(slide, "Conclusion and Future Enhancements", 10)

add_bullet(slide,
    "CogniStream transforms developer activity into useful analytics.", 1.7)

add_bullet(slide,
    "It combines Python, data processing, visualization and APIs.", 2.6)

add_bullet(slide,
    "Future work: real-time developer activity collection.", 3.5)

add_bullet(slide,
    "Future work: authentication, deployment and richer analytics.", 4.4)

add_text(slide, "THANK YOU",
         1.0, 5.8, 11.2, 0.8,
         35, CYAN, True, PP_ALIGN.CENTER)

# ---------------------------------
# SAVE POWERPOINT
# ---------------------------------
output_file = "presentation/CogniStream_Project_Presentation.pptx"

prs.save(output_file)

print("PowerPoint presentation created successfully!")
print("Saved at:", output_file)
print("Total slides:", len(prs.slides))
