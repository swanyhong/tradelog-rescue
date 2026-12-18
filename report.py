"""월별·증권사별 매매 보고서."""


def build_monthly_report(trades):
    """(월, 증권사)별 매매 요약을 반환한다."""
    grouped = {}
    for trade in trades:
        month = trade["date"][:7]
        broker = trade["broker"]
        key = (month, broker)
        row = grouped.setdefault(key, {
            "month": month, "broker": broker, "trade_count": 0,
            "buy_amount": 0, "sell_amount": 0, "fees": 0,
        })
        row["trade_count"] += 1
        row["fees"] += trade["fee"]
        if trade["side"] == "BUY":
            row["buy_amount"] += trade["qty"] * trade["price"]
        elif trade["side"] == "SELL":
            row["sell_amount"] += trade["qty"] * trade["price"]
        else:
            raise ValueError(f"Unsupported trade side: {trade['side']}")

    return [grouped[key] for key in sorted(grouped)]
