def generate_patterns(info, domain):
    f = info["first"]
    l = info["last"]
    m = info["middle"].replace(" ", "") if info["middle"] else ""
    fi = info["first_initial"]
    li = info["last_initial"]

    cand = set()

    cand.add(f"{f}.{l}@{domain}")
    cand.add(f"{f}{l}@{domain}")
    cand.add(f"{f}@{domain}")
    cand.add(f"{fi}{l}@{domain}")
    cand.add(f"{f}.{li}@{domain}")
    cand.add(f"{fi}.{l}@{domain}")
    cand.add(f"{f}_{l}@{domain}")
    cand.add(f"{l}.{f}@{domain}")
    cand.add(f"{l}{f}@{domain}")
    cand.add(f"{fi}{li}@{domain}")

    if m:
        cand.add(f"{f}.{m}.{l}@{domain}")
        cand.add(f"{f}{m}{l}@{domain}")
    return list(cand)
