from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(stats, output_path="report.pdf"):
    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("<b>Mini Data Analyzer Report</b>", styles["Title"]))

    for col, s in stats.items():
        text = f"""
        <b>{col}</b><br/>
        Min: {s['min']}<br/>
        Max: {s['max']}<br/>
        Average: {round(s['avg'], 2)}<br/>
        Median: {s['median']}<br/>
        <br/>
        """
        content.append(Paragraph(text, styles["BodyText"]))

    doc.build(content)
