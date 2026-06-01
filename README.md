# 🗄️ MySQL Daily Backup Script (Python)

A Python script that automatically backs up **all MySQL/MariaDB databases** every day and stores the compressed SQL dumps on an **NFS server**. Ideal for automated daily backups with cleanup of old files and optional notifications.

---

## 📌 What This Does

- Exports **all MySQL databases** using `mysqldump`
- Compresses output into `.gz` files
- Saves backups to an NFS‑mounted directory
- Organizes backups by **date/time**
- Automatically deletes backups older than a set retention period
- Can be scheduled daily using `cron`
- Sends **Slack and Email notifications** on backup success/failure

---

## ⚙️ Requirements

Before using:

✔ Python 3  
✔ `mysqldump` installed (`mysql-client`)  
✔ NFS share mounted (e.g., `/mnt/nfs/mysql_backups`)  
✔ Your script has write access to the backup directory  
✔ A Slack Incoming Webhook URL  
✔ SMTP credentials for email alerts

---

## 📂 Project Structure


mysql-backup-script/
├── backup_mysql.py # Main backup script
├── README.md # This file
├── .gitignore
└── LICENSE


---

## 🛠️ Configure the Script

Open `backup_mysql.py` and edit:

```python
MYSQL_USER = "backup_user"
MYSQL_PASS = "YOUR_PASSWORD"
MYSQL_HOST = "localhost"
BACKUP_DIR = "/mnt/nfs/mysql_backups"
RETENTION_DAYS = 7

# 📣 Notifications
SLACK_WEBHOOK_URL = "https://hooks.slack.com/services/XXXXXXXXX/XXXXXXXXX/XXXXXXXXXXXXXXXX"
EMAIL_SMTP_HOST = "smtp.gmail.com"
EMAIL_SMTP_PORT = 587
EMAIL_USERNAME = "your_email@example.com"
EMAIL_PASSWORD = "your_app_password"
EMAIL_FROM = "your_email@example.com"
EMAIL_TO = "recipient@example.com"
SLACK_WEBHOOK_URL — your Slack Incoming Webhook URL
Email settings — SMTP host & credentials to send email alerts
📧 How Notifications Work

This script can send notifications using:

Slack notifications

Using Slack’s Incoming Webhook, the script posts a simple status message to your Slack channel. Use a webhook to send alerts directly from Python.

Email notifications

The script sends an email using SMTP (smtplib) when backups succeed or on failure.

🛡️ Example Notification Code (Add to backup_mysql.py)
import requests
import smtplib
from email.mime.text import MIMEText

def send_slack_notification(message):
    if SLACK_WEBHOOK_URL:
        payload = {"text": message}
        requests.post(SLACK_WEBHOOK_URL, json=payload)

def send_email_notification(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO

    with smtplib.SMTP(EMAIL_SMTP_HOST, EMAIL_SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
        server.send_message(msg)

# Example usage in backup flow:
try:
    # (backup code here)
    send_slack_notification("✅ Backup completed successfully!")
    send_email_notification("Backup Succeeded", "Your MySQL backup ran successfully.")
except Exception as e:
    send_slack_notification("❌ Backup failed: " + str(e))
    send_email_notification("Backup Failed", str(e))
▶️ Run the Script Manually

Make the script executable:

chmod +x backup_mysql.py

Run once to test:

./backup_mysql.py

Check your NFS directory and notifications.

⏰ Schedule Daily Backups (cron)

To automate daily backups at 02:00 AM:

sudo crontab -e

Add:

# Run MySQL backup every day at 2:00 AM
0 2 * * * /usr/bin/env python3 /path/to/backup_mysql.py >> /var/log/mysql_backup.log 2>&1
🗃️ Backup Cleanup (Retention)

Old backups are removed automatically based on the RETENTION_DAYS setting.

📌 .gitignore
*.pyc
__pycache__/
.env
💡 Tips & Best Practices
🔒 Security
Do not hardcode real credentials — consider using environment variables or a secure vault.
For emails, using an app‑specific password (not your main password) is recommended when using providers like Gmail.
🧾 Logs
Check /var/log/mysql_backup.log to confirm cron runs and script execution.
