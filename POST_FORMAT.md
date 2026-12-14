# How to write a post (post.json)

A post is a folder: `posts/<YYYY-MM-DD>-<slot>/` holding

| File | Who makes it |
| --- | --- |
| `snapshot.json` | copy of `data/latest.json` from `scripts/msx_snapshot.py` (plus any `extra` numbers you add) |
| `post.json` | the agent writes it (format below) |
| `slide-01.jpg`, `caption.txt`, `alt.txt` | `scripts/render_post.py` |
| `factcheck.md` | the agent: every number not taken from the snapshot, with its source |
| `song.txt` | the agent: the song to add in the Instagram app, plus a backup (`prompts/run_slot.md` step 3b) |
| `published.json` | the GitHub Action, after Instagram accepts the post |

See `posts/2026-12-10-closing-bell/post.json` for a complete example.

## Top level

```json
{
  "id": "2026-12-10-closing-bell",
  "slot": "closing-bell",
  "created_at": "2026-12-10T15:47:00+04:00",
  "kicker": "MSX / Closing bell",
  "date_label": "10 Dec 2026",
  "snapshot": "snapshot.json",
  "slides": [ { "blocks": [ ... ] }, ..., { "closing": true } ],
  "caption": "text with {refs}",
  "alt_text": "one sentence describing the post for screen readers"
}
```

A slide can also set its own `"kicker"`. The last slide is always `{"closing": true}`.

## Numbers: never type them

Point at the snapshot instead. Two ways:

- In a block: `"ref": "market.msx30", "fmt": "index"`
- Inside any text: `"MSX 30 closed at {market.msx30|index}"`

Useful paths in `snapshot.json`:

| Path | Meaning |
| --- | --- |
| `market.msx30`, `market.change_pct`, `market.change_pts` | MSX 30 level and change |
| `market.up`, `market.down`, `market.unchanged` | breadth |
| `market.turnover_omr`, `market.volume`, `market.trades` | activity |
| `market.as_of_date` | the trading day the data is for |
| `top.gainers[0].change_pct`, `top.losers[1].name_en` | top lists: `gainers`, `losers`, `most_active_volume`, `most_active_turnover` (10 each) |
| `top.losers.OETI.turnover_omr` | pick from a list by symbol |
| `ticker.OQEP.price_omr` | any listed company by symbol (`name_en`, `name_ar`, `price_omr`, `change_pct`) |
| `indices.BKINV.change_pct` | sector indices: `BKINV` Financial, `INDSI` Industry, `SINSI` Services, `MSXSI` Shariah |
| `disclosures[0].title`, `circulars[0].link` | latest MSX RSS items |
| `periods.week.change_pct`, `.end_close`, `.high`, `.low`, `.turnover_omr`, `.sessions` | this week (Sunday to the as-of day) against last week's final close |
| `periods.month.*`, `periods.ytd.*` | month to date and year to date; `periods.ytd.high`, `.high_date`, `.from_high_pct` |
| `periods.week.series`, `periods.ytd.series` | points for a `line` chart (daily this week; month-end this year) |
| `history.msx30` | the last 400 daily MSX 30 closes |
| `extra.brent.value` | numbers you added yourself (below) |

Formats: `index` 7,287.093 · `pct` +0.57% · `pct_abs` 0.57% · `pts` +40.70 · `omr` 0.417 · `omr_unit` OMR 0.417 · `omr_m` OMR 42.3m · `omr_k` OMR 4.7k · `omr_round` OMR 198 · `int` 23 · `num` 149,922,851 · `num1` 12.5 · `text` as is.

**Numbers from outside MSX** (oil price, results from a company PDF): add them to the post's `snapshot.json` first, with the source, then reference them:

```json
"extra": {
  "brent": {"value": 63.42, "unit": "USD/bbl", "source": "https://...", "seen_at": "2026-12-11T09:05+04:00"},
  "oqep_q3_profit": {"value": 41.2, "unit": "OMR m", "source": "https://www.msx.om/...pdf"}
}
```

## Blocks

| type | fields | looks like |
| --- | --- | --- |
| `headline` | `en`, `ar`, optional `"size": "sm"` | big serif headline + Arabic line |
| `subhead` | `en`, `ar` | grey standfirst |
| `bignum` | `ref`+`fmt` (or `value`), `label_en`, `label_ar`, `note_en` | dark red panel with one huge number |
| `stats` | `items`: [{`ref`, `fmt`, `tone`: "auto", `label_en`, `label_ar`}] (2 to 3) | row of numbers with dividers |
| `table` | `title_en`, `title_ar`, `columns`, `rows` or `from`+`n` | ruled table |
| `bars` | `title_en`, `title_ar`, `items` or `from`+`n`+`field`, `toned` | horizontal bars, green up / red down |
| `text` | `en`, `ar` | paragraph |
| `list` | `items`: [{`title_en`, `title_ar`, `body_en`}] | numbered steps |
| `callout` | `title_en`, `body_en`, `body_ar` | tinted box with a red rule |
| `note` | `en` | small grey source or footnote line |
| `line` | `title_en`, `title_ar`, `from` (a series), `fmt`, `show`: "all" or "extremes", `height`, `start_label`, `label_first` | gold line chart with a dashed start level |

Tables and bars can fill themselves from a snapshot list:

```json
{"type": "table", "title_en": "Most traded by value", "title_ar": "الأكثر تداولاً من حيث القيمة",
 "from": "top.most_active_turnover", "n": 5,
 "columns": [
   {"label": "Company", "field": "name_en", "ar_field": "name_ar"},
   {"label": "Price (OMR)", "field": "price_omr", "fmt": "omr", "align": "right"},
   {"label": "Change", "field": "change_pct", "fmt": "pct", "align": "right", "tone": "auto"},
   {"label": "Traded", "field": "turnover_omr", "fmt": "omr_m", "align": "right", "bold": true}
 ]}
```

Hand-written table rows are lists of cells; a cell is a string or `{"ref": ..., "fmt": ..., "ar": ..., "tone": "auto", "bold": true}`.

## Space

Each slide has room for roughly: a headline, a subhead and two other blocks; or a small headline, one table of 5 rows and a note. `render_post.py` prints `content is N px too tall` when it overflows: cut words or rows, never shrink fonts.
