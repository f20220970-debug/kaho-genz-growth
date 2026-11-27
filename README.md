# Kaho: who it's for, and what I'd test before spending

Positioning, creative briefs and acquisition arithmetic for [Kaho](https://kaho.app), an AI therapy app for Gen-Z India. **Built for a Marketing Lead application**, from published research, before any access to Kaho's own data.

📊 **[Results](https://f20220970-debug.github.io/kaho-genz-growth/)** · [Positioning memo](reports/positioning_memo.md) · [Creative briefs](reports/creative_briefs.md) · [Sources and assumptions](data/SOURCES.md)

---

## Three findings

**1. The competitor is ChatGPT, not a therapy app.** 25% of Indian adolescents have used a chatbot for a personal problem against 8.6% who have used any mental health app — **2.9× more** — and 77% of them found it helpful. So the creative problem is narrow: *why not just ask ChatGPT?* All three briefs answer it in the first three seconds.

**2. The barrier is being seen, not feeling broken.** Social stigma (41.7%) outweighs self-stigma (11.2%) **3.7 to 1**. Most category advertising addresses the 11.2%. Kaho should sell privacy and ordinariness, not recovery.

**3. Sign-up probably leaks more than creative does.** Anonymity is the most wanted feature (60%), privacy the top concern (67%), and the research records a user abandoning a mental health chatbot mid-registration over a phone number and email. Recovering 15 points of that drop-off cuts CAC **17.6%** across every channel at once, at zero media cost.

## The arithmetic behind "the right users, not cheap installs"

| Channel | CPI | Cost per paying user | Breakeven week-1 paid rate |
| --- | ---: | ---: | ---: |
| College and community partnerships | ₹25 | ₹1,479 | 1.98% |
| Creator-led, in-segment | ₹38 | ₹1,696 | 2.27% |
| Search / app-store intent | ₹55 | ₹1,833 | 2.45% |
| Broad paid install | **₹12** | **₹2,667** | 3.56% |

The cheapest channel costs **3.2× less per install** and **57% more per paying user**. To merely tie, its CPI would have to fall another 1.6×.

Against Kaho's disclosed **2.0%** week-1 paid conversion, creator-led acquisition breaks even at **2.27%** — a 13% relative lift away. **Paid acquisition is at the edge of working, not comfortably inside it**, so the first job is that 13%, and the sign-up lever alone is worth more than it.

## Honest about what's assumed

Plan price (₹499) and paid retention (3 months) are **my assumptions, not Kaho's numbers**, and they swing LTV/CAC by 1.42 and 1.32 — both more than creative quality's 0.82. If the real figures differ much, the conclusion changes. That is the first thing I'd ask for.

## Run it

```bash
python -m pytest -q        # 12 tests
python src/build_docs.py   # rebuild the results page
```

The tests fail if the premises stop holding — if general-chatbot use ever falls below mental-health-app use, if the cheapest CPI stops being the worst CAC, or if creative quality starts moving the answer more than price and retention do.
