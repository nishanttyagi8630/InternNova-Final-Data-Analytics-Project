import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(23, 37, 84)
BLUE = RGBColor(37, 99, 235)
DARK = RGBColor(31, 41, 55)
MUTED = RGBColor(107, 114, 128)

def add_header(slide, title_text):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = NAVY

def add_bullets(slide, items, left=0.7, top=1.3, width=5.6, height=5.5, size=16):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    for i, text in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"• {text}"
        p.font.size = Pt(size)
        p.font.color.rgb = DARK
        p.space_after = Pt(14)

# Slide 1: Title Slide
s1 = prs.slides.add_slide(prs.slide_layouts[6])
t_box = s1.shapes.add_textbox(Inches(1), Inches(2.2), Inches(11.3), Inches(1.5))
p1 = t_box.text_frame.paragraphs[0]
p1.text = "E-Commerce Sales & Profitability Analytics"
p1.font.size = Pt(40)
p1.font.bold = True
p1.font.color.rgb = NAVY

sub_box = s1.shapes.add_textbox(Inches(1), Inches(3.8), Inches(11.3), Inches(1.8))
tf_sub = sub_box.text_frame
p2 = tf_sub.paragraphs[0]
p2.text = "End-to-End Capstone Project | Python, EDA & Power BI"
p2.font.size = Pt(20)
p2.font.color.rgb = BLUE
p3 = tf_sub.add_paragraph()
p3.text = "\nPresented by: Nishant Tyagi | Data Analytics Intern"
p3.font.size = Pt(16)
p3.font.color.rgb = MUTED

# Slide 2: Overview & Data Cleaning
s2 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(s2, "1. Project Overview & Data Preparation")
add_bullets(s2, [
    "Objective: Evaluate revenue drivers, profit margins, regional share, and payment trends.",
    "Raw Data: 520 records across 9 columns (Jan 2025 – Nov 2025).",
    "Deduplication: Removed 20 duplicate Order_ID entries, leaving 500 unique orders.",
    "Imputation: Filled missing values using mode (Region), median (Quantity), and mean (Rating).",
    "Feature Engineering: Created Gross_Sales, Discount_Amount, Net_Revenue, Profit, and Month."
], width=11.8, size=18)

# Slide 3: EDA Findings
s3 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(s3, "2. Exploratory Data Analysis (EDA)")
add_bullets(s3, [
    "Total Net Revenue: 7.06M INR | Total Profit: 2.17M INR (~30.7% margin).",
    "Strong positive correlation between Net Revenue and Profit (r = 0.93).",
    "Unit Price strongly influences Net Revenue (r = 0.85).",
    "IQR Outlier Analysis: Detected 46 high-value bulk orders above 44,155 INR."
], width=5.6, size=16)
if os.path.exists("charts/05_correlation_heatmap.png"):
    s3.shapes.add_picture("charts/05_correlation_heatmap.png", Inches(6.6), Inches(1.3), width=Inches(6.0))

# Slide 4: Category & Regional Charts
s4 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(s4, "3. Category & Regional Performance")
if os.path.exists("charts/01_category_revenue_profit.png"):
    s4.shapes.add_picture("charts/01_category_revenue_profit.png", Inches(0.6), Inches(1.4), width=Inches(6.1))
if os.path.exists("charts/03_region_sales_share.png"):
    s4.shapes.add_picture("charts/03_region_sales_share.png", Inches(7.1), Inches(1.3), width=Inches(5.5))

# Slide 5: Interactive Power BI Dashboard
s5 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(s5, "4. Interactive Power BI Executive Dashboard")
pbi_img = "charts/powerbi_dashboard.png" if os.path.exists("charts/powerbi_dashboard.png") else "charts/charts_powerbi_dashboard.png"
if os.path.exists(pbi_img):
    s5.shapes.add_picture(pbi_img, Inches(0.8), Inches(1.2), width=Inches(11.7))

# Slide 6: Insights & Recommendations
s6 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(s6, "5. Key Insights & Business Recommendations")
add_bullets(s6, [
    "Insight 1: Electronics leads top-line revenue, while Books & Beauty give higher profit margins.",
    "Insight 2: East region leads with 31.32% revenue share; South trails at 19.68%.",
    "Insight 3: July & September saw peak sales; Debit Card & UPI dominate payment volume.",
    "Recommendation 1: Bundle high-margin Beauty/Books items with Electronics to boost profit.",
    "Recommendation 2: Run targeted promotional campaigns in South region and slower months."
], width=11.8, size=17)

os.makedirs("dashboard_and_ppt", exist_ok=True)
out_path = "dashboard_and_ppt/Final_Project_Presentation.pptx"
prs.save(out_path)
print("Presentation saved successfully at:", out_path)
