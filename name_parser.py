import unicodedata

def normalize(s):
    if not s:
        return ""
    s = s.strip().lower()
    s = unicodedata.normalize('NFKD', s).encode("ascii", "ignore").decode()
    return s

def parse_name(full_name: str):
    full_name = normalize(full_name)
    parts = full_name.split()

    first = parts[0] if len(parts) > 0 else ""
    last  = parts[-1] if len(parts) > 1 else ""
    middle = " ".join(parts[1:-1]) if len(parts) > 2 else ""

    return {
        "raw": full_name,
        "parts": parts,
        "first": first,
        "middle": middle,
        "last": last,
        "first_initial": first[0] if first else "",
        "last_initial": last[0] if last else ""
    }
