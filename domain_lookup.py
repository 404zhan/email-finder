import requests

def company_to_domain(company):
    try:
        url = f"https://autocomplete.clearbit.com/v1/companies/suggest?query={company}"
        r = requests.get(url, timeout=5)
        data = r.json()
        if len(data) > 0:
            return data[0]["domain"]
    except:
        pass
    return None
