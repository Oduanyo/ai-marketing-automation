
import streamlit as st
import csv
import io

from database import (
    initialize_database,
    add_lead,
    get_all_leads,
    update_lead_status,
    save_email_approval,
    get_email_approvals,
    save_workflow_approval,
    get_workflow_approvals
)

from email_agent import generate_marketing_email
from content_agent import generate_content
from workflow import run_marketing_workflow


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AI Marketing Automation Toolkit",
    page_icon="📈",
    layout="wide"
)

initialize_database()

st.title("📈 AI Marketing Automation Toolkit")

st.write(
    "A local prototype for lead management, "
    "AI-assisted marketing content and workflow automation."
)


# LOAD LEADS

leads = get_all_leads()

total_leads = len(leads)
new_leads = sum(1 for lead in leads if lead[4] == "New")
contacted_leads = sum(1 for lead in leads if lead[4] == "Contacted")


# DASHBOARD METRICS

col1, col2, col3 = st.columns(3)

col1.metric("Total Leads", total_leads)
col2.metric("New Leads", new_leads)
col3.metric("Contacted Leads", contacted_leads)

st.divider()


# LEAD MANAGEMENT

st.header("👥 Lead Management")

with st.expander("➕ Add a New Lead"):

    with st.form("add_lead_form"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        company = st.text_input("Company")

        submitted = st.form_submit_button("Add Lead")

        if submitted:

            if not name.strip() or not email.strip():
                st.error("Name and email are required.")

            elif "@" not in email or "." not in email.split("@")[-1]:
                st.error("Please enter a valid email address.")

            else:
                add_lead(name.strip(), email.strip(), company.strip())
                st.success("Lead added successfully!")
                st.rerun()


if leads:

    st.subheader("Saved Leads")

    st.table([
        {
            "ID": lead[0],
            "Name": lead[1],
            "Email": lead[2],
            "Company": lead[3],
            "Status": lead[4]
        }
        for lead in leads
    ])

    csv_buffer = io.StringIO()
    csv_writer = csv.writer(csv_buffer)

    csv_writer.writerow(["ID", "Name", "Email", "Company", "Status"])

    for lead in leads:
        csv_writer.writerow(lead)

    st.download_button(
        "📥 Download Leads as CSV",
        data=csv_buffer.getvalue().encode("utf-8"),
        file_name="marketing_leads.csv",
        mime="text/csv"
    )

    st.subheader("Update Lead Status")

    lead_options = {
        f"{lead[1]} ({lead[2]}) - ID {lead[0]}": lead[0]
        for lead in leads
    }

    selected_lead = st.selectbox(
        "Select a lead",
        options=list(lead_options.keys())
    )

    new_status = st.selectbox(
        "Choose status",
        ["New", "Contacted", "Qualified", "Converted", "Lost"]
    )

    if st.button("Update Status"):

        update_lead_status(
            lead_options[selected_lead],
            new_status
        )

        st.success("Lead status updated!")
        st.rerun()

else:
    st.info("No leads yet. Add your first lead.")


st.divider()


# EMAIL MARKETING AGENT

st.header("✉️ AI Email Marketing Agent")

if leads:

    email_lead_options = {
        f"{lead[1]} ({lead[2]})": lead
        for lead in leads
    }

    selected_email_lead = st.selectbox(
        "Choose a recipient",
        options=list(email_lead_options.keys()),
        key="email_recipient"
    )

    email_lead = email_lead_options[selected_email_lead]

    email_product = st.text_input(
        "Product or service",
        value="AI Marketing Automation Toolkit",
        key="email_product"
    )

    email_goal = st.text_area(
        "Email goal",
        value="Introduce the toolkit and invite the recipient to learn more.",
        key="email_goal"
    )

    if st.button("✨ Generate Marketing Email"):

        if not email_product.strip() or not email_goal.strip():
            st.warning("Please complete the product and email goal.")

        else:

            email_draft = generate_marketing_email(
                email_lead[1],
                email_lead[3] or "Not specified",
                email_product,
                email_goal
            )

            st.session_state["email_draft"] = email_draft
            st.session_state["editable_email_draft"] = email_draft
            st.session_state["email_approval"] = False
            st.session_state["email_saved_as_approved"] = False
            st.session_state["approved_email_content"] = None

    if "email_draft" in st.session_state:

        st.subheader("Generated Email Draft")

        st.text_area(
            "Review and edit your email",
            height=300,
            key="editable_email_draft"
        )

        st.caption(
            "Review the email before using it. "
            "This prototype does not send emails."
        )

        st.subheader("✅ Email Approval")

        email_approved = st.checkbox(
            "I have reviewed this email and approve this draft.",
            key="email_approval"
        )

        current_email = st.session_state["editable_email_draft"]

        if email_approved:

            if not current_email.strip():
                st.error("The email draft cannot be empty.")

            elif not st.session_state.get("email_saved_as_approved", False):

                save_email_approval(
                    email_lead[0],
                    current_email,
                    "Approved"
                )

                st.session_state["email_saved_as_approved"] = True
                st.session_state["approved_email_content"] = current_email

                st.success("Email draft approved and saved to the database.")

            elif current_email != st.session_state.get("approved_email_content"):

                st.warning(
                    "The email has changed since approval. "
                    "Generate a new draft and review it again."
                )

            else:
                st.success("Email draft approved and saved to the database.")

else:
    st.info("Add a lead before generating a marketing email.")


st.divider()


# EMAIL APPROVAL HISTORY

st.header("📋 Email Approval History")

approval_records = get_email_approvals()

if approval_records:

    for record in approval_records:

        (
            approval_id,
            lead_name,
            lead_email,
            email_content,
            approval_status,
            approval_date
        ) = record

        with st.expander(
            f"Approval #{approval_id} — {lead_name} — {approval_status}"
        ):

            st.write("Recipient:", lead_email)
            st.write("Status:", approval_status)
            st.write("Approval date:", approval_date)

            st.text_area(
                "Saved email content",
                value=email_content,
                height=220,
                key=f"approval_record_{approval_id}"
            )

else:
    st.info("No email approvals have been saved yet.")


st.divider()


# AI CONTENT CREATION AGENT

st.header("✍️ AI Content Creation Agent")

platform = st.selectbox(
    "Choose content type",
    [
        "LinkedIn post",
        "Instagram caption",
        "Facebook post",
        "Marketing slogan",
        "Product description"
    ]
)

content_product = st.text_input(
    "Product or service",
    value="AI Marketing Automation Toolkit"
)

audience = st.text_input(
    "Target audience",
    placeholder="Example: Small business owners"
)

tone = st.selectbox(
    "Writing tone",
    [
        "Professional and friendly",
        "Persuasive",
        "Creative",
        "Informative",
        "Casual"
    ]
)

key_points = st.text_area(
    "Verified product facts and features",
    placeholder="Enter only features that actually exist."
)

if st.button("✨ Generate Marketing Content"):

    if not content_product.strip() or not audience.strip():
        st.warning("Please enter a product and target audience.")

    elif not key_points.strip():
        st.warning("Please provide verified product facts.")

    else:

        with st.spinner("Generating marketing content..."):

            generated_content = generate_content(
                platform,
                content_product,
                audience,
                tone,
                key_points
            )

        st.session_state["generated_content"] = generated_content

if "generated_content" in st.session_state:

    st.subheader("Generated Marketing Content")

    st.text_area(
        "Review and edit your content",
        value=st.session_state["generated_content"],
        height=300,
        key="editable_generated_content"
    )

    st.caption(
        "Review factual claims before publishing. "
        "This tool creates drafts and does not publish them."
    )


st.divider()


# MARKETING WORKFLOW AUTOMATION

st.header("⚙️ Marketing Workflow Automation")

if leads:

    workflow_lead_options = {
        f"{lead[1]} ({lead[2]})": lead
        for lead in leads
    }

    workflow_selected = st.selectbox(
        "Select a lead for this workflow",
        options=list(workflow_lead_options.keys()),
        key="workflow_lead"
    )

    workflow_lead = workflow_lead_options[workflow_selected]

    workflow_product = st.text_input(
        "Workflow product or service",
        value="AI Marketing Automation Toolkit",
        key="workflow_product"
    )

    workflow_goal = st.text_area(
        "Workflow email goal",
        value="Introduce the product and invite the recipient to learn more.",
        key="workflow_goal"
    )

    workflow_audience = st.text_input(
        "Workflow target audience",
        value="Small business owners",
        key="workflow_audience"
    )

    workflow_facts = st.text_area(
        "Workflow verified product features",
        value=(
            "Lead management and organization. "
            "AI-assisted marketing email drafting. "
            "AI-assisted social media content drafting. "
            "Saving generated workflow reports."
        ),
        key="workflow_facts"
    )

    if st.button("🚀 Run Complete Marketing Workflow"):

        if not workflow_product.strip():
            st.warning("Please enter a product or service.")

        elif not workflow_goal.strip() or not workflow_facts.strip():
            st.warning("Please provide the workflow goal and verified features.")

        elif not workflow_audience.strip():
            st.warning("Please enter a target audience.")

        else:

            with st.spinner("Running marketing agents..."):

                results = run_marketing_workflow(
                    workflow_lead,
                    workflow_product,
                    workflow_goal,
                    workflow_audience,
                    workflow_facts
                )

                st.session_state["workflow_results"] = results
                st.session_state["workflow_approval"] = False
                st.session_state["workflow_saved_as_approved"] = False
                st.session_state["approved_workflow_content"] = None

            st.success("Marketing workflow completed!")

    if "workflow_results" in st.session_state:

        results = st.session_state["workflow_results"]

        st.subheader("📧 Workflow Email Draft")

        st.text_area(
            "Workflow email output",
            value=results["email_draft"],
            height=250,
            key="workflow_email_output"
        )

        st.subheader("✍️ Workflow LinkedIn Content")

        st.text_area(
            "Workflow social media output",
            value=results["social_content"],
            height=300,
            key="workflow_social_output"
        )

        st.caption(
            "Review both drafts carefully. "
            "This prototype does not send or publish content."
        )

        st.subheader("✅ Workflow Approval")

        workflow_approved = st.checkbox(
            "I have reviewed and approve both workflow drafts.",
            key="workflow_approval"
        )

        current_workflow_email = st.session_state["workflow_email_output"]
        current_workflow_social = st.session_state["workflow_social_output"]

        current_workflow_content = (
            current_workflow_email,
            current_workflow_social
        )

        if workflow_approved:

            if not current_workflow_email.strip() or not current_workflow_social.strip():

                st.error("Both workflow drafts must contain content.")

            elif not st.session_state.get("workflow_saved_as_approved", False):

                save_workflow_approval(
                    workflow_lead[0],
                    current_workflow_email,
                    current_workflow_social,
                    "Approved"
                )

                st.session_state["workflow_saved_as_approved"] = True
                st.session_state["approved_workflow_content"] = current_workflow_content

                st.success(
                    "Workflow drafts approved and saved permanently."
                )

            elif current_workflow_content != st.session_state.get(
                "approved_workflow_content"
            ):

                st.warning(
                    "The workflow drafts have changed since approval. "
                    "Run a new workflow and review it again before approving."
                )

            else:

                st.success(
                    "Workflow drafts approved and saved permanently."
                )

        else:

            st.warning("Workflow drafts are awaiting human review.")

        try:

            with open(results["report_path"], "rb") as file:

                st.download_button(
                    "📥 Download Workflow Report",
                    data=file.read(),
                    file_name="marketing_workflow_report.txt",
                    mime="text/plain"
                )

        except FileNotFoundError:
            st.error("Workflow report could not be found.")

else:
    st.info("Add a lead before running a marketing workflow.")


st.divider()


# PERMANENT WORKFLOW APPROVAL HISTORY

st.header("📚 Workflow Approval History")

workflow_records = get_workflow_approvals()

if workflow_records:

    for record in workflow_records:

        (
            approval_id,
            lead_name,
            lead_email,
            email_content,
            social_content,
            approval_status,
            approval_date
        ) = record

        with st.expander(
            f"Workflow Approval #{approval_id} — {lead_name} — {approval_status}"
        ):

            st.write("Recipient:", lead_email)
            st.write("Status:", approval_status)
            st.write("Approval date:", approval_date)

            st.subheader("Approved Email")
            st.text_area(
                "Saved workflow email",
                value=email_content,
                height=220,
                key=f"workflow_email_history_{approval_id}"
            )

            st.subheader("Approved LinkedIn Content")
            st.text_area(
                "Saved workflow social content",
                value=social_content,
                height=250,
                key=f"workflow_social_history_{approval_id}"
            )

else:
    st.info("No workflow approvals have been saved yet.")


st.divider()


# PROJECT INFORMATION

st.subheader("🚀 Toolkit Components")

st.markdown("""
- **Lead Management:** Organize and track marketing leads.
- **Email Marketing Agent:** Prepare marketing email drafts.
- **Content Creation Agent:** Prepare social media content drafts.
- **Workflow Automation:** Run multiple AI agents together.
- **Human Approval:** Review drafts before using them.
- **Approval History:** Keep permanent approval records.
- **Report Generation:** Save and download workflow reports.
""")

st.caption(
    "AI Marketing Automation Toolkit — Local prototype. "
    "Generated content requires human review."
)
