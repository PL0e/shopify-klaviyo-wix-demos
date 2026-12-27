# Shopify + Klaviyo + Wix demos

A Wix coaching site, a Shopify skincare store, and Klaviyo email flows built with code. I made them to show hands-on work with these three platforms.

> **These are demo/portfolio projects with made-up brands, not client work.** Brightpath Money Coaching, Coach Mara Reyes and Mareva Skin are fictional. The reviews on the Wix site are labelled "Sample review". There are no sales, traffic or results numbers here because there are none to report.

---

## 1. Wix: Brightpath Money Coaching

**Live site:** https://glendellsara.wixsite.com/brightpath-money-coa

This is a money coaching website for women. I built it in the Wix Harmony editor, set up the business apps in the Wix dashboard, then fixed the content and structure by hand.

**What I built**
- **Wix Bookings**
  - Free 20-Minute Intro Call
  - 1:1 Money Coaching Session (60 minutes, $90)
  - Budgeting Basics Workshop, a weekly group class on Thursdays, 7–8 PM US Eastern ($25)
- **Wix Stores:** 9 budgeting workbook and planner products
- **Wix Events:** an online workshop with RSVP
- **Wix Blog:** 3 articles
- **Lead form:** a sign-up form for the free monthly budget planner
- **Settings:** US English, USD and US Eastern time

**Clean-up and SEO**
- Menu trimmed to Home, Free Planner, About, Workshops, Blog and Coaching. I removed the auto-generated "Notifications" and "Inquiry Services Page" items.
- One H1 per page, plus alt text on content images.
- The empty testimonials section became 3 short reviews, each labelled "Sample review" and making no income or results claims.
- An honest footer: no fake email address, "Online coaching | US Eastern time", and "Demo website by Glendell Dia".

**Free-plan limit:** the site runs on Wix's free plan. Visitors can see the services, times and products, but online booking and payments need a Wix Business plan.

| Desktop (full page) | Mobile |
|---|---|
| [![Brightpath desktop](screenshots/wix-brightpath-desktop-full.png)](screenshots/wix-brightpath-desktop-full.png) | ![Brightpath mobile](screenshots/wix-brightpath-mobile.png) |

---

## 2. Shopify: Mareva Skin (development store)

**Store:** https://mareva-skin-demo.myshopify.com

Shopify keeps every development store password-protected, so I share the password on request.

**What I built**
- **6 products imported from a CSV.**
  - `shopify-klaviyo/make_products.py` generates `products.csv` in Shopify's import format, with descriptions, prices, SKUs, tags and an SEO title and meta description for each product.
  - The second import added an `Image Src` and `Image Alt Text` to each product, pointing at photos already uploaded to the store's Files library.
- **Product photos:** real-looking, unbranded photos from Unsplash. Credits are in `shopify-klaviyo/images-real/CREDITS.txt`.
- **Morning Routine Bundle:** cleanser + vitamin C serum + SPF 50 for $64, with a compare-at price of $74 to show the $10 saving.
- **3 smart collections** filled automatically by product tag: Morning Routine, Evening Routine and Best Sellers.
- **Discount codes:**
  - `WELCOME10`: 10% off, once per customer.
  - `COMEBACK10`: 10% off, $30 minimum.
  - `MISSYOU15`: 15% off.
- **Home page** on the Horizon theme, set up with Shopify's Sidekick:
  - announcement bar;
  - hero linking to the Morning Routine collection;
  - Best Sellers;
  - featured bundle;
  - email signup.
- **Store settings:** currency changed to USD.

![Mareva Skin product photos](screenshots/shopify-product-photos.jpg)

---

## 3. Klaviyo: flows built with the API

The Shopify store is connected to Klaviyo. I build the email flows with a Python script, not by clicking them together, so they're repeatable and easy to review.

- `klaviyo/emails.py`: the copy for 12 emails and a simple responsive HTML layout. It uses Klaviyo template tags such as `{{ first_name }}`, the checkout line items, the viewed product name, `{% unsubscribe %}` and the store address.
- `klaviyo/build_flows.py`: calls the Klaviyo API (revision `2026-10-15`).
  1. Looks up the Newsletter list ID and the `Started Checkout`, `Viewed Product` and `Placed Order` metric IDs.
  2. Creates each email as a code template: `POST /api/templates` with `editor_type: CODE`.
  3. Creates each flow with `POST /api/flows` and a `definition` made of a list or metric trigger, then `time-delay` and `send-email` actions linked in order.
- **Exit rules:**
  - Welcome, checkout and browse flows use a `profile_filter`: *Placed Order count = 0 since flow start*, so people leave the flow once they buy.
  - Win-back emails use `additional_filters`: *no order in the last 59 / 64 days*.
- **Drafts only:** every email action is created with `status: "draft"`. Nothing goes live and nothing is sent.

| Flow | Trigger | Emails |
|---|---|---|
| Welcome Series | Added to Newsletter list | 3 emails: immediately, +2 days, +3 days (code `WELCOME10`) |
| Abandoned Checkout | Started Checkout | 3 emails: 1 hour, 24 hours, 48 hours; the 3rd offers `COMEBACK10` |
| Browse Abandonment | Viewed Product | 1 email after 4 hours |
| Post-purchase | Placed Order | 3 emails: how-to (day 0), check-in (day 10), cross-sell (day 21) |
| Win-back | Placed Order | 60 days later (`MISSYOU15`), then a reminder 5 days later |

**How to run it**
```bash
cd klaviyo
pip install -r requirements.txt
cp .env.example .env          # paste your private API key into .env (never commit it)
python build_flows.py --dry-run   # writes the request bodies and email HTML to out/, calls nothing
python build_flows.py             # creates the templates and draft flows in your account
```
The private API key needs these scopes: `flows:write`, `templates:write`, `lists:read` and `metrics:read`.

| Welcome email 1 | Welcome email 2 | Abandoned checkout 1 | Post-purchase 1 |
|---|---|---|---|
| ![](screenshots/klaviyo-email-welcome_1.png) | ![](screenshots/klaviyo-email-welcome_2.png) | ![](screenshots/klaviyo-email-checkout_1.png) | ![](screenshots/klaviyo-email-post_1.png) |

Previews of all 12 emails are in `screenshots/`. The Klaviyo tags there are filled with sample values.

---

## 4. Tools and scripts

- `shots/screenshot_site.py`: full-page desktop and mobile screenshots of a live site with Playwright, using the local Chrome.
- `shots/screenshot_emails.py`: renders the email templates to PNG previews.
- `wix/wix-site-plan.md`: the original Wix site plan (pages, SEO titles, features).
- `shopify-klaviyo/klaviyo-flows.md`: the original flow plan the code was built from.

```bash
pip install -r requirements.txt
python -m playwright install chromium   # only if you don't use a local Chrome
```

---

Built by Glendell Dia, a web developer and SEO/GEO specialist in Cebu, Philippines. Portfolio: https://pl0e.github.io/portfolio-site/
