"""Earnings tracking agent — monitors upcoming reports and analyzes results."""
from veroq import VeroqClient

client = VeroqClient()

print("Checking earnings calendar...\n")
cal = client.ask("Who is reporting earnings this week?")

earnings = cal.get("data", {}).get("earnings_calendar", {}).get("earnings", [])
if not earnings:
    print("No earnings data available — using web search fallback")
    print(cal.get("summary", "No earnings found this week."))
else:
    print(f"Found {len(earnings)} companies reporting:\n")
    for e in earnings[:10]:
        ticker = e.get("ticker", "?")
        date = e.get("date", "?")
        eps = e.get("eps_estimate", "?")
        print(f"  {ticker:6s} | {date} | EPS est: {eps}")

    # Deep dive on first company
    if earnings:
        top = earnings[0].get("ticker", "AAPL")
        print(f"\nDeep dive: {top}")
        analysis = client.ask(f"Full analysis of {top} ahead of earnings")
        print(analysis.get("summary", "")[:500])

        ts = analysis.get("trade_signal", {})
        if ts:
            print(f"\nPre-earnings signal: {ts['action'].upper()} ({ts['score']}/100)")
