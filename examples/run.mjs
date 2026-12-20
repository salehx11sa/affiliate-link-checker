import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor("awalbawal/affiliate-link-checker").call({
  links: ["https://amzn.to/3Kc6P7A"],
  countries: ["US"],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const r of items) console.log(r.country, r.verdict, r.inputUrl, "→", r.landingUrl);
