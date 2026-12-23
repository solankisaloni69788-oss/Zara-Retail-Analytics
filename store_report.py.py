"""Weekly Zara store report. Keep this file next to transactions.csv and stores.csv."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WEEK_START = "2025-03-10"   # Monday of the week to report on
FOLDER = Path(__file__).resolve().parent
RATES = {"USD": 1.00, "EUR": 1.08, "GBP": 1.27, "CNY": 0.14}
COUNTRY = {"中国": "China", "España": "Spain", "Deutschland": "Germany"}
CITY = {"上海": "Shanghai", "北京": "Beijing", "广州": "Guangzhou", "深圳": "Shenzhen", "重庆": "Chongqing",
        "München": "Munich", "Köln": "Cologne", "Frankfurt am Main": "Frankfurt",
        "Lisboa": "Lisbon", "Sevilla": "Seville"}

this_start = pd.Timestamp(WEEK_START)
last_start = this_start - pd.Timedelta(weeks=52)


def read_weeks():
    """Read the big file in chunks and keep only the two weeks needed."""
    windows = [(str(s.date()), str((s + pd.Timedelta(days=7)).date())) for s in (this_start, last_start)]
    parts = []
    for chunk in pd.read_csv(FOLDER / "transactions.csv", chunksize=500_000, dtype={"Date": str}):
        keep = np.zeros(len(chunk), dtype=bool)
        for start, end in windows:
            keep |= ((chunk["Date"] >= start) & (chunk["Date"] < end)).to_numpy()
        parts.append(chunk[keep])
    tx = pd.concat(parts, ignore_index=True)
    duplicate = (tx["Transaction Type"] == "Return") & tx.duplicated()
    return tx[~duplicate].copy()


def summarise(tx):
    tx["week"] = np.where(tx["Date"] >= str(this_start.date()), "this", "last")
    sale = tx["Transaction Type"] == "Sale"
    usd = tx["Line Total"].abs() * tx["Currency"].map(RATES)
    tx["net"] = np.where(sale, usd, -usd)
    tx["sold"] = np.where(sale, tx["Quantity"].abs(), 0)
    tx["returned"] = np.where(sale, 0, tx["Quantity"].abs())
    g = tx.groupby(["Store ID", "week"])[["net", "sold", "returned"]].sum().unstack(fill_value=0)
    out = pd.DataFrame({
        "net_sales": g[("net", "this")],
        "last_year": g[("net", "last")],
        "return_rate_pct": g[("returned", "this")] / g[("sold", "this")].replace(0, np.nan) * 100,
    })
    out["change_pct"] = (out["net_sales"] / out["last_year"].replace(0, np.nan) - 1) * 100
    stores = pd.read_csv(FOLDER / "stores.csv").set_index("Store ID")
    out["country"] = stores["Country"].replace(COUNTRY)
    out["city"] = stores["City"].replace(CITY)
    return out.reset_index()


def reason(row):
    found = []
    if row["change_pct"] < -10:
        found.append("sales drop")
    if row["return_rate_pct"] > 7:
        found.append("high returns")
    return " + ".join(found)


def main():
    summary = summarise(read_weeks())
    summary["reason"] = summary.apply(reason, axis=1)
    alerts = summary[summary["reason"] != ""].sort_values("change_pct")
    cols = ["Store ID", "city", "country", "net_sales", "last_year", "change_pct", "return_rate_pct", "reason"]
    alerts[cols].round(1).to_csv(FOLDER / "store_alerts.csv", index=False)

    totals = summary.groupby("country")[["net_sales", "last_year"]].sum().sort_values("net_sales", ascending=False)
    lines = [f"ZARA WEEKLY STORE REPORT, week of {WEEK_START}", "",
             f"{len(alerts)} of {len(summary)} stores flagged", "", "COUNTRY TOTALS (USD)"]
    for name, r in totals.iterrows():
        change = (r["net_sales"] / r["last_year"] - 1) * 100
        lines.append(f"{name}: {r['net_sales']:,.0f} ({change:+.1f}% vs same week last year)")
    lines += ["", "PROMPT FOR THE AI (copy and paste)",
              "You are a Zara retail operations analyst. For each store below, write a short note",
              "for the store manager: what changed, with the numbers, and one thing to check.",
              "Use only these numbers. Then name the three most urgent stores.", ""]
    for _, r in alerts.iterrows():
        lines.append(f"{r['city']} ({r['Store ID']}): net sales USD {r['net_sales']:,.0f}, "
                     f"change {r['change_pct']:+.1f}%, return rate {r['return_rate_pct']:.1f}%, {r['reason']}")
    (FOLDER / "store_report.txt").write_text("\n".join(lines), encoding="utf-8")

    x = np.arange(len(totals))
    plt.figure(figsize=(11, 5))
    plt.bar(x - 0.2, totals["last_year"] / 1000, 0.4, label="Same week last year", color="#b0b0ac")
    plt.bar(x + 0.2, totals["net_sales"] / 1000, 0.4, label="This week", color="black")
    plt.xticks(x, totals.index)
    plt.ylabel("Net sales (thousand USD)")
    plt.title(f"Weekly net sales by country, week of {WEEK_START}")
    plt.legend()
    plt.tight_layout()
    plt.savefig(FOLDER / "weekly_sales_by_country.png", dpi=150)
    print(f"Done: {len(alerts)} of {len(summary)} stores flagged. Files saved in {FOLDER}")


if __name__ == "__main__":
    main()
