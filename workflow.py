
from datetime import datetime
from pathlib import Path

from email_agent import generate_marketing_email
from content_agent import generate_content


def run_marketing_workflow(
    lead,
    product,
    email_goal,
    audience,
    key_points
):
    """
    Run the email and social content agents
    for one selected marketing lead.
    """

    lead_name = lead[1]
    lead_email = lead[2]
    lead_company = lead[3] or "Not specified"

    print("Starting marketing workflow...")

    # Step 1: Generate personalized email
    email_draft = generate_marketing_email(
        lead_name,
        lead_company,
        product,
        email_goal
    )

    print("Email draft generated.")

    # Step 2: Generate LinkedIn content
    social_content = generate_content(
        "LinkedIn post",
        product,
        audience,
        "Professional and friendly",
        key_points
    )

    print("LinkedIn content generated.")

    # Step 3: Prepare workflow results
    results = {
        "lead_name": lead_name,
        "lead_email": lead_email,
        "product": product,
        "email_draft": email_draft,
        "social_content": social_content
    }

    # Step 4: Save results in the reports folder
    reports_folder = Path("reports")
    reports_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_path = reports_folder / f"workflow_{timestamp}.txt"

    with open(report_path, "w", encoding="utf-8") as report:
        report.write("AI MARKETING WORKFLOW REPORT\n")
        report.write("=" * 40 + "\n\n")

        report.write(f"Date: {datetime.now()}\n")
        report.write(f"Lead: {lead_name}\n")
        report.write(f"Email: {lead_email}\n")
        report.write(f"Company: {lead_company}\n")
        report.write(f"Product: {product}\n\n")

        report.write("EMAIL MARKETING DRAFT\n")
        report.write("-" * 40 + "\n")
        report.write(email_draft + "\n\n")

        report.write("LINKEDIN CONTENT DRAFT\n")
        report.write("-" * 40 + "\n")
        report.write(social_content + "\n")

    results["report_path"] = str(report_path)

    print("Workflow completed.")

    return results
