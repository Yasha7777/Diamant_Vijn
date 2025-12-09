import argparse
import dns.resolver
import dns.exception

def check_email_domain(email):
    try:
        domain = email.split('@')[1]
    except IndexError:
        return "Некорректный email-адрес"
    
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        if mx_records:
            return "домен валиден"
        else:
            return "MX-записи отсутствуют или некорректны"
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        return "домен отсутствует"
    except dns.exception.DNSException:
        return "MX-записи отсутствуют или некорректны"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Проверка email-доменов на наличие MX-записей")
    parser.add_argument('emails', nargs='+', help="Список email-адресов для проверки")
    args = parser.parse_args()
    
    for email in args.emails:
        status = check_email_domain(email)
        print(f"{email}: {status}")
