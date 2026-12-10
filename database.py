
import sqlite3
from datetime import datetime, timezone

DATABASE_NAME = "marketing_toolkit.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            company TEXT,
            status TEXT DEFAULT 'New'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_approvals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER NOT NULL,
            email_content TEXT NOT NULL,
            approval_status TEXT NOT NULL,
            approval_date TEXT NOT NULL,
            FOREIGN KEY (lead_id) REFERENCES leads(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workflow_approvals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER NOT NULL,
            email_content TEXT NOT NULL,
            social_content TEXT NOT NULL,
            approval_status TEXT NOT NULL,
            approval_date TEXT NOT NULL,
            FOREIGN KEY (lead_id) REFERENCES leads(id)
        )
    """)

    connection.commit()
    connection.close()


def add_lead(name, email, company):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO leads (name, email, company)
        VALUES (?, ?, ?)
    """, (name, email, company))

    connection.commit()
    connection.close()


def get_all_leads():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, name, email, company, status
        FROM leads
        ORDER BY id DESC
    """)

    leads = cursor.fetchall()
    connection.close()
    return leads


def update_lead_status(lead_id, status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE leads
        SET status = ?
        WHERE id = ?
    """, (status, lead_id))

    connection.commit()
    connection.close()


def save_email_approval(lead_id, email_content, status):
    connection = get_connection()
    cursor = connection.cursor()

    approval_date = datetime.now(timezone.utc).isoformat()

    cursor.execute("""
        INSERT INTO email_approvals (
            lead_id,
            email_content,
            approval_status,
            approval_date
        )
        VALUES (?, ?, ?, ?)
    """, (lead_id, email_content, status, approval_date))

    connection.commit()
    connection.close()


def get_email_approvals():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            email_approvals.id,
            leads.name,
            leads.email,
            email_approvals.email_content,
            email_approvals.approval_status,
            email_approvals.approval_date
        FROM email_approvals
        JOIN leads ON email_approvals.lead_id = leads.id
        ORDER BY email_approvals.id DESC
    """)

    approvals = cursor.fetchall()
    connection.close()
    return approvals


def save_workflow_approval(
    lead_id,
    email_content,
    social_content,
    status
):
    connection = get_connection()
    cursor = connection.cursor()

    approval_date = datetime.now(timezone.utc).isoformat()

    cursor.execute("""
        INSERT INTO workflow_approvals (
            lead_id,
            email_content,
            social_content,
            approval_status,
            approval_date
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        lead_id,
        email_content,
        social_content,
        status,
        approval_date
    ))

    connection.commit()
    connection.close()


def get_workflow_approvals():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            workflow_approvals.id,
            leads.name,
            leads.email,
            workflow_approvals.email_content,
            workflow_approvals.social_content,
            workflow_approvals.approval_status,
            workflow_approvals.approval_date
        FROM workflow_approvals
        JOIN leads ON workflow_approvals.lead_id = leads.id
        ORDER BY workflow_approvals.id DESC
    """)

    approvals = cursor.fetchall()
    connection.close()
    return approvals
