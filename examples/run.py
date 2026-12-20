import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])


def field(obj, camel, snake):
    """apify-client 1.x/2.x returns a dict, 3.x returns an object."""
    return obj[camel] if isinstance(obj, dict) else getattr(obj, snake)

run = client.actor("awalbawal/affiliate-link-checker").call(run_input={
    "links": ["https://amzn.to/3Kc6P7A", "https://www.amazon.com/dp/B08N5WRWNW"],
    "countries": ["US", "GB"],
    # "expectedTag": "yourtag-20",
})

rows = list(client.dataset(field(run, "defaultDatasetId", "default_dataset_id")).iterate_items())
fine = {"OK", "REACHED_PAGE_NOT_SEEN", "NOT_MEASURED"}
for r in rows:
    mark = "  " if r["verdict"] in fine else "!!"
    print(f'{mark} {r["country"]}  {r["verdict"]:<24} {r["inputUrl"]}')
    if r["verdict"] not in fine:
        print(f'     → {r.get("reason")}')
