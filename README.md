# Affiliate Link Checker — find broken links and lost tags before they cost you commissions

Links break quietly: the product is removed and the shop sends buyers to its home page, a program moves to another network, a short link drops your tag, or a visitor from another country lands on a shop that does not ship to them. Clicks keep coming, commissions stop.

This repo shows how to check your affiliate links from **Python, Node.js or `curl`** with the hosted [Affiliate Link Checker](https://apify.com/awalbawal/affiliate-link-checker) on Apify. Each link is opened **from the countries you choose** (local residential IP) and followed through **every redirect**, then gets one verdict:

| Verdict | Meaning |
|---|---|
| `OK` | Reaches the page, in the right country, with your tracking mark |
| `DEAD` | 404/410, unknown domain, loop, "link inactive", empty network page… |
| `TAG_LOST` | The landing URL has no Amazon / AliExpress / eBay tracking mark — no commission |
| `NOT_YOUR_LINK` | Your affiliate id (optional input) is nowhere in the redirects |
| `REDIRECTED_TO_HOMEPAGE` | A product link ends on the shop's home page (product usually gone) |
| `WRONG_COUNTRY` | e.g. a US visitor lands on amazon.co.uk |
| `GEO_BLOCKED` | The shop says it is not available in that country |
| `REACHED_PAGE_NOT_SEEN` | Redirects, country and tag are fine, but the shop blocks robots on the final page |
| `NOT_MEASURED` | Blocked before any redirect or timed out — **never counted as OK or DEAD, never charged** |

Every row also has the full redirect chain with status codes, the landing URL, the network detected and the tracking parameters that survived.

Networks recognised include Amazon Associates, AliExpress Portals, Awin/ShareASale, CJ, Impact, Rakuten, Skimlinks, Partnerize, eBay Partner Network, AvantLink, Admitad and more. Price: **$3 per 1,000 checks** (`NOT_MEASURED` is free).

## Quick start

1. Create a free Apify account and copy your API token from **Settings → API & Integrations**.
2. `export APIFY_TOKEN=your_token`
3. Run one of the examples below.

### curl

```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/awalbawal~affiliate-link-checker/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"links":["https://amzn.to/3Kc6P7A"],"countries":["US"]}'
```

### Python — print only the links that need attention

```bash
pip install apify-client
python examples/run.py
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

## Input

| Field | Example | Notes |
|---|---|---|
| `links` | `["https://amzn.to/…"]` | required |
| `countries` | `["US","GB"]` | each link is checked from every country |
| `expectedTag` | `"yourtag-20"` | optional: flags links whose redirects never carry your id |
| `timeoutSecs`, `maxConcurrency` | `20`, `5` | |

## Check every week automatically

In Apify Console: save your input as a **Task**, add a **Schedule** (e.g. every Monday), and an **Integration** (email, Slack or webhook) on *Run succeeded*.

## License

MIT for the example code in this repo. The Actor itself runs on Apify under its own terms.
