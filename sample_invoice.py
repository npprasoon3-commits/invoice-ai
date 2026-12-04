import pymupdf

doc = pymupdf.open()
page = doc.new_page()

page.insert_text((72, 80), "INVOICE", fontsize=20)
page.insert_text((72, 110), "Vendor: Tech Solutions Pvt Ltd")
page.insert_text((72, 130), "Invoice No: INV-2026-001")
page.insert_text((72, 150), "Date: 04-12-2026")
page.insert_text((72, 180), "Item: Software Subscription")
page.insert_text((72, 200), "Amount: 10000")
page.insert_text((72, 220), "GST: 1800")
page.insert_text((72, 240), "Total: 11800")

doc.save("sample_invoice.pdf")
