import fitz

doc = fitz.open()
page = doc.new_page()
text = """BUSINESS CONTRACT AGREEMENT

This Agreement is entered into as of April 1, 2026, between:
Party A: ABC Corporation, incorporated in Delaware.
Party B: XYZ Enterprises, incorporated in California.

1. SERVICES
Party B agrees to provide software development services to Party A for 12 months.

2. PAYMENT TERMS
Party A shall pay Party B $10,000 per month.
Payment is due within 30 days of invoice.
Late payments will incur a penalty of 2% per month on overdue amounts.

3. TERMINATION CLAUSE
Either party may terminate this contract with 30 days written notice.
In case of breach, the non-breaching party may terminate immediately.

4. INTELLECTUAL PROPERTY
All work product shall be the exclusive property of Party A.

5. CONFIDENTIALITY
Party B agrees to keep all information strictly confidential for 5 years.

6. LIABILITY
Maximum liability is capped at total fees paid in the preceding 3 months.

Signed: ABC Corp and XYZ Enterprises - April 1, 2026
"""
page.insert_text((50, 50), text, fontsize=10)
out = r"c:\Users\HP\business contract with ai scanning\sample_contract.pdf"
doc.save(out)
print(f"Sample contract PDF created: {out}")
