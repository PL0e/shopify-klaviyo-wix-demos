"""Copy for the 12 Mareva Skin flow emails, and a simple HTML layout for Klaviyo code templates.

Voice: warm, simple, short sentences, one button per email, prices in USD, no medical claims.
Klaviyo template tags used: {{ first_name|default:'there' }}, {% unsubscribe %}, event variables.
"""
STORE = "https://mareva-skin-demo.myshopify.com"

EMAILS = {
    "welcome_1": dict(
        subject="Your 10% off is inside", preview="Welcome to Mareva Skin",
        heading="Welcome to Mareva Skin",
        body=["Hi {{ first_name|default:'there' }}, thanks for joining us.",
              "Here is 10% off your first order. Use code <strong>WELCOME10</strong> at checkout.",
              "Our routine is simple: cleanse, brighten, protect. Three steps, every morning."],
        button=("Shop with 10% off", f"{STORE}/collections/all")),
    "welcome_2": dict(
        subject="The 3-step routine that keeps it simple", preview="Cleanse, brighten, protect",
        heading="Three steps. That's it.",
        body=["1. <strong>Cleanse</strong> with the Gentle Gel Cleanser ($18).",
              "2. <strong>Brighten</strong> with the Vitamin C Brightening Serum ($32).",
              "3. <strong>Protect</strong> with the Daily Mineral Sunscreen SPF 50 ($24).",
              "Get all three in the Morning Routine Bundle for $64 and save $10."],
        button=("See the routine", f"{STORE}/products/morning-routine-bundle")),
    "welcome_3": dict(
        subject="Your code ends soon", preview="Last chance for 10% off",
        heading="Still thinking about it?",
        body=["Your WELCOME10 code is still waiting for you.",
              "Our best sellers: the Vitamin C Brightening Serum, the Daily Mineral Sunscreen SPF 50 and the Morning Routine Bundle."],
        button=("Use my code", f"{STORE}/collections/best-sellers")),
    "checkout_1": dict(
        subject="Did something come up?", preview="Your cart is saved",
        heading="Your cart is saved",
        body=["You left a few things behind. No rush, we kept them for you.",
              "{% for item in event.extra.line_items %}{{ item.title }} x {{ item.quantity }}<br>{% endfor %}",
              "Free US shipping on orders over $50."],
        button=("Return to my cart", "{{ event.extra.checkout_url|default:'" + STORE + "/cart' }}")),
    "checkout_2": dict(
        subject="Still thinking about it?", preview="A few quick answers",
        heading="A few quick answers",
        body=["<strong>Which products are for me?</strong> Start with the Morning Routine Bundle: cleanser, serum and SPF.",
              "<strong>How do I use them?</strong> Cleanse, then serum, then sunscreen as the last step every morning.",
              "<strong>Have another question?</strong> Just reply to this email and we'll help."],
        button=("Complete my order", "{{ event.extra.checkout_url|default:'" + STORE + "/cart' }}")),
    "checkout_3": dict(
        subject="Here is 10% off to finish your order", preview="Just for you",
        heading="10% off, just for you",
        body=["Use code <strong>COMEBACK10</strong> to take 10% off your order (orders over $30)."],
        button=("Finish checkout", "{{ event.extra.checkout_url|default:'" + STORE + "/cart' }}")),
    "browse_1": dict(
        subject="Still looking at the {{ event.ProductName|default:'product' }}?", preview="It's still here for you",
        heading="Still on your mind?",
        body=["You were looking at the <strong>{{ event.ProductName|default:'product' }}</strong>.",
              "Many people pair it with our Daily Mineral Sunscreen SPF 50 and the Gentle Gel Cleanser."],
        button=("Take another look", "{{ event.URL|default:'" + STORE + "' }}")),
    "post_1": dict(
        subject="Thank you! Here is how to use your products", preview="Your simple routine",
        heading="Thank you for your order",
        body=["Here is the order we suggest:",
              "Morning: cleanser, then vitamin C serum, then SPF 50 as the last step.",
              "Evening: cleanser, then moisturizer. Add the Overnight Repair Mask 2 to 3 nights a week."],
        button=("See the full routine", f"{STORE}/collections/morning-routine")),
    "post_2": dict(
        subject="How is your skin feeling?", preview="We'd love to hear from you",
        heading="How is it going?",
        body=["You have had your products for about 10 days.",
              "Reply to this email and tell us how they are working for you. We read every answer."],
        button=("Shop again", f"{STORE}/collections/all")),
    "post_3": dict(
        subject="Complete your routine", preview="The step most people skip",
        heading="Complete your routine",
        body=["Sunscreen is the step most people skip.",
              "The Daily Mineral Sunscreen SPF 50 ($24) is sheer and light, made for every day."],
        button=("Shop the routine", f"{STORE}/products/morning-routine-bundle")),
    "winback_1": dict(
        subject="We miss you: 15% off your next order", preview="It's been a while",
        heading="It's been a while",
        body=["Here is 15% off your next order. Use code <strong>MISSYOU15</strong> at checkout."],
        button=("Shop with 15% off", f"{STORE}/collections/all")),
    "winback_2": dict(
        subject="A little reminder: your 15% off", preview="MISSYOU15 is still waiting",
        heading="A little reminder",
        body=["Your code <strong>MISSYOU15</strong> is still waiting for you."],
        button=("Use my code", f"{STORE}/collections/all")),
}

LAYOUT = """<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{subject}</title></head>
<body style="margin:0;background:#F6F0E8;font-family:Helvetica,Arial,sans-serif;color:#2F2A26;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F6F0E8;"><tr><td align="center" style="padding:32px 16px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:560px;background:#FFFFFF;border-radius:12px;">
<tr><td style="padding:28px 32px 0;font-family:Georgia,serif;font-size:22px;letter-spacing:4px;text-align:center;">MAREVA</td></tr>
<tr><td style="padding:24px 32px 8px;font-size:24px;font-weight:bold;line-height:1.3;">{heading}</td></tr>
{paragraphs}
<tr><td style="padding:16px 32px 32px;"><a href="{url}" style="display:inline-block;background:#2F2A26;color:#FFFFFF;text-decoration:none;padding:14px 24px;border-radius:999px;font-weight:bold;">{button}</a></td></tr>
</table>
<p style="font-size:12px;color:#6B625A;line-height:1.5;max-width:560px;">Mareva Skin is a demo store built for a portfolio.<br>{{{{ organization.full_address }}}}<br>{{% unsubscribe 'Unsubscribe' %}}</p>
</td></tr></table></body></html>"""


def render_html(e):
    paras = "\n".join(f'<tr><td style="padding:6px 32px;font-size:16px;line-height:1.6;">{p}</td></tr>' for p in e["body"])
    return LAYOUT.format(subject=e["subject"], heading=e["heading"], paragraphs=paras, url=e["button"][1], button=e["button"][0])
