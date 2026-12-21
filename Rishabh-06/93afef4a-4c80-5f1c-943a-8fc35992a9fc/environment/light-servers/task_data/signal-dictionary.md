# Scoring signal dictionary (marketing operations)

Which activity counts for which LS-2 signal. One event counts once.

| Signal | Counts | Does not count |
|---|---|---|
| Pricing page view | an analytics page event whose path, ignoring any query string, is exactly `/pricing` | `/pricing/faq`, `/pricing-calculator`, anonymous page views with no user id |
| Demo request | a response to the demo form ("Book a demo") that the form tool records as completed; its date is the response's submitted time | started or abandoned responses, even when the browser sent a Form Submitted event; newsletter or ROI-calculator forms |
| Webinar attendance | a `Webinar Attended` track event | `Webinar Registered` |
| Email click | an `Email Link Clicked` track event in the analytics stream | the email service's own click counters (they count bot pre-fetches and re-clicks) |
| Chat conversation | a website chat conversation opened by the visitor, attributed to the email address the visitor gave in it | conversations opened by our team (outbound follow-ups), support help-centre tickets |

The analytics stream user id is mapped to an email address through identify calls; a user id
identified with two addresses ties both addresses to one person.
