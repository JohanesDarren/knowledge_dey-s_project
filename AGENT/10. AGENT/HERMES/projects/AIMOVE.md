# Project — AIMOVE Driver Management System (Tahap 1)

> Added 2026-12-07 by Hermes. Status: proposal submitted, awaiting client response.

## What it is
- Proposal for AIMOVE Driver Management System Tahap 1 (MVP): Android driver app with NFC
  e-toll card reading + HR & Finance dashboard for reconciliation of e-toll receipts vs uang jalan.
- 6-month delivery including field testing, investment Rp 27.000.000.
- Prototype (driver app NFC + admin dashboard) already ~75% running.

## Proposal document
- Source (PDF, generated 2026-12-04 via headless Chrome, 13 pages):
  `/run/media/lindarren/Shared/1. ASET JAGOAI/13. DOCS/AIMOVE/Proposal AIMOVE Tahap 1 - JagoAI.pdf`
- Signed copy (same folder, `(signed)` suffix): signature image stamped on page 10 in the
  "Hormat kami, JagoAI" block above the signature line for Afrisya Dwiky Mauliddinka (CEO).

## Contacts
- Signatory: Afrisya Dwiky Mauliddinka (CEO) — +62 821-1519-0863, jagoai.business@gmail.com, jagoai.dev
- Proposal date: 4 Desember 2026 · valid 30 days

## Key terms (page 10)
- 6-month schedule starts after contract signing + first term payment
- Source code & data rights transfer to company after full payment
- Feature requests outside scope billed separately

## Workflow notes (Hermes)
- PDF stamped with pypdf/reportlab (`pdf_stamp.py`, image mode). Pitfalls hit:
  1. RGBA PNG → convert to RGB on WHITE background first (naive `.convert('RGB')` turns alpha into black).
  2. Measure the actual ink band from pdfplumber line/word coords before choosing x/y —
     the signature gap was only ~45pt tall (rule at y≈386, "JagoAI" text ends y≈432, bottom-origin points).
- Signature image source: WhatsApp PNG from Darren's Downloads (flattened copies in Hermes scratch).
