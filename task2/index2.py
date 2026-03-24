import pandas as pd
from fpdf import FPDF
from datetime import datetime

# ============================================
# STEP 1: READ AND ANALYZE DATA
# ============================================
df = pd.read_csv("students.csv")
df = pd.read_csv(r"D:\intership\task2\students.csv")

total_students = len(df)
avg_math = df["Math"].mean()
avg_science = df["Science"].mean()
avg_english = df["English"].mean()
top_student = df.loc[df[["Math","Science","English"]].mean(axis=1).idxmax(), "Name"]
grade_counts = df["Grade"].value_counts()

print("Data loaded successfully!")
print(df)

# ============================================
# STEP 2: GENERATE PDF REPORT
# ============================================
class PDF(FPDF):
    def header(self):
        self.set_fill_color(220, 53, 69)
        self.rect(0, 0, 210, 25, 'F')
        self.set_font("Helvetica", "B", 18)
        self.set_text_color(255, 255, 255)
        self.cell(0, 25, "Student Performance Report", align="C", ln=True)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"Generated on {datetime.now().strftime('%d-%m-%Y %H:%M')}  |  Page {self.page_no()}", align="C")

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# --- Section: Summary ---
pdf.ln(10)
pdf.set_font("Helvetica", "B", 14)
pdf.set_text_color(220, 53, 69)
pdf.cell(0, 10, "Summary Statistics", ln=True)

pdf.set_draw_color(220, 53, 69)
pdf.set_line_width(0.5)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(4)

pdf.set_font("Helvetica", "", 12)
pdf.set_text_color(0, 0, 0)
stats = [
    ("Total Students", str(total_students)),
    ("Average Math Score", f"{avg_math:.1f}"),
    ("Average Science Score", f"{avg_science:.1f}"),
    ("Average English Score", f"{avg_english:.1f}"),
    ("Top Performing Student", top_student),
]
for label, value in stats:
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(90, 9, label + ":", ln=False)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 9, value, ln=True)

# --- Section: Grade Distribution ---
pdf.ln(6)
pdf.set_font("Helvetica", "B", 14)
pdf.set_text_color(220, 53, 69)
pdf.cell(0, 10, "Grade Distribution", ln=True)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(4)

pdf.set_font("Helvetica", "B", 11)
pdf.set_fill_color(220, 53, 69)
pdf.set_text_color(255, 255, 255)
pdf.cell(50, 9, "Grade", border=1, fill=True)
pdf.cell(50, 9, "No. of Students", border=1, fill=True, ln=True)

pdf.set_font("Helvetica", "", 11)
pdf.set_text_color(0, 0, 0)
fill = False
for grade, count in grade_counts.items():
    pdf.set_fill_color(245, 245, 245) if fill else pdf.set_fill_color(255, 255, 255)
    pdf.cell(50, 9, str(grade), border=1, fill=True)
    pdf.cell(50, 9, str(count), border=1, fill=True, ln=True)
    fill = not fill

# --- Section: Full Student Data Table ---
pdf.ln(6)
pdf.set_font("Helvetica", "B", 14)
pdf.set_text_color(220, 53, 69)
pdf.cell(0, 10, "Student Score Details", ln=True)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(4)

headers = ["Name", "Math", "Science", "English", "Grade"]
col_widths = [50, 30, 35, 35, 30]

pdf.set_font("Helvetica", "B", 11)
pdf.set_fill_color(220, 53, 69)
pdf.set_text_color(255, 255, 255)
for h, w in zip(headers, col_widths):
    pdf.cell(w, 9, h, border=1, fill=True)
pdf.ln()

pdf.set_font("Helvetica", "", 11)
pdf.set_text_color(0, 0, 0)
fill = False
for _, row in df.iterrows():
    pdf.set_fill_color(245, 245, 245) if fill else pdf.set_fill_color(255, 255, 255)
    pdf.cell(50, 9, str(row["Name"]), border=1, fill=True)
    pdf.cell(30, 9, str(row["Math"]), border=1, fill=True)
    pdf.cell(35, 9, str(row["Science"]), border=1, fill=True)
    pdf.cell(35, 9, str(row["English"]), border=1, fill=True)
    pdf.cell(30, 9, str(row["Grade"]), border=1, fill=True, ln=True)
    fill = not fill

# --- Save PDF ---
pdf.output("student_report.pdf")
print("\nDone! Report saved as 'student_report.pdf'")