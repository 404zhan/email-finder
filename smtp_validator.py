import smtplib
import dns.resolver
import socket
import random
import string

def get_mx(domain: str):
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return str(answers[0].exchange)
    except Exception:
        return None

def smtp_rcpt_check(email: str, mx: str, from_addr="test@test.com", timeout=5):
    try:
        server = smtplib.SMTP(timeout=timeout)
        server.connect(mx)
        server.helo()
        server.mail(from_addr)

        code, msg = server.rcpt(email)
        server.quit()

        return code, msg

    except (socket.timeout, socket.error, smtplib.SMTPServerDisconnected) as e:
        return None, f"socket_error: {str(e)}"

    except Exception as e:
        return None, f"smtp_error: {str(e)}"

def random_email(domain: str):
    rand = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(12))
    return f"{rand}@{domain}"

def is_success(code):
    return code is not None and 200 <= code < 300

def is_accept_all(domain: str, mx: str):
    fake1 = random_email(domain)
    fake2 = random_email(domain)

    code1, _ = smtp_rcpt_check(fake1, mx)
    code2, _ = smtp_rcpt_check(fake2, mx)

    # If both fake addresses return success → accept-all
    if is_success(code1) and is_success(code2):
        return True
    return False

def smtp_check(email: str, from_addr="test@test.com", timeout=5):
    domain = email.split("@")[1]

    mx = get_mx(domain)
    if not mx:
        return {
            "email": email,
            "status": "unknown",
            "reason": "no-mx-records",
            "accept_all": None
        }

    try:
        accept_all = is_accept_all(domain, mx)
    except Exception:
        accept_all = None

    code, msg = smtp_rcpt_check(email, mx)

    if accept_all:
        return {
            "email": email,
            "status": "accept-all",
            "mx": mx,
            "accept_all": True,
            "details": "Domain accepts all emails. Mailbox existence cannot be verified."
        }

    if is_success(code):
        return {
            "email": email,
            "status": "valid",
            "mx": mx,
            "accept_all": False
        }

    if code == 550:
        return {
            "email": email,
            "status": "invalid",
            "mx": mx,
            "accept_all": False
        }

    return {
        "email": email,
        "status": "unknown",
        "mx": mx,
        "accept_all": accept_all,
        "code": code,
        "msg": msg
    }

print(smtp_check("abcd1234xyzqwerty@gmail.com"))
print(smtp_check("farooquiazhan01@gmail.com"))
print(smtp_check("support@github.com"))
print(smtp_check("fakeuser123@github.com"))
print(smtp_check("someone@randomnonexistentdomain123.com"))