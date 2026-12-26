"""Melso 100x: the arithmetic. Run: python3 model.py

FACT = published by Melso or a cited source. ASSUMPTION = mine; change it.
"""
BASE_CUSTOMERS = 1_000      # FACT  melso.ai ("more than 1,000")
PRO = 490 / 12              # FACT  Pro, paid yearly. ASSUMPTION: everyone is on it
GESTORIA_CLIENT = 5.0       # FACT  EUR per self-employed client per month
US_LAUNCH_USD = 499         # FACT  US Launch plan, per month
EUR_PER_USD = 0.918         # from press coverage: $500k = EUR 459k
RETA = 3_509_474            # FACT  self-employed in Spain, November 2026
FIRMS = 66_000              # FACT  advisory firms in Spain (estimates vary widely)
CLIENTS_PER_FIRM = 80       # ASSUMPTION
PLATFORM_CUSTOMERS = 1_000  # ASSUMPTION  active customers per software partner
EMBEDDED = 15.0             # ASSUMPTION  Melso does not publish partner pricing
TARGET = BASE_CUSTOMERS * 100


def scenario(direct=0, firms=0, platforms=0, us=0):
    """New customers by channel, on top of today's base."""
    lines = {
        "today": (BASE_CUSTOMERS, PRO),
        "direct": (direct, PRO),
        "gestorias": (firms * CLIENTS_PER_FIRM, GESTORIA_CLIENT),
        "embedded": (platforms * PLATFORM_CUSTOMERS, EMBEDDED),
        "us": (us, US_LAUNCH_USD * EUR_PER_USD),
    }
    customers = sum(n for n, _ in lines.values())
    mrr = sum(n * p for n, p in lines.values())
    return customers, mrr, mrr / (BASE_CUSTOMERS * PRO)


SCENARIOS = {
    "A. Direct only": dict(direct=99_000),
    "B. Gestorias only": dict(firms=1_238),
    "C. The mix": dict(direct=9_000, firms=750, platforms=30, us=500),
}

if __name__ == "__main__":
    print(f"Today: {BASE_CUSTOMERS:,} customers, EUR {BASE_CUSTOMERS*PRO:,.0f}/month at list price\n")
    for name, s in SCENARIOS.items():
        c, m, x = scenario(**s)
        print(f"{name:20} {c:>8,} customers  EUR {m:>10,.0f}/month  {c/BASE_CUSTOMERS:4.0f}x customers  {x:4.0f}x revenue")
    print(f"\n{TARGET:,} customers = {TARGET/RETA:.1%} of Spain's self-employed")
    print(f"750 firms = {750/FIRMS:.1%} of advisory firms")
    us20 = 20 * US_LAUNCH_USD * EUR_PER_USD
    print(f"20 US startups = EUR {us20:,.0f}/month = {us20/PRO:.0f} self-employed customers")
