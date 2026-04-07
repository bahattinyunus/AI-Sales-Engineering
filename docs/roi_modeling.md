# 📊 ROI Modeling for AI Sales Engineering

Understanding the unit economics of AI-driven sales is critical for justifying the technical investment.

## 1. The Multiplier Effect
The `tools/simulator.py` script uses a baseline of **3.0x efficiency**. Here is why:

1. **Volume Expansion**: A human can research 20 leads/hour. An AI agent (via Clay/n8n) can research 2,000 leads/hour.
2. **Quality (Conversion) Lift**: Hyper-personalization typically increases reply rates from 1% to 3-5%.
3. **Cost Reduction**: Replacing expensive sales ops tools or outsourced researchers with tokens.

## 2. Unit Cost Breakdown

| Item | Traditional SDR | AI Sales Engineering |
| :--- | :--- | :--- |
| **Lead Sourcing** | $1.00 - $2.00 | $0.10 (API) |
| **Research/Enrichment** | $5.00 (Human time) | $0.05 (GPT-4o tokens) |
| **Copywriting** | $2.00 (Human time) | $0.01 (Claude 3.5 tokens) |
| **Total per Lead** | **$8.00** | **$0.16** |

## 3. The "Cost of Quality"
While AI is cheaper per unit, the **high-density** approach focuses on *spending more on the right leads*.
- Instead of sending 10,000 generic emails for $1,000.
- We send 1,000 highly researched emails for $160.
- **Result**: Usually 2x more meetings for 15% of the cost.

## 4. Running the Simulator
To see these numbers in action for your specific business Case:

```bash
python tools/simulator.py --leads 5000 --conv 0.03 --ltv 10000 --cost 10
```
- `--leads`: Total target market size.
- `--conv`: your current baseline conversion.
- `--ltv`: Year 1 value of a customer.
- `--cost`: Current human cost to process one lead.
