def categorize(description):
    desc = description.lower()

    skip_keywords = [
        "zelle", "transfer", "deposit", "payroll", "atm",
        "venmo", "paypal xfer", "direct dep", "ach",
    ]
    for kw in skip_keywords:
        if kw in desc:
            return "_SKIP"

    if any(kw in desc for kw in ["river rock", "chevron", "shell gas", "arco", "76 gas"]):
        return "Gas"

    if any(kw in desc for kw in ["winco", "safeway", "costco", "h mart", "trader joe", "star fruits", "tulalip market", "grocery"]):
        return "Groceries"

    if any(kw in desc for kw in ["wingstop", "mcdonald", "chick-fil-a", "taco bell", "chipotle", "wendy", "panda express", "buffalo wild wings", "tapioca express", "caliburger"]):
        return "Fast Food"

    # Check Prime before generic Amazon
    if "amazon prime" in desc or "amzn prime" in desc:
        return "Amazon Prime"
    if "amazon" in desc or "amzn" in desc:
        return "Amazon Shopping"

    if "walmart" in desc or "wal-mart" in desc:
        return "Walmart"

    if "anthropic" in desc or "claude.ai" in desc or "claude ai" in desc:
        return "Claude.ai"
    if "planet fitness" in desc:
        return "Planet Fitness"
    if "spotify" in desc:
        return "Spotify"
    if "apple.com" in desc or "apple bill" in desc:
        return "Apple Subs"

    if any(kw in desc for kw in ["steam", "xsolla", "voicemod"]):
        return "Gaming"

    if any(kw in desc for kw in ["starbucks", "85c bakery", "85 bakery", "mochinut", "crumbl", "mallard ice cream"]):
        return "Cafes"

    if any(kw in desc for kw in ["napa", "parts id", "autozone", "o'reilly"]):
        return "Auto Parts"

    if any(kw in desc for kw in ["zara", "h&m", "homegoods", "michaels", "miniso"]):
        return "Shopping"

    if any(kw in desc for kw in ["regal", "cinema", "amc"]):
        return "Entertainment"

    if "parkwhiz" in desc:
        return "Parking"

    if "nsf" in desc or "overdraft" in desc:
        return "Bank Fee"

    return "Other"
