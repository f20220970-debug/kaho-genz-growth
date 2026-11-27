# Sources and assumptions

Every input is either a **Fact** with a citation, or an **Assumption** with the range tested. Nothing in this repo comes from Kaho's internal data — it was built before any access to it.

## Facts

| Figure | Value | Source |
| --- | --- | --- |
| Social stigma as a barrier to seeking therapy | **41.7%** worried about others' reactions | Dhanasekaran et al., *Exploring Socio-Cultural Challenges and Opportunities in Designing Mental Health Chatbots for Adolescents in India* (arXiv:2503.08562). Survey of 278 adolescents, mean age 19, 74% female, primarily urban; 12 follow-up interviews |
| Self-stigma | **11.2%** would feel inadequate for needing therapy | same |
| Never accessed a mental health service | **66.7%** | same |
| Used a chatbot for a personal issue | **25%**, of whom **77%** found it helpful | same |
| Used a dedicated mental health app | **8.6%** | same |
| Most desired chatbot feature: anonymity | **60%** | same |
| Top chatbot concern: privacy | **67%** (then lack of personal connection 47%, cost 42%, reliability 32%) | same |
| Prefer text over voice | **69%** text, 7% voice, 23% both | same |
| Preferred English | **94%** — *survey was conducted entirely in English with an urban sample, so this figure is biased toward English and is treated as weak evidence* | same |
| Rarely or never discuss mental health with family | **61%** | same |
| Discuss with friends at least occasionally | **63%** | same |
| Abandoned a mental health chatbot at registration | *"if it takes your phone number and email address, that feeling of being anonymous goes away"* | same, interview quote |
| Indian youth using AI tools for emotional support | **57%** | Youth Pulse Survey, Youth Ki Awaaz & Youth Leaders for Active Citizenship, Aug 2025 (~500 respondents aged 13–35), via Health Policy Watch |
| Talk to AI after midnight regularly | **43%** | same |
| Tell AI things they'd never tell friends or family | **40%** (52% among young women) | same |
| Use AI during anxious moments, school-aged respondents | **88%** | same |
| Worry AI could increase social isolation | **67%**; **58%** have privacy concerns | same |
| India mental health treatment gap | **>83%** of those with needs receive no care | cited in Health Policy Watch (PMC6278227) |
| Kaho week-1 paid conversion | **2%** of users buy a paid plan within a week of registering | Kaho job description |

## Assumptions

| Assumption | Base | Range tested | Why it matters |
| --- | --- | --- | --- |
| Monthly plan price | ₹499 | ₹199 – ₹999 | Swings LTV/CAC by **1.42** — the largest single lever in the model |
| Paid retention | 3 months | 1.5 – 6 months | Swings LTV/CAC by **1.32** |
| Creative quality multiplier on paid conversion | 1.6× baseline for creator-led | 0.5 – 2.0 | Swings LTV/CAC by **0.82** — less than either commercial assumption above |
| Channel CPIs | ₹12 – ₹55 | — | Plausible Indian app-install prices, **not Kaho's actuals**. The comparison between channels is what carries the argument, not the absolute values |
| Install-to-registration rates | 0.45 – 0.75 by channel | — | Directional; the registration lever tests a 15-point recovery |

Both commercial assumptions move the answer more than creative quality does. That is why the memo asks for the real figures first.
