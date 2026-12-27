# Mareva Skin: Klaviyo flows (demo store)

Demo brand, made up for a portfolio. Prices in USD. No medical or "clinically proven" claims.
Brand voice: warm, simple, short sentences. Sender: "Mareva Skin". Every email has one main button.

## Sign-up form (Klaviyo popup)
- Trigger: after 8 seconds or 40% scroll, once per 7 days; not on cart or checkout.
- Headline: "Get 10% off your first order"
- Text: "Join for simple skincare tips and early access to new products."
- Fields: email. Button: "Get my 10% off". Success: "Check your inbox for your code."
- Adds to list "Newsletter", tag source = popup. Code: WELCOME10 (10% off, one use per customer).

## Flow 1: Welcome series (trigger: added to list "Newsletter")
| # | Wait | Subject | Preview | Content | Button |
|---|---|---|---|---|---|
| 1 | Immediately | Your 10% off is inside | Welcome to Mareva Skin | Thanks for joining. Code WELCOME10. The 3-step morning routine in one picture. | Shop with 10% off |
| 2 | 2 days | The 3-step routine that keeps it simple | Cleanse, brighten, protect | Short guide: which product, when, how much. Link to the bundle. | See the routine |
| 3 | 3 days | Your code ends soon | Last chance for 10% off | Best sellers (serum, sunscreen) + reviews block. Reminder that WELCOME10 is still waiting. | Use my code |
- Flow filter: has placed order zero times since starting this flow (buyers exit).

## Flow 2: Abandoned checkout (trigger: Started Checkout)
| # | Wait | Subject | Preview | Content | Button |
|---|---|---|---|---|---|
| 1 | 1 hour | Did something come up? | Your cart is saved | Dynamic cart block (product image, name, price). Free shipping over $50. | Return to my cart |
| 2 | 24 hours | Still thinking about it? | Questions we often get | 3 short FAQs (skin type, how long a bottle lasts, returns). Dynamic cart block. | Complete my order |
| 3 | 48 hours | 10% off to finish your order | Just for you, for 48 hours | Only if cart value over $30: code COMEBACK10. | Finish checkout |
- Flow filter: placed order zero times since starting this flow.

## Flow 3: Browse abandonment (trigger: Viewed Product)
- 1 email after 4 hours: "Still looking at the {{ event.ProductName }}?" with the viewed product + 2 related products.
- Filters: not in abandoned checkout flow in the last 7 days; has not placed an order since starting.

## Flow 4: Post-purchase (trigger: Placed Order)
| # | Wait | Subject | Content | Button |
|---|---|---|---|---|
| 1 | Immediately (after Shopify's confirmation) | Thank you! Here's how to use your products | How-to per product bought (conditional splits by product). | See how to use it |
| 2 | 10 days | How is your skin feeling? | Review request. | Leave a review |
| 3 | 21 days | Complete your routine | Cross-sell: bought serum but not sunscreen, then show sunscreen; else the bundle. | Shop the routine |
- First-time vs returning buyers: conditional split on "Placed Order count = 1".

## Flow 5: Win-back (trigger: Placed Order, then wait 60 days)
- Filter: has not placed an order in the last 60 days.
- Email 1: "We miss you: 15% off your next order" (code MISSYOU15, 7 days).
- Email 2 (5 days later): "Your 15% ends tomorrow."

## Campaign (one example)
- "The Morning Routine Bundle is back" to Newsletter, excluding anyone who bought the bundle.

## What to screenshot for the portfolio
- Each flow's canvas (triggers, waits, filters, splits).
- One email of each flow on desktop and mobile preview.
- The popup on the store (desktop + phone).
- A test order and test checkout showing the flow triggered (Klaviyo profile activity).
