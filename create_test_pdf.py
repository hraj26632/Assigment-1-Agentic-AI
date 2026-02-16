from reportlab.pdfgen import canvas

def create_dummy_pdf(filename="dummy_policy.pdf"):
    c = canvas.Canvas(filename)
    c.drawString(100, 800, "Historical Document: The Great Reform Act of 1832")
    c.drawString(100, 780, "The main theme of this document is the reform of the electoral system.")
    c.drawString(100, 760, "This document outlines the changes to the electoral system of England and Wales.")
    c.drawString(100, 760, "It was a response to the demands for better representation.")
    c.drawString(100, 740, "Key figures include Lord Grey and the Duke of Wellington.")
    c.drawString(100, 720, "The act disenfranchised rotten boroughs and created new seats for industrial cities.")
    c.drawString(100, 700, "It was a major turning point in the Colonial era politics.")
    c.drawString(100, 680, "Comparison: Viewpoint A argues it was necessary for stability.")
    c.drawString(100, 660, "Viewpoint B argues it did not go far enough for the working class.")
    c.drawString(100, 640, "Social impact: It reduced corruption but kept property qualifications.")
    c.save()
    print(f"Created {filename}")

if __name__ == "__main__":
    create_dummy_pdf()
