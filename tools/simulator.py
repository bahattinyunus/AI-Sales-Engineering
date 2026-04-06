import argparse

def calculate_roi(leads, conversion_rate, ltv, cost_per_lead, ai_efficiency_multiplier=3.0):
    """
    Calculates ROI for Traditional vs. AI-Driven Sales.
    
    leads: Total number of leads attempted.
    conversion_rate: Baseline conversion rate (e.g., 0.05 for 5%).
    ltv: Life-Time Value of a customer.
    cost_per_lead: Cost to acquire/process one lead manually.
    ai_efficiency_multiplier: How much more efficient AI is (default 3x).
    """
    
    # Traditional Sales Math
    trad_cost = leads * cost_per_lead
    trad_customers = leads * conversion_rate
    trad_revenue = trad_customers * ltv
    trad_roi = (trad_revenue - trad_cost) / trad_cost * 100
    
    # AI-Driven Sales Math
    # In AI systems, cost per lead is typically lower (automation) but leads processed is much higher.
    ai_cost_per_lead = cost_per_lead / ai_efficiency_multiplier
    ai_leads = leads * ai_efficiency_multiplier # AI processes more leads in same time
    ai_conversion_rate = conversion_rate * 1.5 # Hyper-personalization usually bumps conversion
    
    ai_total_cost = ai_leads * ai_cost_per_lead
    ai_customers = ai_leads * ai_conversion_rate
    ai_revenue = ai_customers * ltv
    ai_roi = (ai_revenue - ai_total_cost) / ai_total_cost * 100
    
    print("-" * 50)
    print("      AI-SALES-ENGINEERING ROI SIMULATOR      ")
    print("-" * 50)
    print(f"{'Metric':<25} | {'Traditional':<15} | {'AI-Driven':<15}")
    print("-" * 50)
    print(f"{'Leads Processed':<25} | {leads:<15} | {int(ai_leads):<15}")
    print(f"{'Cost Per Lead':<25} | ${cost_per_lead:<14} | ${ai_cost_per_lead:<14.2f}")
    print(f"{'Conversion Rate':<25} | {conversion_rate*100:<14.1f}% | {ai_conversion_rate*100:<14.1f}%")
    print(f"{'Total Cost':<25} | ${trad_cost:<14,.0f} | ${ai_total_cost:<14,.0f}")
    print(f"{'Total Customers':<25} | {int(trad_customers):<14} | {int(ai_customers):<14}")
    print(f"{'Total Revenue':<25} | ${trad_revenue:<14,.0f} | ${ai_revenue:<14,.0f}")
    print("-" * 50)
    print(f"{'NET ROI':<25} | {trad_roi:<14.1f}% | {ai_roi:<14.1f}%")
    print("-" * 50)
    print(f"CONCLUSION: AI-Sales increases NET ROI by {ai_roi - trad_roi:.1f}%")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sales ROI Simulator")
    parser.add_argument("--leads", type=int, default=1000, help="Total leads")
    parser.add_argument("--conv", type=float, default=0.02, help="Conversion rate (0.02 = 2%)")
    parser.add_argument("--ltv", type=int, default=5000, help="Customer Life Time Value")
    parser.add_argument("--cost", type=int, default=5, help="Manual cost per lead")
    
    args = parser.parse_args()
    calculate_roi(args.leads, args.conv, args.ltv, args.cost)
