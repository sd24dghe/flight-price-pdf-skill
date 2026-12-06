---
name: flight-price
description: Query Trip.com bookable flight prices and export a compact Chinese PDF. Use for any origin/destination, date range, round-trip or one-way, stay/days, baggage, airline, or multi-airport comparison. Triggers include 查机票、比价、单程/往返、玩 N 天、住 N 晚、生成机票 PDF。
---

# flight-price

One atomic call: scan all origins/dates, retry `timeout` pairs once, dedupe, build a Chinese HTML report, render PDF with the CLI's Playwright, and print only a compact summary. Raw JSON stays in a temporary directory and is discarded.

## End-to-end fast path

```bash
python3 "$SKILL_DIR/scripts/run_flight_pdf.py" HKG,SZX,CAN,MFM MXP \
  --days 10 --depart 2027-06-20 --to 2027-07-30 \
  --airline EY,EK,QR,LH,BR,MU --title "大湾区→米兰 比价" \
  --output "$OUTPUT_DIR/机票比价.pdf"
```

Key flags: `--stay N` for nights, `--trip-type oneway`, `--limit 5`, `--concurrency 6`, `--clamp-return YYYY-MM-DD`, `--no-pdf`, `--keep-json`, `--hint "..."`.

Report is Chinese and includes per-origin best price, daily low-price curve, window TOP 10, **airline introductions**, and a structural **comfort rating** based only on stops and outbound duration. Comfort does not imply seat, meal, or cabin ratings.

## Agent protocol

1. If the scan is likely to exceed ~60s, launch the command in the background and end the turn. Do not poll or narrate progress.
2. On completion, read only the last 3 output lines: PDF path, best itineraries, query counts.
3. Never print raw JSON/HTML or all candidate rows. Retry a failed query is handled once inside the script; no outer loop.
4. Exit `3` means no Playwright: deliver HTML. Exit `4` means no usable data: run `flight-price doctor`.

## Request mapping

| Input | CLI |
|---|---|
| 香港到米兰 / HKG to MXP | `ORIGIN DEST` |
| 单程 / one-way | `--trip-type oneway` |
| 玩 N 天 | `--days N` = `N-1` nights |
| 住 N 晚 | `--stay N` |
| 6 月 | `--depart YYYY-MM-01 --to YYYY-MM-DD` |
| 固定出发日 | `--depart DATE --to DATE` |

Missing route or ambiguous year: ask one short question. Otherwise infer and state assumptions in the final answer. Detailed aliases: [references/request-mapping.md](references/request-mapping.md).

## Direct CLI fallback

Only use direct `flight-price` for a single simple query:

```bash
flight-price HKG MXP --rt --stay 9 --from 2027-06-20 --to 2027-06-20 \
  --json > /tmp/flight-price.json
```

Never print the JSON. Use `flight_report.py` to generate PDF/XLSX/DOCX only when a JSON file already exists and those formats are requested.

| Flag | Meaning |
|---|---|
| `--from/--to` | inclusive departure date range |
| `--rt --stay N` or `--return-date` | round-trip |
| `--pairs OUT[:RET],...` | explicit date pairs, atomic |
| `--direct`, `--max-stops N`, `--airline A,B` | filters |
| `--depart-after/--depart-before HH:MM` | outbound time window |
| `--sort`, `--limit`, `--currency` | ranking/output |
| `--cache` | repeated local analysis only, never final booking |

## Status and diagnostics

`ok` use data; `no_results` accept; `timeout` is retried once by the wrapper. If unavailable, run:

```bash
flight-price doctor --json
```

Read only the first failed check's `hint`. Do not dump page HTML or full stderr.

## Field rules

Do not invent baggage, aircraft, refund, or return-leg details. Leave missing fields blank or `见出票页`. Full schema: [references/schema.md](references/schema.md).

## Reference

- CLI source/issues: https://github.com/daghlny/flight-price-skill
- Full CLI manual: `flight-price man`
