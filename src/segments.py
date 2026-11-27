"""Who Kaho is for, built from published research rather than from personas.

Every number below is cited in data/SOURCES.md. Where a figure is an estimate
of mine, it says so and carries the range I tested.

The organising finding is in `BARRIER_RATIO`: among Indian adolescents who have
not sought therapy, social stigma outweighs self-stigma roughly four to one.
People are not held back by thinking they are broken. They are held back by
being seen seeking help. That points marketing at privacy, not at healing.
"""
from __future__ import annotations

from dataclasses import dataclass

# --- published figures (data/SOURCES.md) ------------------------------------
SOCIAL_STIGMA_PCT = 41.7       # worry about others' reactions to seeking therapy
SELF_STIGMA_PCT = 11.2         # would feel inadequate for needing therapy
NEVER_ACCESSED_PCT = 66.7      # never accessed any mental health service
USED_CHATBOT_PERSONAL_PCT = 25.0   # have used a chatbot for a personal issue
CHATBOT_FOUND_HELPFUL_PCT = 77.0   # of those, found it helpful
USED_MH_APP_PCT = 8.6          # have used a dedicated mental health app
WANT_ANONYMITY_PCT = 60.0      # anonymity = most desired feature
PRIVACY_TOP_CONCERN_PCT = 67.0
PREFER_TEXT_PCT = 69.0
PREFER_ENGLISH_PCT = 94.0      # NOTE: survey was conducted in English (see memo)
RARELY_DISCUSS_WITH_FAMILY_PCT = 61.0
DISCUSS_WITH_FRIENDS_PCT = 63.0
YOUTH_USING_AI_EMOTIONALLY_PCT = 57.0
TELL_AI_WHAT_THEY_TELL_NOBODY_PCT = 40.0
POST_MIDNIGHT_USE_PCT = 43.0
WOMEN_TELL_AI_ONLY_PCT = 52.0

# Kaho's own disclosed number.
KAHO_WEEK1_PAID_PCT = 2.0

BARRIER_RATIO = round(SOCIAL_STIGMA_PCT / SELF_STIGMA_PCT, 1)


@dataclass(frozen=True)
class Segment:
    name: str
    who: str
    moment: str              # when they would actually open the app
    barrier: str             # what stops them today
    evidence: str            # the published figure this rests on
    message: str             # what Kaho should say to them
    channel: str
    do_not_say: str          # the line that would lose this segment

    def brief_line(self) -> str:
        return f"{self.name} | {self.moment} | {self.message}"


SEGMENTS: list[Segment] = [
    Segment(
        name="The 2 a.m. overthinker",
        who="18-24, urban, already talks to ChatGPT when the spiral starts",
        moment="After midnight, alone, phone in hand, nothing resolved",
        barrier=("Not stigma -- they have already crossed that line with a "
                 "general chatbot. The barrier is that nothing makes them "
                 "switch from a tool they already trust and pay nothing for."),
        evidence=(f"{POST_MIDNIGHT_USE_PCT}% of young Indians regularly talk to "
                  f"AI after midnight; {USED_CHATBOT_PERSONAL_PCT}% have used a "
                  f"chatbot for a personal issue and {CHATBOT_FOUND_HELPFUL_PCT}% "
                  f"of those found it helpful"),
        message=("ChatGPT agrees with you. Kaho is built with therapists to "
                 "push back -- and it remembers what you said last week."),
        channel="Instagram Reels, late-evening slots; ChatGPT-comparison hooks",
        do_not_say=("Anything that frames them as unwell. They do not think "
                    "they have a problem; they think they have a night."),
    ),
    Segment(
        name="The priced-out considerer",
        who="20-26, has looked up therapy, saw the per-session price, closed the tab",
        moment="After a specific trigger -- a breakup, a result, a fight at home",
        barrier=("Cost, plus not knowing who to approach. They have intent "
                 "already; nobody has to convince them therapy is real."),
        evidence=(f"{NEVER_ACCESSED_PCT}% have never accessed a mental health "
                  f"service, and only {USED_MH_APP_PCT}% have used a mental "
                  f"health app -- the intent is not converting anywhere"),
        message=("The thing you looked up in March, at a price you can "
                 "actually say yes to. Built with therapists."),
        channel="Search and app-store intent; therapist and college partnerships",
        do_not_say=("'Cheaper than therapy.' It invites the comparison Kaho "
                    "loses on credibility. Lead with access, not with price."),
    ),
    Segment(
        name="The one who can't say it at home",
        who="18-22, living with family, no private room and no private moment",
        moment="Any time they can hold a phone without being read over",
        barrier=("Being observed. Not the app -- the sign-up. A phone number "
                 "and an email are the moment anonymity dies."),
        evidence=(f"anonymity is the most wanted feature ({WANT_ANONYMITY_PCT}%), "
                  f"privacy the top concern ({PRIVACY_TOP_CONCERN_PCT}%), and "
                  f"{RARELY_DISCUSS_WITH_FAMILY_PCT}% rarely or never discuss "
                  f"mental health with family"),
        message=("Nobody has to know. No session to book, no one to tell, "
                 "nothing on a bill."),
        channel="Creator-led, confessional format; peer-to-peer, never authority-led",
        do_not_say=("'Talk to someone.' For this segment the whole point is "
                    "that there is no someone."),
    ),
]


def stigma_framing() -> dict:
    """The single finding that should decide Kaho's positioning."""
    return {
        "social_stigma_pct": SOCIAL_STIGMA_PCT,
        "self_stigma_pct": SELF_STIGMA_PCT,
        "ratio": BARRIER_RATIO,
        "implication": ("Being seen seeking help is the barrier, roughly "
                        f"{BARRIER_RATIO}x more than feeling inadequate for "
                        "needing it. Marketing should sell privacy and "
                        "ordinariness, not recovery."),
    }


def real_competitor() -> dict:
    """Kaho's switching battle is not against therapy apps.

    Three times as many young people have used a general chatbot for a personal
    problem as have used any mental health app, and most of them found it
    helpful. The competitor is a free tool they already trust.
    """
    return {
        "used_general_chatbot_pct": USED_CHATBOT_PERSONAL_PCT,
        "used_mental_health_app_pct": USED_MH_APP_PCT,
        "multiple": round(USED_CHATBOT_PERSONAL_PCT / USED_MH_APP_PCT, 1),
        "found_chatbot_helpful_pct": CHATBOT_FOUND_HELPFUL_PCT,
        "implication": ("Creative has to answer 'why not just ask ChatGPT', "
                        "explicitly, in the first three seconds. Every brief "
                        "in reports/creative_briefs.md does."),
    }
