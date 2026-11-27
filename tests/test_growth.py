"""Tests that fail if the memo's premises stop holding.

Marketing arguments usually can't be unit-tested. These can, because the
argument rests on arithmetic over published figures rather than on taste.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import funnel as F  # noqa: E402
import segments as S  # noqa: E402


# --- the three findings -----------------------------------------------------

def test_social_stigma_dominates_self_stigma():
    v = S.stigma_framing()
    assert v["ratio"] == 3.7
    assert v["social_stigma_pct"] > 3 * v["self_stigma_pct"]


def test_general_chatbots_outreach_mental_health_apps():
    """If this ever reverses, the 'competitor is ChatGPT' framing is wrong."""
    v = S.real_competitor()
    assert v["multiple"] == 2.9
    assert v["used_general_chatbot_pct"] > v["used_mental_health_app_pct"]
    assert v["found_chatbot_helpful_pct"] >= 70


def test_privacy_outranks_cost_as_a_concern():
    """The reason the memo leads with privacy rather than price."""
    assert S.PRIVACY_TOP_CONCERN_PCT > 42.0  # cost was 42%
    assert S.WANT_ANONYMITY_PCT >= 60.0


# --- the cheap-install trap -------------------------------------------------

def test_cheapest_cpi_is_the_worst_cac():
    cheap = min(F.CHANNELS, key=lambda c: c.cpi_inr)
    worst = max(F.CHANNELS, key=lambda c: c.cac_inr)
    assert cheap.name == worst.name


def test_cheap_channel_is_cheaper_per_install_yet_dearer_per_customer():
    t = F.cheap_install_trap()
    assert t["cpi_cheaper_by_x"] == 3.2
    assert t["yet_cac_higher_by_pct"] == 57.2
    assert t["cheap_cac"] > t["quality_cac"]


def test_ranking_by_cpi_differs_from_ranking_by_cac():
    """The whole point: install price ranks creatives in the wrong order."""
    by_cpi = [c.name for c in sorted(F.CHANNELS, key=lambda c: c.cpi_inr)]
    by_cac = [c.name for c in sorted(F.CHANNELS, key=lambda c: c.cac_inr)]
    assert by_cpi != by_cac


# --- breakeven --------------------------------------------------------------

def test_creator_channel_is_just_short_of_breakeven():
    v = F.breakeven_paid_rate()
    assert v["breakeven_week1_paid_rate"] == 0.0227
    assert v["disclosed_week1_paid_rate"] == 0.02
    assert 10 <= v["relative_lift_needed_pct"] <= 20


def test_partnerships_clear_breakeven_today_and_broad_paid_does_not():
    part = next(c for c in F.CHANNELS if c.name.startswith("College"))
    broad = next(c for c in F.CHANNELS if c.name.startswith("Broad"))
    assert F.breakeven_paid_rate(part)["breakeven_week1_paid_rate"] < F.WEEK1_PAID_RATE
    assert F.breakeven_paid_rate(broad)["breakeven_week1_paid_rate"] > 0.03


def test_registration_lever_beats_the_breakeven_gap():
    """Why onboarding is tested before any media plan.

    The sign-up lever is worth more CAC than the gap to breakeven costs.
    """
    lever = F.registration_lever()
    gap = F.breakeven_paid_rate()["relative_lift_needed_pct"]
    assert lever["cac_reduction_pct"] > gap


# --- honesty about assumptions ----------------------------------------------

def test_commercial_assumptions_move_more_than_creative_quality():
    """The memo says so; this checks it stays true."""
    price = F.swing(F.sensitivity("price_inr", [199, 499, 999]))
    retention = F.swing(F.sensitivity("retention_months", [1.5, 3, 6]))
    quality = F.swing(F.sensitivity("quality", [0.5, 1.6, 2.0]))
    assert price > quality and retention > quality


def test_every_segment_names_evidence_and_a_thing_not_to_say():
    assert len(S.SEGMENTS) == 3
    for seg in S.SEGMENTS:
        assert "%" in seg.evidence
        assert len(seg.do_not_say) > 30
        assert seg.moment and seg.channel


def test_open_questions_are_recorded():
    qs = F.what_i_would_need_from_kaho()
    assert len(qs) >= 5
    assert any("2%" in q for q in qs)
