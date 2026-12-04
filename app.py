import streamlit as st
import pymupdf
import re
import csv
from datetime import datetime

st.set_page_config(page_title="AI Invoice Intelligence", layout="wide")

st.title("AI Invoice Intelligence & Expense Automation")
st.write("Upload an invoice PDF to extract key details using AI.")

uploaded_file = st.file_uploader("Upload Invoice PDF", type=["pdf"])

if uploaded_file is not None:
    st.success("PDF uploaded successfully")
    st.write(uploaded_file.name)

    pdf_bytes = uploaded_file.getvalue()
    doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")

    all_text = ""
    for page in doc:
        all_text += page.get_text()

    st.subheader("Extracted PDF Text")
    st.write(all_text)

    vendor = "Not found"
    invoice_no = "Not found"
    invoice_date = "Not found"
    amount = "Not found"
    gst = "Not found"
    category = "Other"

    vendor_match = re.search(r"(?i)vendor[ ]*:[ ]*(.+)", all_text)
    if vendor_match:
        vendor = vendor_match.group(1).strip()

    invoice_match = re.search(r"(?i)invoice[ ]*no[ ]*:[ ]*([A-Za-z0-9-/]+)", all_text)
    if invoice_match:
        invoice_no = invoice_match.group(1).strip()

    date_match = re.search(r"(?i)date[ ]*:[ ]*([0-9]{2}-[0-9]{2}-[0-9]{4})", all_text)
    if date_match:
        invoice_date = date_match.group(1).strip()

    total_match = re.search(r"(?i)total[ ]*:[ ]*([0-9,]+(?:.[0-9]{1,2})?)", all_text)
    if total_match:
        amount = total_match.group(1).strip()

    gst_match = re.search(r"(?i)gst[ ]*:[ ]*([0-9,]+(?:.[0-9]{1,2})?)", all_text)
    if gst_match:
        gst = gst_match.group(1).strip()

    if re.search(r"(?i)software|saas|subscription", all_text):
        category = "Software"
    elif re.search(r"(?i)travel|hotel|flight", all_text):
        category = "Travel"
    elif re.search(r"(?i)office|stationery|printing", all_text):
        category = "Office"
    elif re.search(r"(?i)internet|hosting|cloud", all_text):
        category = "Internet"

    st.subheader("Extracted Invoice Details")
    st.write("Vendor: " + vendor)
    st.write("Invoice Number: " + invoice_no)
    st.write("Invoice Date: " + invoice_date)
    st.write("Amount: " + amount)
    st.write("GST: " + gst)
    st.write("Category: " + category)

    with open("expenses.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["Uploaded At", "File Name", "Vendor", "Invoice Number", "Invoice Date", "Amount", "GST", "Category"])
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            uploaded_file.name,
            vendor,
            invoice_no,
            invoice_date,
            amount,
            gst,
            category
        ])

    st.success("Invoice details saved to expenses.csv")
