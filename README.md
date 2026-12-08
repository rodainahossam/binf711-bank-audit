# NileCrest Bank — Cybersecurity Audit Checklist

**BINF 711 Information Security · Winter 2026 · Instructor: Amr Saber**

An interactive, bilingual (English / العربية) audit checklist for **NileCrest Bank**, a fictional Egyptian commercial bank with retail accounts, debit/credit cards, ATMs, and internet and mobile banking. It has 40 checklist items in 8 functional domains, and each item cites PCI DSS v4.0.1 plus at least one other standard.

## What's inside

| Requirement (project brief) | Where it is |
|---|---|
| ≥ 32 items (8 per student) | 40 items, 10 per team member |
| Functional domains | Access Control & Identity · Physical Security, ATMs & Media · Network Security & CDE Segmentation · Digital Channels, Applications & Endpoints · Cardholder & Customer Data Protection · Cryptography, Keys & Data in Transit · Logging, Monitoring, Incident Response & Recovery · Vulnerability Management, Third Parties & Awareness |
| Template fields | Every item has: Section, Standard & Control, Audit Question, Associated Action Items (incl. enhancements), Risk / Severity (High/Medium/Low), Urgency, Justification |
| Standards | PCI DSS v4.0.1 (requirement number + page), ISO/IEC 27001:2022 Annex A, NIST CSF 2.0, Central Bank of Egypt EG-FinCSF (framework level) |
| Cite the exact section | Each standard chip opens a pop-up with the requirement number, page and original wording, plus a link to the source |
| Prioritised list of unresolved action items | **Priority report** tab: sorted by urgency, then risk, then status. Can be copied as text or CSV, or printed to PDF |
| Bonus: interactive | Items marked *Compliant* hide (with undo), hover and pop-up references, live progress |
| Bonus: English + Arabic | One-click language switch with a full right-to-left layout |

## Team split

| Member | Domains |
|---|---|
| Jana Arfeen | Access Control & Identity (AC-01–05) · Physical Security, ATMs & Media (PH-01–05) |
| Karim Zohdy | Network Security & CDE Segmentation (NW-01–05) · Digital Channels, Applications & Endpoints (AP-01–05) |
| Nour ElKady | Cardholder & Customer Data Protection (DP-01–05) · Cryptography, Keys & Data in Transit (TR-01–05) |
| Rodaina Hossam | Logging, Monitoring, IR & Recovery (MO-01–05) · Vulnerability Management, Third Parties & Awareness (RS-01–05) |

To change the names, edit the `TEAM` constant in `template.html` and run `python3 build.py`.

## Running the grading session

1. Open the **Checklist** tab. For each item, ask the *Audit question* (blue box) and note the TA's answer.
2. Set the status: **Compliant** (the item hides), **Partially met**, or **Not met**. Tick any action items already done.
3. If the TA asks *"which section of the standard?"*, click the standard chip to show the requirement, page and wording.
4. At the end, open **Priority report**: this is the client deliverable, ordered from the most urgent to the least.
5. Use **Standards & scales → Reset session** to clear everything before the real session.

## Verify before grading (important)

The brief gives an automatic zero for even one phantom citation. Each owner should check their 10 items against:

- PCI DSS v4.0.1 (official, free after accepting the licence): https://www.pcisecuritystandards.org/document_library/ (public mirror of the same PDF: https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf)
- NIST CSF 2.0 Core: https://www.nist.gov/document/nist-csf-20-core-withdrawn-csf-11-elements
- ISO/IEC 27001:2022: https://www.iso.org/standard/82875.html

ISO/IEC 27001 is paid, so it is cited by control number and title only. The CBE's EG-FinCSF is given only to supervised banks, so it is cited at framework level with no clause numbers. Don't invent clause numbers for either.

## Editing the content

- `data/items.json` holds the 40 items (EN + AR text, risk, urgency, citations).
- `data/sources.json` holds the standards list and links.
- `template.html` holds the app (UI, logic, styles).
- Run `python3 build.py` after editing to regenerate the single-file `index.html`.
