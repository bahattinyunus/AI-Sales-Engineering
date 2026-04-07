import re
import dns.resolver
import argparse

def validate_email_syntax(email):
    """Basic regex check for email syntax."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def check_mx_records(domain):
    """Check if the domain has valid MX records."""
    try:
        records = dns.resolver.resolve(domain, 'MX')
        return len(records) > 0
    except Exception:
        return False

def analyze_lead(email):
    print(f"\n🔍 Analyzing Lead: {email}")
    print("-" * 30)
    
    # 1. Syntax
    syntax_valid = validate_email_syntax(email)
    print(f"[{'PASSED' if syntax_valid else 'FAILED'}] Syntax Check")
    
    if not syntax_valid:
        return False
    
    # 2. Domain
    domain = email.split('@')[1]
    mx_valid = check_mx_records(domain)
    print(f"[{'PASSED' if mx_valid else 'FAILED'}] MX Record Verification (Domain: {domain})")
    
    # 3. Risk Assessment (Simplified)
    disposable_providers = ['mailinator.com', 'temp-mail.org', 'yopmail.com']
    if domain in disposable_providers:
        print("[WARNING] Disposable email provider detected.")
    
    if syntax_valid and mx_valid:
        print("\n✅ RESULT: Lead is valid and safe for AI personalization.")
        return True
    else:
        print("\n❌ RESULT: Lead is risky. Do not use in automated sequences.")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI Sales Lead Validator")
    parser.add_argument("email", type=str, help="Email address to validate")
    args = parser.parse_args()
    
    analyze_lead(args.email)
