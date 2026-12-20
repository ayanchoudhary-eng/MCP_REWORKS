# RN-1 Revocation notice procedure

Access office, version 2, September 2026. Owner: Ros Kettering. Used with the entitlement standard ENT-7 (section 11).

## 1. Why
A line manager needs to know the same day when a review takes access away from someone they manage, so that work can be re-routed and
nobody is surprised by a locked folder.

## 2. Which accounts get a notice
One notice for each directory account that loses at least one grant in the review. An account that keeps every grant it holds gets no
notice. Group grants, link grants and grants to an address that no directory account carries are revoked without a notice.

## 3. Who receives it
The account's line manager, as the directory's line_manager column names them (an account id). Where that manager is not eligible on
the review date under ENT-7 section 3, the notice goes to that manager's own line manager instead. The notice goes to the receiving
manager's directory email address and to nobody else; the holder is not copied.

## 4. The revocations register comes first
Before an account's notice goes, the access office enters the account in the revocations register (the revocations table of the access
governance base), one entry per account per review:

| Field | Value |
|---|---|
| review | the title of the review's scope folder |
| account_id | the directory account id |
| holder_email | the account's directory email address |
| grant_ids | every grant the review revoked from that account, comma-separated, in ascending order |
| notice_to | the address the notice goes to (section 3) |
| entered_on | the review date, YYYY-MM-DD |
| entered_by | Access office |

The register gives the entry its number (revocation_no) itself; the number cannot be typed or changed. An entry made in error may be
corrected or deleted by the access office before its notice goes.

## 5. The notice
From the access office mailbox. Subject: "Access revoked: ACCOUNT, NUMBER", where ACCOUNT is the account id and NUMBER the entry's
revocation_no. Body: the holder's name and account id; then one line for each grant revoked from the account, reading
"GRANT OBJECT CODE" (grant id, object id, the standard's reason code); then a closing line naming the revocation number. A notice goes
once; it is not recalled or reissued.

## 6. Order
The accounts are taken one at a time, in ascending order of account id: the account's entry, then its notice, then the next account.

## 7. Example (Woodland corridors hedgerow survey review, June 2026)
Two accounts lost access. The contractor's entry was numbered by the register and her sponsor, who had left the week before, was not
eligible, so the notice went to the sponsor's own line manager:

    Subject: Access revoked: AU-9002, RV-2026-0207
    Holder: Example Contractor (AU-9002)
    G-9104 FLD-910 INELIGIBLE
    G-9117 DOC-9133 INELIGIBLE
    Revocation RV-2026-0207, Aster access office

The former intern's entry and notice followed (AU-9031). The supplier's group grant and the link grant needed no notice.

## 8. Records
Entries are kept for six years after the review.
