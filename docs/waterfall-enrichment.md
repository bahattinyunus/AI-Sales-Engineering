# 🌊 Waterfall Enrichment: The Gold Standard

Waterfall Enrichment is a technique where multiple data providers are queried sequentially to maximize hit rates while minimizing costs.

## 1. The Multi-Step Logic
Instead of relying on a single provider (e.g., Apollo), we "cascading" our queries:

1. **Step 1: LinkedIn Mining**. Extract the profile URL and basic company name.
2. **Step 2: Pro-Level Search (Apollo/Lusha)**. Use high-volume tools for initial email identification.
3. **Step 3: Finding Mobile (ContactOut)**. If the lead is a high-value prospect, specifically look for mobile numbers.
4. **Step 4: Cleanup (Dropcontact)**. Use localized tools for European/MENA data if US tools fail.
5. **Step 5: Verification (MillionVerifier/LeadValidator)**. Before sending, always verify the status.

## 2. Implementation in Clay
`Clay` is the industry standard for building these waterfalls.

- **Waterfall 1**: Query `Apollo` for work email.
- **Waterfall 2**: If `Apollo` is empty, query `Hunter.io`.
- **Waterfall 3**: If `Hunter.io` is empty, use `Clay's AI Scraping` to find email from the company website.

## 3. The Math of Hit-Rates
| Provider | Typical Hit Rate | Cumulative Hit Rate |
| :--- | :--- | :--- |
| Apollo | 65% | 65% |
| + Hunter | 15% | 80% |
| + Dropcontact | 10% | 90% |
| + Manual Scrape | 5% | **95%** |

## Best Practices
- **Cost Efficiency**: Always start with the cheapest provider.
- **Data Freshness**: Check the "Updated At" timestamp.
- **Privacy Compliance**: Ensure you lead with "Legitimate Interest" logic for LinkedIn-based waterfalls.
