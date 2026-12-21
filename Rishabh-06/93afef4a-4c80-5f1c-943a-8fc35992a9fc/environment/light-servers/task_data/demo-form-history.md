# Demo form history

- 2026-02-01: "Book a demo" form published (single form id since launch).
- 2026-06-01: newsletter sign-up form split out of the demo form.
- 2026-08-01: ROI calculator lead-capture form added; it is not a demo request.
- 2026-10-19: web engineering found that the browser fires the analytics "Form Submitted" event when
  the visitor presses submit, before server-side validation. Abandoned or rejected submissions
  therefore appear as Form Submitted in the analytics stream. The form tool's completed flag and
  submitted time are the record of a real demo request. Fix scheduled for November.
