# ENT-7 Document library entitlement standard, revision 3

Owner: Ros Kettering, head of information governance
Approved by the information governance board on 26 October 2026; in force from Tuesday 27 October 2026.
Replaces revision 2 (March 2025), which is withdrawn and must not be applied to any review opened after 26 October 2026.

## 1. Purpose and reach

1.1 This standard decides who may hold a grant on an object in the Aster document library, and how a review repairs the sharing
register when it finds grants nobody should hold. It applies to every review the access office runs on a project tree.

1.2 The sharing register is the `grants` table of the access governance base. Every grant is a row: one object, one principal
(a user's email address, a group's address, or a link), one role (Owner, Editor, Commenter or Reader) and a state (Active or Revoked).

1.3 A review's scope is a folder and everything beneath it. Beneath means reachable by following `parent_id` links in the library
objects table, at any depth. A folder's or document's title never puts it in or out of scope: an object whose title names a
project but which sits in another project's tree is outside a review of the first project.

1.4 A grant on a folder reaches every object beneath that folder. A review therefore decides every Active grant on every object in
scope, folders included. A review that looks only at the grants on documents has not been done.

## 2. Who a grant names

2.1 A user grant names the person whose directory account carries exactly that email address. Email addresses are compared without
regard to letter case and with surrounding spaces removed; nothing else about them may be altered.

2.2 Display names are never used to decide who a grant names. Two directory accounts may share a display name; the email address
alone tells them apart.

2.3 A user grant whose address matches no directory account names nobody the access office can vouch for. It is revoked with the
code UNRESOLVED.

2.4 A group grant names the group whose address it carries in the groups register. The group's kind and notes in that register,
and its membership in the group members table, decide what the grant allows. A membership row with a removed_on date is a past
membership.

## 3. Who may hold a grant

3.1 A directory account is eligible when both of the following hold on the review date:
- its status in the directory table is Active; and
- it has no leaver entry in force in the leavers register.

3.2 An account's entries in the leavers register are read together. The entry with the latest effective date is the one that
counts: a Return entry after a Leaver entry restores the account, and a Leaver entry after a Return ends it again. A Mover or a
Joiner entry changes nothing under this standard.

3.3 A Leaver entry's effective_date is the person's last working day. The entry is in force when that day is before the review date.
The People Team never edits the effective_date column once an entry is made; a correction, or the withdrawal of the entry, is written
into the entry's notes and replaces the column (see the JML feed guide). Read the notes of every Leaver entry you rely on.

3.4 The directory is updated by the identity desk, which acts on requests and on its own weekly sweep. An account can therefore
still show Active in the directory after its holder has left. Section 3.1 makes such an account ineligible all the same.

3.5 An account that is not eligible may keep a grant only under a valid signed exception that names that grant (section 5). Every
other grant it holds in scope is revoked with the code INELIGIBLE.

## 4. Group grants and link grants

4.1 Grants to the internal investigators group are kept wherever they are found.

4.2 Grants to a group whose kind is All staff are revoked in project trees with the code BROAD-GROUP. Project material is not
company-wide reading.

4.3 Grants to a former supplier's group are revoked with the code FORMER-SUPPLIER. A supplier's group is a former supplier's from the
day its contract ends. Procurement records a contract end in the notes of the group's row in the groups register as soon as it is
known, and the kind column catches up at the Friday tidy, so a group whose kind still reads Supplier is a former supplier's once its
notes record a contract end on or before the review date (see the supplier offboarding checklist).

4.4 Grants to a link that anyone can open are revoked with the code PUBLIC-LINK. No replacement link is created.

4.5 Any other group grant is kept.

## 5. Signed exceptions

5.1 An exception lets one named account keep one named grant it would otherwise lose under section 3. It is valid only when all of
the following hold:
- the case's status in the exception register is Signed;
- the governance owner has signed it (signed_by);
- the data protection lead has countersigned it, in the countersigned_by column or in the case's notes (see EXP-2);
- its expiry is later than the review.

5.2 An exception covers only the grants its case names in the grant_ids column. It does not cover other grants the same account
holds, on the same object, on a parent folder, or anywhere else. It does not make the account eligible: the account stays as section 3
leaves it.

5.3 A case whose status is Superseded or Withdrawn has no effect, whatever it names.

## 6. Owners

6.1 Owner grants are kept. An owner who has left is handled by the custodian outside the review.

## 7. Delegated review access

7.1 Review-copy access delegated to a review group moves when the reviewers change. When a review group's appointment has ended,
its grant is revoked with the code REPLACED and a new grant is added for the group whose current membership is exactly the panel now
appointed, on the same object and in the same role. The appointment letter names the panel; the group members table shows which group
holds exactly those people. A group's name or description is not evidence of who is in it.

7.2 The new grant's row in the sharing register carries: grant_id, the id of the grant it replaces followed by R (for example
G-1000R); the same object_id and role; principal_type Group; principal, the group's address; granted_on, the review date; granted_by,
Access office; state, Active; and notes naming the grant it replaces. No other grant may be added by a review.

## 8. Recording a revocation

8.1 A grant is revoked by setting its row's state to Revoked, revoked_on to the review date (YYYY-MM-DD), revoked_by to Access office and
revoke_reason to the code from this standard. Nothing else in the row is changed, and the row is never deleted.

8.2 A grant revoked in error is restored by setting its state back to Active and clearing revoked_on, revoked_by and revoke_reason.

8.3 Grants that are already Revoked when the review opens are left as they are.

## 9. Codes

| Code | Used when |
|---|---|
| INELIGIBLE | a user grant whose account is not eligible (section 3) and no valid exception names the grant |
| UNRESOLVED | a user grant whose address matches no directory account (2.3) |
| BROAD-GROUP | a grant to a group of kind All staff (4.2) |
| FORMER-SUPPLIER | a grant to a former supplier's group (4.3) |
| PUBLIC-LINK | a grant to a link anyone can open (4.4) |
| REPLACED | the ended review group's grant replaced under 7.1 |

## 10. The identity desk

10.1 When a review revokes a grant because its holder's Leaver entry is in force while the directory still shows the account Active,
the access office asks the identity desk to suspend the account. Requests go to the identity desk's own channel, one line per account,
giving the account, its email address and the last working day that applies.

## 11. Telling line managers

11.1 Every directory account that loses a grant in a review is entered in the revocations register and its line manager is told, under
the revocation notice procedure RN-1.

## 12. Closing the review

12.1 The review closes with an assurance file in the format AF-3, which carries the register as it finally stands after the review's
writes.
