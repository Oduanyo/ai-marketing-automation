
def generate_marketing_email(name, company, product, goal):

    features = [
        "Lead management and organization",
        "AI-assisted marketing email drafting",
        "AI-assisted social media content drafting",
        "A workflow that generates email and LinkedIn drafts",
        "Saving generated workflow reports"
    ]

    feature_list = "\n".join(
        f"- {feature}" for feature in features
    )

    email = f"""Subject: Discover the {product}

Dear {name},

I would like to introduce you to the {product}, a prototype
that brings several AI-assisted marketing tools together.

The prototype currently includes:

{feature_list}

Its workflow combines email drafting and LinkedIn content
drafting, with the results saved in a report.

Would you be interested in learning more about the prototype?

Best regards,
Marketing Team"""

    return email
