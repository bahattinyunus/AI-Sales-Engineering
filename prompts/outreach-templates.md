# 🎯 AI-Sales-Engineering: Outreach Templates

This document provides specialized templates for different outreach personas. These are designed to be used as base templates which the LLM then populates with hyper-personalized data.

---

## 1. The "Technical Peer" (Engineer to Engineer)
**Context**: Best for selling technical tools, APIs, or infrastructure.
**Logic**: Focus on efficiency, technical debt, and "showing" vs "telling".

```markdown
Subject: Question about {{specific_tech_stack_component}} at {{company}}

Hi {{first_name}},

I was looking at {{company}}'s tech blog and noticed you're scaling your {{database_type}} infrastructure. 

Usually, when teams reach that scale, {{specific_pain_point}} becomes a major bottleneck for the dev team. We built a way to automate {{automation_task}} without {{trade_off}}.

If you're dealing with that right now, I have a quick architecture diagram I can send over. Worth a look?
```

---

## 2. The "ROI-Driven Founder" (Founder to Founder)
**Context**: High-level value, focus on bottom-line impact.
**Logic**: Very short, no fluff, direct ROI link.

```markdown
Subject: {{company}} / SDR Efficiency

Hi {{first_name}},

I noticed {{company}} is aggressively hiring for sales roles. 

Most founders realize that 70% of SDR time is wasted on data cleaning. We've open-sourced a framework that uses AI to handle the entire enrichment loop, effectively tripling output per head.

I recorded a 2-minute video on how this fits into your current stack. Should I send it here?
```

---

## 3. The "LinkedIn News Trigger"
**Context**: Triggered by a specific event (Funding, New Hire, Award).
**Logic**: The first sentence is the "Hook" based on the news.

```markdown
Subject: Congrats on {{news_event}}!

Hi {{first_name}},

Congratulations on the {{news_event}} – saw the announcement on LinkedIn this morning.

With the new {{department}} expansion, I imagine {{specific_operational_challenge}} is high on your priority list. We've been helping companies in {{industry}} automate the heavy lifting of {{relevant_task}} so your new hires can focus on closing.

Curious if you've explored using Agentic AI for this yet?
```
