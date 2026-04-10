"""
Quick test: start the FastAPI backend and test uploading a sample PDF.
Run with: python test_run.py
"""
import os, sys, json, tempfile, time, subprocess, threading, urllib.request, urllib.error

BACKEND_URL = "http://localhost:8000"

def create_sample_pdf():
    """Create a minimal sample contract PDF using PyMuPDF."""
    import fitz
    doc = fitz.open()
    page = doc.new_page()
    contract_text = """
    BUSINESS CONTRACT AGREEMENT

    This Agreement is entered into as of April 1, 2026, between:
    Party A: ABC Corporation, a company incorporated under the laws of Delaware.
    Party B: XYZ Enterprises, a company incorporated under the laws of California.

    1. SERVICES
    Party B agrees to provide software development services to Party A for a period of 12 months.

    2. PAYMENT TERMS
    Party A shall pay Party B $10,000 per month. Payment is due within 30 days of invoice.
    Late payments will incur a penalty of 2% per month.

    3. TERMINATION CLAUSE
    Either party may terminate this contract with 30 days written notice.
    In case of breach, the non-breaching party may terminate immediately with 5 days notice.

    4. INTELLECTUAL PROPERTY
    All work product created under this agreement shall be the exclusive property of Party A.
    Party B retains no rights to the deliverables upon termination.

    5. CONFIDENTIALITY
    Party B agrees to keep all information related to Party A's business strictly confidential
    for a period of 5 years following the termination of this agreement.

    6. LIMITATION OF LIABILITY
    Neither party shall be liable for indirect, incidental, or consequential damages.
    Maximum liability is capped at the total fees paid in the preceding 3 months.

    Signed:
    ABC Corporation: _____________________ Date: April 1, 2026
    XYZ Enterprises: _____________________ Date: April 1, 2026
    """
    page.insert_text((50, 50), contract_text, fontsize=11)
    pdf_path = os.path.join(os.path.dirname(__file__), "uploads", "sample_contract.pdf")
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
    doc.save(pdf_path)
    doc.close()
    print(f"[+] Sample PDF created: {pdf_path}")
    return pdf_path

def check_server():
    try:
        with urllib.request.urlopen(f"{BACKEND_URL}/", timeout=3) as r:
            return json.loads(r.read())
    except Exception:
        return None

def upload_pdf(pdf_path):
    import urllib.request, urllib.parse
    boundary = "----TestBoundary"
    with open(pdf_path, "rb") as f:
        file_data = f.read()
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{os.path.basename(pdf_path)}"\r\n'
        f"Content-Type: application/pdf\r\n\r\n"
    ).encode() + file_data + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        f"{BACKEND_URL}/upload",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())

def analyze(query, contract_id):
    url = f"{BACKEND_URL}/analyze?query={urllib.parse.quote(query)}&contract_id={contract_id}"
    req = urllib.request.Request(url)
    result = ""
    with urllib.request.urlopen(req, timeout=60) as r:
        result = r.read().decode()
    return result

if __name__ == "__main__":
    print("=" * 60)
    print("Business Contract AI - Backend Test Runner")
    print("=" * 60)

    # 1. Check server is up
    print("\n[1] Checking backend server...")
    status = check_server()
    if not status:
        print("  ERROR: Backend is not running at http://localhost:8000")
        print("  Please start the backend first with:")
        print("  uvicorn main:app --reload --port 8000")
        sys.exit(1)
    print(f"  OK: {status}")

    # 2. Create sample PDF
    print("\n[2] Creating sample contract PDF...")
    pdf_path = create_sample_pdf()

    # 3. Upload PDF
    print("\n[3] Uploading PDF to backend...")
    try:
        upload_result = upload_pdf(pdf_path)
        print(f"  OK: {upload_result}")
        contract_id = upload_result.get("contract_id")
    except Exception as e:
        print(f"  ERROR uploading PDF: {e}")
        sys.exit(1)

    # 4. Analyze the contract
    print("\n[4] Analyzing contract (querying AI)...")
    try:
        queries = [
            "What are the payment terms and penalties?",
            "What are the termination conditions?",
        ]
        for q in queries:
            print(f"\n  Q: {q}")
            answer = analyze(q, contract_id)
            print(f"  A: {answer[:500]}...")
    except Exception as e:
        print(f"  ERROR analyzing contract: {e}")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("ALL TESTS PASSED ✅")
    print("=" * 60)

import urllib.parse
