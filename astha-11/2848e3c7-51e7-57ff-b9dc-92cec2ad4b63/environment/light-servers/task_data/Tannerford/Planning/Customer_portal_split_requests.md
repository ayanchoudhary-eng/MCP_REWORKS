# Customer portal: split requests

Tannerford Rail Freight, Customer Services. Updated October 2026.

- Customers on contract and regular terms may agree to a consignment travelling in parts on more than one path.
- The planning office asks by adding one row to the portal requests table in the freight planning base: consignment_id (the consignment), customer (the customer's name) and request (a few words). One row per consignment.
- The customer answers through the portal. The answer is added to the portal answers table in the freight planning base: "Split agreed" or "Split refused", with who answered and when. The portal does not answer by email or chat.
- A customer who does not answer is taken not to have agreed.
