from email import message_from_string

sample_email = """\
From: security@example.test
To: student@example.test
Subject: Security Awareness Test
Reply-To: unknown@example.test
Authentication-Results: spf=fail; dkim=none; dmarc=fail

This is a synthetic email created for security awareness analysis.
"""

email = message_from_string(sample_email)

print("===== EMAIL SECURITY ANALYSIS =====")
print("From:", email.get("From"))
print("To:", email.get("To"))
print("Subject:", email.get("Subject"))
print("Reply-To:", email.get("Reply-To"))
print("Authentication Results:",
      email.get("Authentication-Results"))

print("\n===== SECURITY OBSERVATIONS =====")

reply_to = email.get("Reply-To")
sender = email.get("From")
auth = email.get("Authentication-Results", "").lower()

if reply_to and reply_to.lower() not in sender.lower():
    print("[WARNING] Reply-To differs from the sender.")

if "spf=fail" in auth:
    print("[WARNING] SPF authentication failed.")

if "dkim=none" in auth:
    print("[WARNING] No DKIM signature was reported.")

if "dmarc=fail" in auth:
    print("[WARNING] DMARC authentication failed.")

print("\nAnalysis completed using synthetic data.")
