from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_margins(15, 15, 15)
pdf.set_auto_page_break(auto=True, margin=15)

pdf.set_font("Helvetica", size=12)

with open("resume.txt", "r") as file:
    for line in file:
        line = line.strip()
        if line:
            pdf.cell(0, 8, text=line, new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.ln(4)

pdf.output("resume.pdf")

print("Resume PDF created successfully!")
