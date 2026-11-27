"""What a creative is worth, not what it costs.

The JD asks for creatives that "bring the right users and not just cheap
installs". This module is the arithmetic behind that sentence, so the claim
can be checked rather than asserted.

Kaho's one disclosed number is that 2% of users buy a paid plan within a week
of registering. Everything else here is a parameter with a tested range, not a
figure I have. The point is not to predict Kaho's CAC -- I cannot -- but to
show how far a channel's install price can be wrong before it stops mattering.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

WEEK1_PAID_RATE = 0.02          # disclosed by Kaho
ASSUMED_PRICE_INR = 499.0       # ASSUMPTION: monthly plan, range tested 199-999
ASSUMED_RETENTION_MONTHS = 3.0  # ASSUMPTION: paid lifetime, range tested 1.5-6


@dataclass(frozen=True)
class Channel:
    """One acquisition route, priced per install."""
    name: str
    cpi_inr: float              # cost per install
    register_rate: float        # installs that complete registration
    quality: float              # paid conversion relative to the 2% baseline
    price_inr: float = ASSUMED_PRICE_INR
    retention_months: float = ASSUMED_RETENTION_MONTHS

    @property
    def paid_rate(self) -> float:
        """Paid conversions per install."""
        return self.register_rate * WEEK1_PAID_RATE * self.quality

    @property
    def cac_inr(self) -> float:
        if self.paid_rate <= 0:
            return float("inf")
        return self.cpi_inr / self.paid_rate

    @property
    def ltv_inr(self) -> float:
        return self.price_inr * self.retention_months

    @property
    def ltv_cac(self) -> float:
        return self.ltv_inr / self.cac_inr if self.cac_inr else float("inf")

    @property
    def viable(self) -> bool:
        return self.ltv_cac >= 1.0


# Illustrative channels. The CPIs are plausible Indian app-install prices, not
# Kaho's actuals; the comparison between them is what carries the argument.
CHANNELS: list[Channel] = [
    Channel("Broad paid install (cheap, untargeted)", cpi_inr=12.0,
            register_rate=0.45, quality=0.5),
    Channel("Creator-led, in-segment", cpi_inr=38.0,
            register_rate=0.70, quality=1.6),
    Channel("Search / app-store intent", cpi_inr=55.0,
            register_rate=0.75, quality=2.0),
    Channel("College and community partnerships", cpi_inr=25.0,
            register_rate=0.65, quality=1.3),
]


def ranked() -> list[Channel]:
    return sorted(CHANNELS, key=lambda c: -c.ltv_cac)


def cheap_install_trap() -> dict:
    """How much cheaper a low-quality channel must be to break even.

    This is the number the JD's sentence implies but does not state: a channel
    converting at half the baseline has to be more than three times cheaper per
    install than a creator channel converting at 1.6x, just to tie. Install
    price is the least informative number in the media plan.
    """
    cheap = CHANNELS[0]
    good = CHANNELS[1]
    breakeven_cpi = good.cpi_inr * (cheap.paid_rate / good.paid_rate)
    return {
        "cheap_channel": cheap.name,
        "cheap_cpi": cheap.cpi_inr,
        "cheap_cac": round(cheap.cac_inr),
        "quality_channel": good.name,
        "quality_cpi": good.cpi_inr,
        "quality_cac": round(good.cac_inr),
        "cpi_cheaper_by_x": round(good.cpi_inr / cheap.cpi_inr, 1),
        "yet_cac_higher_by_pct": round((cheap.cac_inr / good.cac_inr - 1) * 100, 1),
        "cheap_cpi_needed_to_tie": round(breakeven_cpi, 1),
        "ie_must_be_cheaper_still_by_x": round(cheap.cpi_inr / breakeven_cpi, 1),
    }


def breakeven_paid_rate(channel: Channel | None = None) -> dict:
    """The week-1 paid rate at which a channel just pays for itself.

    This is the number that decides whether Kaho should be buying media at all.
    Against the disclosed 2%, it says how far off breakeven the business is --
    and the answer turns out to be a small distance, which is why conversion
    work beats media buying here.
    """
    c = channel or CHANNELS[1]
    required = c.cpi_inr / (c.register_rate * c.quality * c.ltv_inr)
    return {
        "channel": c.name,
        "disclosed_week1_paid_rate": WEEK1_PAID_RATE,
        "breakeven_week1_paid_rate": round(required, 4),
        "gap_pct_points": round((required - WEEK1_PAID_RATE) * 100, 2),
        "relative_lift_needed_pct": round((required / WEEK1_PAID_RATE - 1) * 100, 1),
        "implication": ("Close to breakeven, not far from it. A lift of this "
                        "size is reachable from onboarding and first-session "
                        "experience alone, which is why the registration lever "
                        "is the first thing to test."),
    }


def registration_lever(drop_recovered: float = 0.15) -> dict:
    """The cheapest growth lever is probably not a creative at all.

    Published research finds anonymity is the most wanted feature and privacy
    the top concern, and records a user abandoning a mental health chatbot at
    sign-up because it asked for a phone number and an email. Registration
    sits upstream of every rupee of paid spend, so recovering part of that
    drop-off multiplies every channel at once.
    """
    base = CHANNELS[1]
    better = replace(base, register_rate=min(1.0, base.register_rate + drop_recovered))
    return {
        "channel": base.name,
        "register_rate_before": base.register_rate,
        "register_rate_after": better.register_rate,
        "cac_before": round(base.cac_inr),
        "cac_after": round(better.cac_inr),
        "cac_reduction_pct": round((1 - better.cac_inr / base.cac_inr) * 100, 1),
        "note": ("Costs no media budget and applies to every channel "
                 "simultaneously -- test it before buying more installs."),
    }


def sensitivity(lever: str, values: list[float], channel: Channel | None = None
                ) -> list[dict]:
    """Vary one assumption, hold the rest, and report LTV/CAC."""
    base = channel or CHANNELS[1]
    out = []
    for v in values:
        c = replace(base, **{lever: v})
        out.append({"lever": lever, "value": v,
                    "cac_inr": round(c.cac_inr),
                    "ltv_cac": round(c.ltv_cac, 2),
                    "viable": c.viable})
    return out


def swing(rows: list[dict]) -> float:
    vals = [r["ltv_cac"] for r in rows]
    return round(max(vals) - min(vals), 2)


def what_i_would_need_from_kaho() -> list[str]:
    """The inputs that would turn this model from a frame into a plan."""
    return [
        "Actual plan price and paid retention curve (both are assumptions here).",
        "Install-to-registration drop-off, split by acquisition source.",
        "Whether the 2% week-1 figure is per install or per registration.",
        "Current blended CPI and which channels it averages over.",
        "Whether paid users differ from free users on day-1 message count.",
    ]
