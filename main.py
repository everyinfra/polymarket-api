"""Polymarket API 示例（Polymarket API in Python）。

  python main.py markets --out markets.csv             # 市场列表 / markets
  python main.py events --out events.csv               # 事件列表 / events
  python main.py trades "<市场 slug>" --out trades.csv # 成交记录 / trades
"""
import argparse

from everyinfra import fetch, report

SORTS = ["created", "expiration", "open_interest", "price_asc", "price_desc", "trades_1d", "volume", "volume_1d", "volume_7d"]
STATUSS = ["closed", "open"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("markets", help="市场列表 / markets")
    m.add_argument("--keyword", help="标题里的词，至少 3 个字 / title keyword")
    m.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    m.add_argument("--status", choices=STATUSS, help="open 或 closed")
    e = sub.add_parser("events", help="事件列表 / events")
    e.add_argument("--keyword", help="标题里的词 / title keyword")
    e.add_argument("--category", help="分类，如 Crypto / category")
    e.add_argument("--status", choices=STATUSS, help="open 或 closed")
    t = sub.add_parser("trades", help="市场成交记录 / a market's trades")
    t.add_argument("market")
    m.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (m, e, t):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "markets":
        params = {**({"keyword": a.keyword} if a.keyword else {}), **({"sort": a.sort} if a.sort else {}), **({"status": a.status} if a.status else {})}
        rows, charged = fetch("markets", params, a.pages)
    elif a.cmd == "events":
        params = {**({"keyword": a.keyword} if a.keyword else {}), **({"category": a.category} if a.category else {}), **({"status": a.status} if a.status else {})}
        rows, charged = fetch("events", params)
    else:
        rows, charged = fetch("trades", {"market": a.market})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
