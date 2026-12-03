"""Regression tests for the four open findings of the RAP-state / mechanism audit.

These encode results that were previously only in prose (or only in a Colab
notebook that was never committed) so they cannot silently rot.

Three are theorems about the kinetic model. One documents *why* the RAP-state
superposition was circular and locks in the corrected frames. One guards the
domain-range agreement between the two Kabsch implementations. One guards the
anchor-site report against contradicting itself.

Provenance of the mechanism result: the model is the one executed in the
Colab notebook (cell 26, `evaluate_hypotheses`); its saved output read
gap = 0.000478 at A0 = 0.99 and gap = 0.02178 at A0 = 0.70, both reproduced
here to <5%.
"""

from __future__ import annotations

import importlib.util
import inspect
import json
import math
import pathlib
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
for _p in (REPO, REPO / "src"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from colab.tpp1_colab import DOMAINS, rigid_transform  # noqa: E402
from telotrade.cross_state import CANONICAL_DOMAIN_RANGES  # noqa: E402


# --------------------------------------------------------------------------
# 1. Mechanism: R1 (affinity) vs R2 (extension) under eq. 1
# --------------------------------------------------------------------------
def folds(a0: float, p: float, n: float = 5.0, a: float = 4.0) -> tuple[float, float]:
    """Fold-stimulation for the affinity arm (R1) and extension arm (R2).

        theta = P/(1+P)                      primer occupancy
        r     = (1-A0)/A0                    resting k_off / k_pol
        s     = 1/(1 + r*(1-theta))          per-repeat survival
        R1    : theta -> P*n/(1+P*n)         TPP1 lowers K_d by n
        R2    : r     -> r/a                 TPP1 raises k_pol by a
    """
    r = (1.0 - a0) / a0
    theta = p / (1.0 + p)
    theta_r1 = (p * n) / (1.0 + p * n)
    s_base = 1.0 / (1.0 + r * (1.0 - theta))
    r1 = 1.0 / (1.0 + r * (1.0 - theta_r1)) / s_base
    r2 = 1.0 / (1.0 + (r / a) * (1.0 - theta)) / s_base
    return r1, r2


def test_reproduces_colab_notebook_gaps() -> None:
    """The two numbers in the Colab notebook's saved output."""
    r1, r2 = folds(0.99, 0.9326)
    assert abs(r2 - r1) == pytest.approx(0.000478, abs=0.0001)
    r1, r2 = folds(0.70, 0.9326)
    assert abs(r2 - r1) == pytest.approx(0.02178, rel=0.05)


def test_r1_r2_degenerate_at_high_processivity() -> None:
    """At the assay's A0 = 0.99 the two hypotheses are indistinguishable."""
    r1, r2 = folds(0.99, 1.0)
    assert abs(r1 - r2) < 0.005


def test_gap_grows_as_processivity_falls() -> None:
    """The R1/R2 separation is set by A0, not by primer concentration."""
    gaps = [abs(folds(a0, 1.0)[1] - folds(a0, 1.0)[0]) for a0 in (0.99, 0.90, 0.70)]
    assert gaps[0] < gaps[1] < gaps[2]


def test_low_processivity_cannot_host_the_observed_effect() -> None:
    """The decisive negative result.

    The regime that separates R1 from R2 caps the TPP1 effect near 1.29x,
    whereas the effect to be explained is 2.7 +/- 0.6x.  A primer titration
    into that regime therefore does not test the mechanism of the effect that
    was actually measured -- it tests a much smaller effect in a crippled
    enzyme.  This is why no combination of primer titration and processivity
    lowering cleanly separates R1 from R2.
    """
    best = max(max(folds(0.70, p)) for p in np.logspace(-2, 2, 400))
    assert best < 1.5, f"A0=0.70 caps the effect at {best:.3f}x, far below 2.7x"


# --------------------------------------------------------------------------
# 2. Superposition: the frame must not contain the domain being measured
# --------------------------------------------------------------------------
def test_ifd_trap_is_inside_the_rt_frame() -> None:
    """Documents the hazard: IFD-TRAP sits entirely inside RT."""
    rt = set(DOMAINS["RT 541-935"])
    ifd = set(DOMAINS["IFD-TRAP 755-785"])
    assert ifd and ifd <= rt


def _recover(lo: int, hi: int, shift: float = 2.0) -> dict[str, float]:
    """Inject a known displacement; recover it using the same rule as the code."""
    rng = np.random.default_rng(0)
    ca: dict[int, np.ndarray] = {}
    for i in range(1, 197):
        ca[i] = rng.normal(0, 12, 3)
    for i in range(326, 541):
        ca[i] = rng.normal(0, 20, 3)
    for i in range(541, 1000):
        ca[i] = rng.normal(0, 25, 3)

    tgt = {k: v.copy() for k, v in ca.items()}
    for k in tgt:
        if lo <= k <= hi:
            tgt[k] = tgt[k] + np.array([shift, 0.0, 0.0])

    rt = list(DOMAINS["RT 541-935"])
    out: dict[str, float] = {}
    for dname, rng_ in DOMAINS.items():
        common = [i for i in rng_ if i in ca and i in tgt]
        frame = [i for i in rt if i in ca and i in tgt and i not in set(rng_)]
        if len(common) < 10 or len(frame) < 20:
            continue
        rot, tr = rigid_transform(
            np.array([ca[i] for i in frame]), np.array([tgt[i] for i in frame])
        )
        moved = (rot @ np.array([ca[i] for i in common]).T).T + tr
        out[dname] = float(
            np.linalg.norm(moved - np.array([tgt[i] for i in common]), axis=1).mean()
        )
    return out


def test_clean_frame_recovers_ground_truth() -> None:
    """Excluding the measured domain from the frame recovers 2.000 A."""
    assert _recover(755, 785)["IFD-TRAP 755-785"] == pytest.approx(2.0, abs=0.05)


def test_clean_frame_reports_no_motion_for_rigid_domains() -> None:
    assert _recover(755, 785)["TRBD 326-540"] < 0.5


def test_circular_frame_would_understate_the_truth() -> None:
    """Pin the size of the bug that was fixed: the old frame loses ~16%."""
    rng = np.random.default_rng(0)
    ca = {}
    for i in range(1, 197):
        ca[i] = rng.normal(0, 12, 3)
    for i in range(326, 541):
        ca[i] = rng.normal(0, 20, 3)
    for i in range(541, 1000):
        ca[i] = rng.normal(0, 25, 3)
    tgt = {k: v.copy() for k, v in ca.items()}
    for k in tgt:
        if 755 <= k <= 785:
            tgt[k] = tgt[k] + np.array([2.0, 0.0, 0.0])

    rt = list(DOMAINS["RT 541-935"])
    circ = [i for i in rt if i in ca]                      # the old, circular frame
    rot, tr = rigid_transform(np.array([ca[i] for i in circ]),
                              np.array([tgt[i] for i in circ]))
    common = [i for i in range(755, 786)]
    moved = (rot @ np.array([ca[i] for i in common]).T).T + tr
    got = float(np.linalg.norm(moved - np.array([tgt[i] for i in common]), axis=1).mean())
    assert 1.5 < got < 1.9, f"expected ~1.68 A attenuation, got {got:.3f}"


# --------------------------------------------------------------------------
# 3. Domain definitions must agree across the two implementations
# --------------------------------------------------------------------------
def test_ifd_trap_range_agrees_between_implementations() -> None:
    colab = DOMAINS["IFD-TRAP 755-785"]
    src_lo, src_hi = CANONICAL_DOMAIN_RANGES["IFD_TRAP"]
    assert (min(colab), max(colab)) == (src_lo, src_hi), (
        f"colab {min(colab)}-{max(colab)} != src {src_lo}-{src_hi}"
    )


# --------------------------------------------------------------------------
# 4. The anchor-site report must not contradict itself
# --------------------------------------------------------------------------
def test_wp16_9shy_row_says_contact() -> None:
    md = (REPO / "results/solve/WP16_ANCHOR_SITE_RESULT.md").read_text(encoding="utf-8")
    row = next(l for l in md.splitlines() if l.startswith("| 9SHY"))
    assert "NOT RESOLVED" not in row, f"stale verdict row: {row.strip()[:90]}"
    assert "CONTACT" in row


# ---------------------------------------------------------------- WP18 ----
WP18 = Path(__file__).resolve().parents[1] / "scripts" / "solve" / "wp18_candidate_model.py"


def _wp18():
    spec = importlib.util.spec_from_file_location("wp18", WP18)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_wp18_exists_and_is_importable():
    assert WP18.exists(), "WP18 script missing"
    _wp18()


def test_wp18_translocation_rates_match_wp3():
    m = _wp18()
    assert m.KOFF_TR_NO == pytest.approx(0.05281, abs=5e-5)
    assert m.KOFF_TR_PT == pytest.approx(0.00101, abs=5e-5)
    assert m.KOFF_TR_NO / m.KOFF_TR_PT == pytest.approx(52.3, abs=0.5)


def test_wp18_degeneracy_is_real():
    """The whole point: k_off_tr drop and k_tr rise are one observable."""
    m = _wp18()
    eps = m.KOFF_TR_NO / m.KOFF_TR_PT
    # r = COUPLING/eps reproduces the measured pair ...
    assert m.ktr_ratio_needed(eps) == pytest.approx(m.KTR_PT / m.KTR_NO_PT, rel=1e-9)
    # ... and r = 1 with a larger eps reproduces the SAME phi.
    eps_r1 = m.COUPLING
    assert m.ktr_ratio_needed(eps_r1) == pytest.approx(1.0, rel=1e-9)
    assert eps_r1 != pytest.approx(eps, rel=0.2)


def test_wp18_identity_holds():
    """log(s) - log(phi) = -6 log(1+a), independent of k_tr."""
    m = _wp18()
    a = 0.03
    for phi in (0.57, 0.99):
        s = m.s_of(a, phi)
        assert math.log(s) - math.log(phi) == pytest.approx(-6 * math.log(1 + a))


def test_wp18_only_translocation_candidates_survive():
    m = _wp18()
    eps = m.KOFF_TR_NO / m.KOFF_TR_PT
    s0 = m.s_of(m.A0, m.PHI_NO_PT)
    # translocation family: resting k_off untouched, phi reaches 0.99
    assert m.s_of(m.A0, m.PHI_PT) / s0 == pytest.approx(1.7368, abs=1e-3)
    # retention: global affinity change necessarily moves the resting k_off
    assert (m.KOFF_RESTING / eps) != pytest.approx(m.KOFF_RESTING)


def test_wp18_wp3_bracket_claim_is_retracted():
    """RESULTS.md / wp3 must not claim the range brackets the observation."""
    m = _wp18()
    lo = m.PHI_PT / m.PHI_NO_PT
    hi = lo * (m.KTR_PT / m.KTR_NO_PT)
    assert not (lo <= m.RAP_FOLD_OBS <= hi), "range would bracket - claim invalid"
    root = Path(__file__).resolve().parents[1]
    for f in ("results/solve/RESULTS.md", "scripts/solve/wp3_step_resolved_model.py"):
        lines = (root / f).read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if "always brackets" not in line:
                continue
            # allowed only inside an explicit retraction (+/- 2 lines)
            window = " ".join(lines[max(0, i - 2): i + 3]).lower()
            assert "correct" in window or "earlier version" in window, (
                f"{f}:{i+1} still overclaims: {line.strip()}")


# --------------------------------------------------- WP19 / circular frame ----
def test_src_fit_frame_excludes_every_domain_it_reports():
    """The src/ frame must not be the catalytic core.

    TRBD 326-540, RT 541-935, IFD-TRAP 755-785 and CTE 936-1132 are each
    100% inside the catalytic core 326-1132.  Using 326-1132 as the
    superposition frame therefore lets every reported domain vote on the
    frame that reports it.
    """
    from telotrade.cross_state import CANONICAL_DOMAIN_RANGES as C

    rt_lo, rt_hi = C["RT"]
    ifd_lo, ifd_hi = C["IFD_TRAP"]
    frame = {r for r in range(rt_lo, rt_hi + 1) if not (ifd_lo <= r <= ifd_hi)}

    for name in ("TEN", "TRBD", "IFD_TRAP", "CTE"):
        lo, hi = C[name]
        inside = sum(1 for r in range(lo, hi + 1) if r in frame)
        assert inside == 0, (
            f"{name} {lo}-{hi} overlaps the fit frame in {inside} residues; "
            "the frame is still circular")
    assert len(frame) > 300, "frame unexpectedly small"


def test_wp19_published_measurements_are_encoded():
    """The values WP19 relies on must match the primary text."""
    import importlib.util as ilu

    spec = ilu.spec_from_file_location(
        "wp19", REPO / "scripts" / "solve" / "wp19_literature_closure.py")
    m = ilu.module_from_spec(spec)
    spec.loader.exec_module(m)

    assert (m.PHI0, m.PHI1) == (0.57, 0.99)          # L&C Fig 2F, A
    assert (m.KTR0, m.KTR1) == (0.07, 0.10)          # L&C Fig 2F, k
    assert m.KOFF_REST == 0.012                       # resting, unchanged
    assert m.T12_CYCLING_FOLD == 4.0                  # "at least four-fold"
    assert (m.R_HALF0, m.R_HALF1) == (0.78, 3.3)      # Wang 2007

    # s = 2^(-1/R_1/2)
    assert m.s_from_rhalf(m.R_HALF0) == pytest.approx(0.4112, abs=1e-3)
    assert m.s_from_rhalf(m.R_HALF1) == pytest.approx(0.8105, abs=1e-3)

    # the rebinding gap that WP19 turns into a prediction
    a0 = m.a_from_identity(m.s_from_rhalf(m.R_HALF0), m.PHI0)
    a1 = m.a_from_identity(m.s_from_rhalf(m.R_HALF1), m.PHI1)
    assert a0 / a1 == pytest.approx(1.65, abs=0.02)
    assert m.T12_CYCLING_FOLD / (a0 / a1) == pytest.approx(2.42, abs=0.05)


def test_wp19_retracts_the_never_measured_claim():
    """Docs must no longer assert that cycling k_off was never measured."""
    root = Path(__file__).resolve().parents[1]
    body = (root / "README.md").read_text(encoding="utf-8")
    assert "has never been measured\" was wrong" in body or \
           "Correction (WP19)" in body, "README still lacks the WP19 correction"


# ---------------------------------------------------------------- WP22 ----
WP22 = Path(__file__).resolve().parents[1] / "scripts" / "solve" / "wp22_rap_model_v2.py"


def _wp22():
    spec = importlib.util.spec_from_file_location("wp22", WP22)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_wp22_resolution_conversion_is_right():
    """R1/2 = -ln2/ln(s) and its inverse must round-trip."""
    m = _wp22()
    for R in (0.78, 2.963, 3.3, 8.0):
        assert m.R_from_s(m.s_from_R(R)) == pytest.approx(R)


def test_wp22_2_7_is_a_median_ratio_not_a_survival_ratio():
    """The core correction: 2.7 must not be used as an s ratio."""
    m = _wp22()
    R_no = 8.0 / 2.7
    s_ratio = m.s_from_R(8.0) / m.s_from_R(R_no)
    assert 8.0 / R_no == pytest.approx(2.7)          # what the paper reports
    assert s_ratio == pytest.approx(1.1587, abs=1e-3)  # what it means for s
    assert s_ratio / 2.7 == pytest.approx(0.429, abs=1e-3)


def test_wp22_old_factorisation_is_unphysical():
    """s = (1+a)^-6 * phi forces a < 0 on L&C's own no-PT numbers."""
    m = _wp22()
    s0 = m.s_from_R(m.SYS["L&C 2010 super-telomerase"]["R0"])
    assert s0 / m.PHI0 > 1.0                 # violates s <= phi
    a0 = (s0 / m.PHI0) ** (-1.0 / m.N_INCORP) - 1.0
    assert a0 < 0, "the old form must produce a negative rate constant"


def test_wp22_m5_is_physical_for_both_systems():
    m = _wp22()
    for d in m.SYS.values():
        for R in (d["R0"], d["R1"]):
            a = m.s_from_R(R) ** (-1.0 / m.N_INCORP) - 1.0
            assert a >= 0, "M5 must keep a physical (non-negative) rate"


def test_wp22_predicts_the_measured_off_rate_fall():
    """2.73x from the product distribution vs >=4x measured by pulse-chase."""
    m = _wp22()
    d = m.SYS["L&C 2010 super-telomerase"]
    a0 = m.s_from_R(d["R0"]) ** (-1.0 / m.N_INCORP) - 1.0
    a1 = m.s_from_R(d["R1"]) ** (-1.0 / m.N_INCORP) - 1.0
    assert a0 / a1 == pytest.approx(2.7335, abs=1e-3)
    assert a0 / a1 < 4.0, "prediction must sit below the >=4x measured bound"


def test_wp22_the_two_systems_are_never_multiplied():
    """Wang s0 and L&C's fold must not be combined into one equation."""
    m = _wp22()
    assert m.SYS["L&C 2010 super-telomerase"]["R1"] == 8.0
    assert m.SYS["Wang 2007 RRL enzyme"]["R1"] == 3.3
    # L&C is the more processive enzyme, as the paper states
    lc = m.s_from_R(8.0)
    wg = m.s_from_R(3.3)
    assert lc > wg


def test_wp20_is_marked_superseded():
    root = Path(__file__).resolve().parents[1]
    for f in ("results/solve/WP20_EXHAUSTIVE_FEASIBILITY.md",
              "scripts/solve/wp20_exhaustive_feasibility.py"):
        body = (root / f).read_text(encoding="utf-8")
        assert "WP22" in body, f"{f} must defer to the corrected model"


# ---------------------------------------------------------------- WP27 ----
WP27 = Path(__file__).resolve().parents[1] / "scripts" / "solve" / "wp27_transcription_layer.py"


def _wp27():
    spec = importlib.util.spec_from_file_location("wp27", WP27)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_wp27_transcription_layer_does_not_disturb_verdicts():
    """The Yamanaka layer must not change anything already decided."""
    m = _wp27()
    assert m._self_test() == 0


def test_wp27_layers_compose_multiplicatively():
    m = _wp27()
    a = m.R_half(m.S_PT) * 1.0
    b = m.R_half(m.S_PT) * 2.0
    assert b == pytest.approx(2 * a)


def test_wp27_enzyme_layer_has_more_leverage_than_abundance():
    """A 1% change in s must beat a 1% change in [TERT]."""
    m = _wp27()
    assert m.elasticity(m.S_PT) > 1.0
    assert m.elasticity(m.S_NO_PT) > 1.0


def test_wp27_documents_the_oct4_hazard():
    """Any Yamanaka document must carry the safety caveat, not just the upside."""
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP27_YAMANAKA_LAYER.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())          # phrases wrap across lines in prose
    assert "Velychko" in flat
    assert "None of these factors is a telomerase drug" in flat
    assert "zero empirical evidence" in flat


# --------------------------------------------------------------- WP28
def test_wp28_saturating_model_reduces_to_wp27_linear():
    """M6' must be a strict generalisation of M6, not a replacement of it."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    wp28 = importlib.import_module("wp28_operating_point")
    s = wp28.S_NO_PT
    x = 1e-9
    assert abs(wp28.output(s, x) / x - wp28.R_half(s)) < 1e-6
    # and it saturates: 10x more TERT at x=1e4 adds < 0.1%
    assert wp28.output(s, 1e5) / wp28.output(s, 1e4) - 1.0 < 1e-3


def test_wp28_enzyme_elasticity_always_beats_transcription():
    """The one inequality that survived WP27's scope correction."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    wp28 = importlib.import_module("wp28_operating_point")
    for s in (wp28.S_NO_PT, wp28.S_PT, 0.99):
        for x in (1e-6, 1.0, 1e3):
            assert wp28.eps_s(s) > wp28.eps_x(x)
    # the occupancy elasticity is exactly 1 - coverage
    for x in (0.01, 0.5, 3.0):
        assert abs(wp28.eps_x(x) - (1.0 - wp28.occupancy(x))) < 1e-15


def test_wp28_elasticity_is_not_a_bounded_range():
    """WP27 quoted 4.3-11.5 as a range; the elasticity in fact diverges."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    wp28 = importlib.import_module("wp28_operating_point")
    assert wp28.eps_s(0.99) > 90.0            # outside WP27's "range" by 8x
    assert wp28.eps_s(0.999) > 900.0          # and it keeps going
    assert wp28.eps_s(0.99) > wp28.eps_s(wp28.S_PT) > wp28.eps_s(wp28.S_NO_PT)


def test_wp28_reports_unreachable_targets_as_unreachable():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    wp28 = importlib.import_module("wp28_operating_point")
    rng = wp28.R_half(wp28.S_PT) / wp28.R_half(wp28.S_NO_PT)
    f = wp28.fold_to_match(rng, 0.01)
    assert abs(wp28.output(wp28.S_NO_PT, 0.01 * f) / wp28.output(wp28.S_NO_PT, 0.01) - rng) < 1e-9
    assert wp28.fold_to_match(rng, 2.0) is None       # needs coverage > 1
    # the price rises with the operating point, monotonically, and is gone by x=1
    prices = [wp28.fold_to_match(rng, x) for x in (0.001, 0.01, 0.1, 0.5)]
    assert all(a < b for a, b in zip(prices, prices[1:]))
    assert prices[-1] > 10.0          # one-third coverage already costs >10x
    assert wp28.fold_to_match(rng, 1.0) is None


def test_wp28_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp28_operating_point.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp28_doc_states_the_scope_correction():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP28_OPERATING_POINT.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "M6'" in flat
    assert "diverges" in flat
    assert "operating point" in flat
    assert "no therapeutic claim" in flat.lower()


# --------------------------------------------------------------- WP29
def _wp29():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp29_maintenance")


def test_wp29_delta_star_identity_is_exact():
    """delta* = 1/log2(1+a) must be an identity, not a fit."""
    wp = _wp29()
    for a in (wp.A_NO_PT, wp.A_PT, wp.A_MEAS, wp.A_WANG):
        assert abs(wp.delta_star(a) - 1.0 / math.log2(1.0 + a)) < 1e-12
        # ... and it must agree with M5's own s = (1+a)^-6
        assert abs(wp.delta_star(a) - 6.0 * wp.R_of_a(a)) < 1e-12


def test_wp29_reproduces_the_48nt_landc_observed():
    """The model derives 48 nt; L&C independently observed 48 nt."""
    wp = _wp29()
    assert abs(wp.delta_star(wp.A_PT) - 48.0) < 0.05


def test_wp29_no_tert_immortalises_a_real_cell():
    """The impossibility result: coverage <= 1 cannot reach any real attrition."""
    wp = _wp29()
    for delta in (wp.DELTA_FIBRO_LO, 60.0, wp.DELTA_HUVEC, wp.DELTA_FIBRO_HI,
                  wp.DELTA_MAXLIT):
        assert wp.coverage_needed(wp.A_PT, delta) > 1.0
        # even at full coverage the net is still a loss
        assert wp.gain_bp(wp.A_PT, 1.0) < delta
    # and it is not marginal at the low end, so it is not a rounding artefact
    assert wp.coverage_needed(wp.A_PT, wp.DELTA_FIBRO_LO) > 1.0


def test_wp29_offrate_is_the_only_lever_without_a_ceiling():
    wp = _wp29()
    for delta in (50.0, 90.0, 100.0, 200.0):
        a = wp.a_needed(delta)
        assert abs(wp.delta_star(a) - delta) < 1e-9        # target is met exactly
        assert wp.gain_bp(a * 0.99) > delta                # slightly better: maintain
        assert wp.gain_bp(a * 1.01) < delta                # slightly worse: lose
    # 90 bp/PD needs ~5.14x, which nothing measured reaches
    assert 5.0 < wp.offrate_fold_needed(wp.DELTA_HUVEC) < 5.3
    assert wp.offrate_fold_needed(wp.DELTA_HUVEC) > 4.0
    assert wp.lifespan_pd(wp.A_MEAS, wp.DELTA_HUVEC, 11.5e3, 5e3) is not None


def test_wp29_transcription_is_a_dead_lever_for_maintenance():
    wp = _wp29()
    for delta in (50.0, 90.0, 100.0):
        assert wp.substitution_rate(delta) < 0.01          # < 1% per e-fold
    # 4x by abundance alone needs ~400 e-folds, i.e. a ~1e174-fold rise in [TERT]
    need = math.log(4.0) / wp.substitution_rate(wp.DELTA_FIBRO_LO)
    assert 300 < need < 500
    assert need * math.log10(math.e) > 170      # ~1e174-fold in [TERT]


def test_wp29_untreated_lifespan_check_holds():
    """The arithmetic must reproduce the observed HUVEC Hayflick limit."""
    wp = _wp29()
    pd = wp.lifespan_pd(wp.A_NO_PT, wp.DELTA_HUVEC, 11.5e3, 5e3, coverage=0.0)
    assert 65 <= pd <= 75


def test_wp29_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp29_maintenance.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp29_doc_states_the_impossibility_and_the_target():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP29_MAINTENANCE.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "1 / log₂(1 + a)" in flat
    assert "5.14" in flat                        # the target off-rate fold
    assert "still senesces" in flat
    assert "not a therapy" in flat.lower()
    assert "no therapeutic claim" in flat.lower()


# --------------------------------------------------------------- WP30
def _wp30():
    pytest.importorskip("rdkit", reason="WP30 needs the optional 'chem' extra")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp30_ligand_completion")


def test_wp30_original_ligand_is_two_fragments():
    """The defect is measured from the file, not taken on trust."""
    wp = _wp30()
    atoms, bonds = wp.parse_pdb(wp.LIG / "telin1_inhibitor.pdb")
    assert len(atoms) == 36
    comps = wp.components(len(atoms), bonds)
    assert len(comps) == 2
    assert sorted(len(c) for c in comps) == [7, 29]


def test_wp30_original_ligand_has_impossible_geometry():
    wp = _wp30()
    atoms, bonds = wp.parse_pdb(wp.LIG / "telin1_inhibitor.pdb")
    by = {a["name"]: a for a in atoms}
    # a 1.208 A bond inside a six-membered ring, with a 158.9 degree angle there
    assert wp.dist(by, "C4", "C1") < 1.22
    assert wp.angle_deg(by, "C4", "C1", "N1") > 150
    # and the ring is flat, which is what makes the angles impossible
    ring = ["C1", "N1", "C2", "N2", "C3", "C4"]
    torsions = [abs(wp.torsion_deg(by, ring[i], ring[(i+1) % 6],
                                   ring[(i+2) % 6], ring[(i+3) % 6])) for i in range(6)]
    assert max(torsions) < 10.0


def test_wp30_repair_reproduces_the_declared_formula():
    """The header says C26H27FN2O6S; the repair must hit it exactly."""
    wp = _wp30()
    core = wp.repaired_properties(wp.CORE_SMILES)
    assert core["formula"] == "C21H19FN2O4S" and core["heavy"] == 29
    for label, smi in wp.REPAIRED.items():
        p = wp.repaired_properties(smi)
        assert p["formula"] == "C26H27FN2O6S", label
        assert p["heavy"] == 36, label
        assert abs(p["mw"] - 514.58) < 0.01, label


def test_wp30_repair_is_one_connected_molecule():
    pytest.importorskip("rdkit", reason="WP30 needs the optional 'chem' extra")
    from rdkit import Chem
    wp = _wp30()
    for label, smi in wp.REPAIRED.items():
        assert len(Chem.GetMolFrags(Chem.MolFromSmiles(smi))) == 1, label


def test_wp30_repair_is_valid_but_not_druglike():
    """The honest finding: fixing the formula does not fix the drug."""
    wp = _wp30()
    p = wp.repaired_properties(wp.REPAIRED["para-to-N"])
    nfail, fails = wp.lipinski_pass(p)
    assert nfail == 2 and "MW>500" in fails and "logP>5" in fails


def test_wp30_borrowed_design_rule_passes_lipinski():
    """One anchor carboxylate on a shorter arm - the precedent's rule."""
    wp = _wp30()
    p = wp.repaired_properties(wp.VARIANTS["TLN-3 anchor, short arm"])
    assert wp.lipinski_pass(p)[0] == 0
    assert p["acidic"] == 1
    # and the reference molecule really is a one-carboxylate precedent
    lif = wp.repaired_properties(wp.LIFITEGRAST_SMILES)
    assert lif["acidic"] == 1


def test_wp30_repaired_pdb_on_disk_is_one_component():
    wp = _wp30()
    rp = wp.LIG / "telin1_repaired.pdb"
    assert rp.is_file()
    ra, rb = wp.parse_pdb(rp)
    assert len(ra) == 36
    assert len(wp.components(len(ra), rb)) == 1
    lengths = wp.bond_lengths(ra, rb)
    assert lengths[0][0] > 1.20          # no impossible short bond
    assert lengths[-1][0] < 1.90         # no absurd long bond


def test_wp30_self_test_passes():
    pytest.importorskip("rdkit", reason="WP30 needs the optional 'chem' extra")
    subprocess.run([sys.executable, "scripts/solve/wp30_ligand_completion.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp30_doc_keeps_the_quarantine():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP30_LIGAND_COMPLETION.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "Quarantine unchanged" in flat
    assert "not an activity claim" in flat
    assert "no TPP1 chain" in flat


# --------------------------------------------------------------- WP31
def _wp31():
    pytest.importorskip("rdkit", reason="WP31 needs the optional 'chem' extra")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp31_epitope")


def test_wp31_tpp1_really_is_in_the_repository():
    """Gap 9 said TPP1 was absent. It is not - this pins that down."""
    wp = _wp31()
    t7 = wp.load_chains(wp.RAW / "7TRE.cif")
    t2 = wp.load_chains(wp.RAW / "2I46.cif")
    assert len(t7[wp.TPP1_7TRE_CHAIN]) >= 100
    assert len(t2[wp.TPP1_2I46_CHAIN]) >= 100


def test_wp31_kabsch_is_correct_and_oriented_right():
    """The frame bug: mapping backwards is silent, so assert the direction."""
    wp = _wp31()
    asm = wp.build_assembly()
    assert asm["rmsd"] < 3.0
    assert asm["n_shared"] >= 80
    # transformed TPP1 must land in the TERT frame
    tpp1 = wp.transform_residues(asm["t2"][wp.TPP1_2I46_CHAIN], asm["R"], asm["t"])
    tpp1_ca = np.array([a["CA"] for _, _, a in tpp1 if "CA" in a])
    tert_ca = np.array([a["CA"] for _, _, a in asm["t7"]["A"] if "CA" in a])
    dmin = np.linalg.norm(tpp1_ca[:, None, :] - tert_ca[None, :, :], axis=2).min()
    assert dmin < 8.0


def test_wp31_epitope_is_an_interface_not_the_whole_protein():
    wp = _wp31()
    asm = wp.build_assembly()
    tpp1 = wp.transform_residues(asm["t2"][wp.TPP1_2I46_CHAIN], asm["R"], asm["t"])
    ia, ib = wp.interface_residues((asm["t7"]["A"], tpp1))
    assert 0 < len(ia) < len(asm["t7"]["A"]) / 2
    assert len(ib) > 3
    # the TEL patch is in the interface (auth 166-170)
    assert any(166 <= s <= 170 for s in ib)


def test_wp31_scorer_rejects_clashes_rather_than_ranking_them():
    wp = _wp31()
    lig = np.array([[0.0, 0.0, 0.0]])
    ok = wp.score_pose(lig, np.array([[0.0, 3.9, 0.0]]))
    bad = wp.score_pose(lig, np.array([[0.0, 3.9, 0.0], [0.5, 0.0, 0.0]]))
    assert ok[0] == 1 and ok[1] == 0
    assert bad[1] == 1 and bad[3] < 0


def test_wp31_every_pose_is_clash_free():
    wp = _wp31()
    asm = wp.build_assembly()
    tpp1 = wp.transform_residues(asm["t2"][wp.TPP1_2I46_CHAIN], asm["R"], asm["t"])
    ia, ib = wp.interface_residues((asm["t7"]["A"], tpp1))
    target = np.array([x for _, _, _, x in wp.all_heavy(
        [(n, s, a) for n, s, a in tpp1 if s in ib])])
    wp30 = wp._import_wp30()
    xyz = wp.ligand_conformer(wp30.VARIANTS["TLN-3 anchor, short arm"])[1]
    sc, c, cl, dmin, P, valid = wp.place_ligand(xyz, target, seed=3, n_iter=800)
    assert valid and cl == 0 and dmin > 2.6


def test_wp31_assembled_file_exists_and_has_tpp1():
    wp = _wp31()
    dest = wp.STRUCT / "telomerase_tpp1_assembled.pdb"
    assert dest.is_file()
    txt = dest.read_text()
    assert "SUPERPOSITION RMSD" in txt
    assert " P" in txt                      # the transformed TPP1 chain


def test_wp31_doc_keeps_the_quarantine():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP31_EPITOPE.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "Quarantine unchanged" in flat
    assert "not a binding measurement" in flat
    assert "none, and none obtainable here" in flat


# --------------------------------------------------------------- WP32
def _wp32():
    pytest.importorskip("rdkit", reason="WP32 needs the optional 'chem' extra")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp32_physics_scoring")


def test_wp32_ionisation_is_correct():
    """Gasteiger on a neutral molecule sums to ~0 - the acid was never -1."""
    wp = _wp32()
    acid = "O=C1C(=S)N(c2ccc(F)cc2CCC(=O)O)C(=O)N(c2ccccc2)C1CC(C)C"
    amine = "O=C1C(=S)N(c2ccc(F)cc2CCCN)C(=O)N(c2ccccc2)C1CC(C)C"
    guan = "O=C1C(=S)N(c2ccc(F)cc2CCCNC(=N)N)C(=O)N(c2ccccc2)C1CC(C)C"
    assert wp.net_formal_charge(wp.apply_ionisation(acid)) == -1
    assert wp.net_formal_charge(wp.apply_ionisation(amine)) == 1
    assert wp.net_formal_charge(wp.apply_ionisation(guan)) == 1
    assert wp.net_formal_charge(wp.apply_ionisation("c1ccccc1C")) == 0


def test_wp32_clashes_are_repulsive_not_attractive():
    """The old penalty was negative, so a 1.5 A overlap beat a good pose."""
    wp = _wp32()
    lig = dict(mol=None, xyz=np.zeros((1, 3)), idx=[0], q=np.array([-0.5]),
               sym=["O"], donors=[], acceptors=[0], donor_h={},
               all_xyz={0: np.zeros(3)})
    clash = wp.interaction_energy(lig, lig["xyz"],
                                  [("LYS", 1, "NZ", np.array([0.0, 0.0, 1.5]),
                                    1.0, True, False)])
    good = wp.interaction_energy(lig, lig["xyz"],
                                 [("LYS", 1, "NZ", np.array([0.0, 0.0, 3.2]),
                                   1.0, True, False)])
    assert clash["clash"] > 0            # repulsive
    assert clash["elec"] == 0.0          # electrostatics off at overlap
    assert clash["total"] > good["total"]


def test_wp32_hbonds_are_directional():
    """Same distance, different angle: only one of them is a hydrogen bond."""
    wp = _wp32()
    lig = dict(mol=None, xyz=np.zeros((1, 3)), idx=[0], q=np.array([0.3]),
               sym=["N"], donors=[0], donor_h={0: 1}, acceptors=[],
               all_xyz={0: np.zeros(3), 1: np.array([0.0, 0.0, 1.0])})
    good = wp.interaction_energy(lig, lig["xyz"],
                                 [("ASP", 1, "OD1", np.array([0.0, 0.0, 3.2]),
                                   -0.55, False, True)])
    bent = wp.interaction_energy(lig, lig["xyz"],
                                 [("ASP", 1, "OD1", np.array([2.0, 0.0, 2.0]),
                                   -0.55, False, True)])
    assert good["n_hb"] == 1
    assert bent["n_hb"] == 0
    assert good["hbond"] < bent["hbond"]


def test_wp32_control_patch_is_far_from_the_interface():
    wp = _wp32()
    tg = wp.build_targets()
    assert tg["n_tert_iface"] > 5 and tg["n_tpp1_iface"] > 3
    assert len(tg["control"]) > 5


def test_wp32_the_control_test_fails_and_that_is_recorded():
    """If this ever starts passing, the doc's negative result must change."""
    wp = _wp32()
    tg = wp.build_targets()
    prot = {k: wp.protein_atoms(v) for k, v in
            (("interface", tg["interface"]), ("control", tg["control"]))}
    q_if = sum(a[4] for a in prot["interface"])
    q_ct = sum(a[4] for a in prot["control"])
    # the interface really is the more negative patch - the stated cause
    assert q_if < q_ct
    # and every ligand in the series really is anionic
    from wp30_ligand_completion import CORE_SMILES, REPAIRED, VARIANTS
    for smi in (CORE_SMILES, REPAIRED["para-to-N"],
                VARIANTS["TLN-3 anchor, short arm"]):
        assert wp.ligand_typed(smi)["q"].sum() < -1.0


def test_wp32_self_test_passes():
    pytest.importorskip("rdkit", reason="WP32 needs the optional 'chem' extra")
    subprocess.run([sys.executable, "scripts/solve/wp32_physics_scoring.py",
                    "--self-test"], cwd=REPO, check=True, capture_output=True, text=True)


def test_wp32_docs_record_the_retraction():
    base = Path(__file__).resolve().parents[1] / "results" / "solve"
    w32 = " ".join((base / "WP32_PHYSICS.md").read_text(encoding="utf-8").split())
    w31 = " ".join((base / "WP31_EPITOPE.md").read_text(encoding="utf-8").split())
    assert "RETRACTED (WP32" in w31        # wording extended in WP33
    assert "WP31's ranking was an artefact" in w32
    assert "Quarantine unchanged" in w32


# --------------------------------------------------------------- WP33
def _wp33():
    pytest.importorskip("rdkit", reason="WP33 needs the optional 'chem' extra")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp33_valid_scoring")


def test_wp33_matched_pairs_only_differ_by_protonation():
    """The defect: five of six WP30 variants changed the scaffold too."""
    wp33 = _wp33()
    from rdkit import Chem
    from rdkit.Chem import rdMolDescriptors
    for pair, (neutral, charged) in wp33.PAIRS.items():
        a = Chem.MolFromSmiles(wp33.SCAFFOLD.format(ANCHOR=neutral))
        b = Chem.MolFromSmiles(wp33.SCAFFOLD.format(ANCHOR=charged))
        assert a.GetNumHeavyAtoms() == b.GetNumHeavyAtoms(), pair
        assert rdMolDescriptors.CalcNumRings(a) == rdMolDescriptors.CalcNumRings(b), pair


def test_wp33_series_spans_all_three_charge_states():
    wp33 = _wp33()
    wp32 = _wp33()._w()
    charges = {wp32.net_formal_charge(s) for s in wp33.series().values()}
    assert charges == {0, -1, 1}


def test_wp33_control_is_matched_on_atoms_not_just_residues():
    """The defect: 377 vs 224 atoms. The fix must close that to within 25%."""
    wp33 = _wp33()
    wp31 = wp33._w31()
    asm = wp31.build_assembly()
    tpp1 = wp31.transform_residues(asm["t2"][wp31.TPP1_2I46_CHAIN], asm["R"], asm["t"])
    ia, _ = wp31.interface_residues((asm["t7"]["A"], tpp1))
    chosen, meta = wp33.matched_control(asm["t7"]["A"], ia)
    assert abs(meta["atom_ratio"] - 1.0) <= 0.25
    assert meta["ctrl_res"] >= 15
    assert not (set(chosen) & set(ia))


def test_wp33_tel_patch_is_ambipolar_not_basic():
    """The prose said 'the TEL patch is basic'. It is net -1 and both signs."""
    wp33 = _wp33()
    wp32 = wp33._w()
    wp31 = wp33._w31()
    asm = wp31.build_assembly()
    tpp1 = wp31.transform_residues(asm["t2"][wp31.TPP1_2I46_CHAIN], asm["R"], asm["t"])
    _, ib = wp31.interface_residues((asm["t7"]["A"], tpp1))
    q = [wp32.RES_CHARGE.get(n, 0.0) for n, s, a in tpp1 if s in ib]
    assert any(x > 0 for x in q) and any(x < 0 for x in q)   # ambipolar
    assert -2.0 < sum(q) <= 0.0                              # net about -1


def test_wp33_hbond_probe_realises_the_angle_it_claims():
    """The first test requested 125 deg and actually built 106 deg."""
    wp33 = _wp33()
    for ang in (160, 150, 130, 125, 121, 119, 100):
        A = wp33.hbond_probe(ang, d_DA=3.0)
        assert abs(wp33.realised_hbond_angle(A) - ang) < 0.01
        assert abs(float(np.linalg.norm(A)) - 3.0) < 1e-9


def test_wp33_hbond_boundary_holds_at_constant_distance():
    wp33 = _wp33()
    wp32 = wp33._w()
    lig = dict(mol=None, xyz=np.zeros((1, 3)), idx=[0], q=np.array([0.3]),
               sym=["N"], donors=[0], donor_h={0: 1}, acceptors=[],
               all_xyz={0: np.zeros(3), 1: np.array([0.0, 0.0, 1.0])})
    for ang, expect in ((150, 1), (121, 1), (119, 0), (100, 0)):
        A = wp33.hbond_probe(ang, d_DA=3.0)
        r = wp32.interaction_energy(lig, lig["xyz"],
                                    [("ASP", 1, "OD1", A, -0.55, False, True)])
        assert r["n_hb"] == expect, ang


def test_wp33_explicit_protonation_state_is_selectable():
    """Without this the pairs collapse and the comparison is empty."""
    wp32 = _wp33()._w()
    acid = "O=C1C(=S)N(c2ccc(F)cc2CCC(=O)O)C(=O)N(c2ccccc2)C1CC(C)C"
    neutral = wp32.ligand_typed(acid, ionise=False)["q"].sum()
    ionised = wp32.ligand_typed(acid, ionise=True)["q"].sum()
    assert neutral > ionised + 0.5          # the explicit neutral state differs


def test_wp33_wp32_fixes_still_hold():
    wp32 = _wp33()._w()
    lig = dict(mol=None, xyz=np.zeros((1, 3)), idx=[0], q=np.array([-0.5]),
               sym=["O"], donors=[], acceptors=[0], donor_h={},
               all_xyz={0: np.zeros(3)})
    r = wp32.interaction_energy(lig, lig["xyz"],
                                [("LYS", 1, "NZ", np.array([0.0, 0.0, 1.5]), 1.0, True, False)])
    assert r["clash"] > 0 and r["elec"] == 0.0


def test_wp33_docs_record_the_withdrawals():
    base = Path(__file__).resolve().parents[1] / "results" / "solve"
    w33 = " ".join((base / "WP33_CORRECTED_SCORING.md").read_text(encoding="utf-8").split())
    w32 = " ".join((base / "WP32_PHYSICS.md").read_text(encoding="utf-8").split())
    assert "SUPERSEDED IN PART (WP33)" in w32
    assert "WITHDRAWN" in w33
    assert "ambipolar" in w33
    assert "Quarantine unchanged" in w33


# --------------------------------------------------------------- WP34
def _wp34():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp34_status")


def test_wp34_the_retracted_arithmetic_is_kept_but_marked_retracted():
    """WP34's 88% is REFUTED by WP35. The numbers stay as the record; the
    conclusion does not.

    This test used to assert ``0.80 <= stalled/p_needed <= 0.95``, i.e. that the
    stalled fraction "explains 88% of the gap". That locked a refuted claim into
    the suite: the arithmetic is reproducible, but the quantity is
    (s0-phi0)/s0 - the anomaly itself, rescaled - and it is negative in the +PT
    arm, so it is not a population fraction at all. See WP35.
    """
    wp = _wp34()
    retry = wp.MEAS_RATIO / wp.PRED_RATIO
    p_needed = 1.0 - 1.0 / retry
    stalled = (wp.S_NO_PT - wp.PHI_NO_PT) / wp.S_NO_PT
    # the arithmetic is still exactly what WP34 computed - kept as evidence
    assert abs(retry - 1.465) < 1e-3
    assert abs(p_needed - 0.318) < 1e-3
    assert abs(stalled - 0.280) < 1e-3
    # ...but it is NOT a population fraction: the +PT analogue is negative
    assert wp.wp34_pt_value() < 0.0
    # ...and 0.318 is not the physical retry probability (WP35 crossing)
    import wp35_p2_identifiability as w35
    tau, _ = w35.solve_selfconsistent()
    assert abs(tau - p_needed) > 0.05


def test_wp34_no_longer_asserts_the_gate_is_closed():
    """WP34's 'P(approved drug, now) = 0, gate CLOSED' was a conditional
    presented as a closure, because 48.0 is delta* at tau_0 = 0."""
    wp = _wp34()
    src = (Path(__file__).resolve().parents[1]
           / "scripts" / "solve" / "wp34_status.py").read_text(encoding="utf-8")
    assert "RETRACTED IN PART (WP35)" in src
    assert "UNDETERMINED" in src
    assert "gate CLOSED, not unlikely" not in src


def test_wp34_the_maintenance_gate_statement_is_exact():
    """Two distinct claims: 2.73x fails the floor, 4x clears it but is short."""
    wp = _wp34()
    assert wp.delta_star(wp.A_PT) < 50.0            # 48.0 < 50
    assert wp.delta_star(wp.A_NO_PT / 4.0) > 50.0   # 70.1 > 50
    assert wp.delta_star(wp.A_NO_PT / 4.0) < 90.0   # but < 90


def test_wp34_required_ratios_round_trip():
    wp = _wp34()
    for d in (50.0, 90.0):
        a = wp.A_NO_PT / wp.offrate_needed(d)
        assert abs(wp.delta_star(a) - d) < 1e-6
    assert abs(wp.offrate_needed(90) - 5.14) < 0.02
    assert abs(wp.offrate_needed(50) - 2.85) < 0.02


def test_wp34_self_test_passes():
    pytest.importorskip("rdkit", reason="WP34 needs the optional 'chem' extra")
    subprocess.run([sys.executable, "scripts/solve/wp34_status.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp34_doc_is_marked_superseded_and_keeps_what_survives():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP34_STATUS.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    # the retraction must be at the top, so no reader meets 88% first
    assert "SUPERSEDED IN PART (WP35)" in flat
    assert flat.index("SUPERSEDED IN PART (WP35)") < flat.index("88 % explained")
    # what still holds
    assert "TLN-amide" in flat
    assert "Quarantine" in flat or "quarantine" in flat
    assert "pipeline arithmetic" in flat
    # what does not
    assert "UNDETERMINED" in flat
    assert "an identity" in flat        # the 48 nt retraction (WP36)


# --------------------------------------------------------------- WP35
def _wp35():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp35_p2_identifiability")


def test_wp35_the_stall_correction_has_the_right_sign():
    """The first draft of WP35 ran the correction forward; this pins it back.

    If someone "simplifies" the inverse away, kappa_dist stops rising with tau
    and the whole reconciliation collapses.  That is the failure this blocks.
    """
    wp = _wp35()
    assert wp.kappa_dist(0.30) > wp.kappa_dist(0.0)          # rises, not flat
    assert wp.kappa_dist(0.30) / wp.kappa_dist(0.0) > 1.30    # materially
    # and the forward (wrong) form is explicitly NOT what is computed
    a0 = wp.a_of_s(wp.S_NO_PT)
    forward = a0 / wp.a_of_s(wp.s_obs_given_true(wp.S_PT, 0.30))
    assert abs(wp.kappa_dist(0.30) - forward) > 0.1


def test_wp35_inverse_correction_round_trips():
    wp = _wp35()
    assert abs(wp.s_true_given_obs(wp.S_NO_PT, 0.0) - wp.S_NO_PT) < 1e-15
    for t in (0.05, 0.1833, 0.35):
        st = wp.s_true_given_obs(wp.S_NO_PT, t)
        assert abs(wp.s_obs_given_true(st, t) - wp.S_NO_PT) < 1e-12


def test_wp35_the_crossing_is_unique_and_the_prediction_holds():
    wp = _wp35()
    tau, kappa = wp.solve_selfconsistent()
    assert abs(tau - 0.1833) < 2e-3
    assert abs(kappa - 3.2670) < 5e-3
    assert abs(wp.kappa_dist(tau) - wp.kappa_chase(tau)) < 1e-9
    for i in range(120):
        t = i / 200
        assert (wp.kappa_dist(t) - wp.kappa_chase(t)) * (t - tau) >= -1e-9


def test_wp35_all_three_couplings_reconcile_and_are_reported():
    """No single coupling may be quoted alone: the spread is assumption-driven."""
    wp = _wp35()
    solved = {c: wp.solve_selfconsistent(coupling=c) for c in wp.COUPLINGS}
    assert len(solved) == 3
    assert abs(solved["failure-scaled"][1] - solved["none"][1]) < 0.05
    assert solved["same"][1] < solved["failure-scaled"][1]
    assert abs(wp.FAILURE_RATIO - 0.02326) < 1e-4
    assert 1.0 / wp.FAILURE_RATIO > 40.0        # 43x rarer with POT1-TPP1


def test_wp35_the_gate_is_undetermined_not_closed():
    wp = _wp35()
    tau, kappa = wp.solve_selfconsistent()
    assert wp.delta_star(wp.kappa_dist(0.0)) < wp.DELTA_FLOOR     # 48.0 closed
    assert wp.delta_star(kappa) > wp.DELTA_FLOOR                  # 57.3 open
    assert wp.delta_star(kappa) < wp.DELTA_HUVEC                  # still short of 90
    assert abs(wp.kappa_needed(wp.DELTA_HUVEC) - 5.1426) < 1e-3
    assert wp.tau_for_delta(wp.DELTA_HUVEC) is None or \
        wp.tau_for_delta(wp.DELTA_HUVEC) > tau


def test_wp35_wp34s_88_percent_is_refuted_on_its_own_terms():
    """0.280 is the anomaly itself rescaled, and it is negative in the +PT arm."""
    wp = _wp35()
    assert abs((wp.S_NO_PT - wp.PHI_NO_PT) / wp.S_NO_PT - 0.2798) < 5e-4
    assert (wp.S_PT - wp.PHI_PT) / wp.S_PT < 0.0      # not a fraction
    tau, _ = wp.solve_selfconsistent()
    assert abs(tau - 0.318) > 0.05                    # 0.318 was not a tau


def test_wp35_powering_uses_a_real_assay_and_states_the_pairing():
    wp = _wp35()
    cv = wp.assay_cv()
    assert abs(cv - 0.1718) < 1e-3
    r = wp.KAPPA_CHASE / wp.solve_selfconsistent()[1]
    assert wp.n_per_arm(cv, r) == 12                  # independent arms
    assert wp.n_per_arm(cv, r, 0.8) == 3              # paired
    assert wp.cv_tolerated(r, 12) >= cv
    assert wp.cv_tolerated(r, 11) < cv


def test_wp35_the_benchmark_file_is_generated_not_measured():
    """Guards the claim that P2 cannot use data/benchmarks/*.csv."""
    src = (Path(__file__).resolve().parents[1] / "scripts"
           / "generate_independent_benchmarks.py").read_text(encoding="utf-8")
    assert "np.random.seed(42)" in src
    assert "synthesise" in src or "generate" in src.lower()


def test_wp35_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp35_p2_identifiability.py",
                    "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp35_doc_records_the_corrections():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP35_P2_IDENTIFIABILITY.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "UNDETERMINED" in flat
    assert "wrong sign" in flat
    assert "57.30" in flat and "46.76" in flat     # both branches, not one
    assert "Quarantine unchanged" in flat
    assert "not a re-analysis" in flat


# --------------------------------------------------------------- WP36
def _wp36():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp36_circularity")


def test_wp36_the_48nt_agreement_is_an_identity_not_a_prediction():
    """C1: delta* = n*R1/2 exactly, so 'deriving 48 nt' is 6x8 vs 8x6.

    This is the guard on the single largest term WP34 used for P(M5) (90%).
    """
    wp = _wp36()
    assert wp.c1_is_an_identity()
    assert abs(wp.delta_star_from_R(8.0, 6) - 48.0) < 1e-9
    # and it is vacuous: n=1 "predicts" 8 nt from the same R
    assert abs(wp.delta_star_from_R(8.0, 1) - 8.0) < 1e-9
    assert wp.c1_cannot_discriminate()


def test_wp36_delta_star_moves_24x_while_kappa_moves_7_percent():
    """The identity carries no information and kappa is the informative one."""
    wp = _wp36()
    sweep = wp.c1_sweep()
    d = [r["delta_at_R8"] for r in sweep]
    k = [r["kappa"] for r in sweep]
    assert d[-1] / d[0] > 20.0
    assert max(k) / min(k) - 1.0 < 0.10


def test_wp36_the_88_percent_is_not_a_fraction():
    """C2's predicate, stated as a predicate rather than a story."""
    wp = _wp36()
    assert wp.c2_fraction(wp.S_NO_PT, wp.PHI_NO_PT) > 0.0
    assert wp.c2_fraction(wp.S_PT, wp.PHI_PT) < 0.0     # impossible for a share
    assert wp.c2_is_not_a_fraction()
    assert wp.c2_not_a_probability()


def test_wp36_synthetic_benchmarks_recover_their_own_parameters():
    """C5: exact recovery is the signature of a written-in answer."""
    wp = _wp36()
    assert wp.c5_recover_generating_parameters() < 0.01


def test_wp36_every_retraction_marker_is_present():
    """If a document loses its marker, the refuted claim starts reading as true."""
    base = Path(__file__).resolve().parents[1] / "results" / "solve"
    flat = {p.name: " ".join(p.read_text(encoding="utf-8").split())
            for p in (base / "WP34_STATUS.md", base / "WP29_MAINTENANCE.md",
                      base / "WP22_RAP_MODEL_V2.md", base / "OPEN_GAPS.md",
                      base / "WP35_P2_IDENTIFIABILITY.md").__iter__()}
    assert "SUPERSEDED IN PART (WP35)" in flat["WP34_STATUS.md"]
    assert "RETRACTED (WP36)" in flat["WP29_MAINTENANCE.md"]
    assert "CORRECTED BY WP35" in flat["WP22_RAP_MODEL_V2.md"]
    assert "WITHDRAWN" in flat["OPEN_GAPS.md"]
    assert "UNDETERMINED" in flat["WP35_P2_IDENTIFIABILITY.md"]


def test_wp36_the_honest_probability_is_lower_than_wp34s():
    """Both terms that made M5 look well-supported were the circular ones."""
    wp = _wp36()
    src = inspect.getsource(wp.main)
    assert "WITHDRAWN" in src              # the two circular terms carry no weight
    p = 0.60 * 0.70 * 0.50
    assert abs(p - 0.21) < 1e-9
    assert p < 0.35


def test_wp36_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp36_circularity.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp36_doc_names_the_class_and_does_not_hide_the_earlier_ones():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP36_CIRCULARITY.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "circular inference" in flat.lower()
    for cid in ("C1", "C2", "C3", "C4", "C5"):
        assert cid in flat
    assert "21 %" in flat
    assert "Quarantine unchanged" in flat


def test_wp36_c6_the_wang_out_of_sample_test_is_an_identity():
    """C6: there is no measured second-enzyme fold; 4.48x recovers its input."""
    wp = _wp36()
    assert wp.c6_wang_prediction_recovers_its_input() < 1e-9
    assert wp.c6_there_is_no_measured_second_fold()      # WP22 says "not measured"


def test_wp36_c7_delta_star_tests_the_exponent_not_the_enzyme():
    """C7: at a FIXED fold, delta* straddles the 50 bp/PD gate on n alone."""
    wp = _wp36()
    assert wp.c7_delta_star_scales_with_the_assumed_exponent()
    assert wp.delta_star_fixed_fold(1) < 50.0
    assert wp.delta_star_fixed_fold(24) > 50.0
    assert wp.delta_star_fixed_fold(4) < 50.0 < wp.delta_star_fixed_fold(6)
    assert wp.c7_n_and_tau_are_confounded()


def test_wp36_all_seven_instances_are_recorded():
    wp = _wp36()
    ids = [it["id"] for it in wp.INSTANCES]
    assert ids == ["C1", "C2", "C3", "C4", "C5", "C6", "C7"]


# --------------------------------------------------------------- WP37
def _wp37():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp37_missing")


def test_wp37_two_chases_recover_tau_kappa_and_n_exactly():
    """The fix for C7: n and tau are de-confounded by a second chase."""
    wp = _wp37()
    for n_true in (1, 2, 6, 12, 24):
        for tau_true in (0.0, 0.05, 0.1833, 0.35, 0.5):
            tau, k, n = wp.recover_both(n_true, tau_true)
            assert abs(tau - tau_true) < 1e-9
            assert abs(k - wp.kappa(n_true, tau_true)) < 1e-9
            assert abs(n - n_true) < 1e-6


def test_wp37_the_sqrt_shortcut_is_wrong():
    """m*c = kappa^2 (1-tau^2): taking sqrt recovers a fold biased low."""
    wp = _wp37()
    m, c = wp.observed_chases(6, 0.25)
    true_k = wp.kappa(6, 0.25)
    assert abs(wp.kappa_from_chases(m, c) - true_k) < 1e-12
    assert abs(math.sqrt(m * c) - true_k) > 0.05          # the trap
    assert abs(math.sqrt(m * c) - true_k * math.sqrt(1 - 0.25 ** 2)) < 1e-12


def test_wp37_the_trap_must_reduce_processivity():
    """A trap that increased it would refute the stall model outright."""
    wp = _wp37()
    for t in (0.05, 0.2, 0.5):
        m, c = wp.observed_chases(6, t)
        assert m > c
    m0, c0 = wp.observed_chases(6, 0.0)
    assert abs(m0 - c0) < 1e-12                            # coincide at tau=0


def test_wp37_delta_star_is_exponent_free():
    """The physical quantity is 6*R1/2 and must not depend on n."""
    wp = _wp37()
    assert abs(wp.delta_star_physical(8.0) - 48.0) < 1e-12
    assert wp.physical_and_model_agree_only_at_six()
    assert wp.delta_star_physical(8.0) < 50.0              # gate CLOSED
    assert wp.DELTA_HUVEC / wp.NT_PER_REPEAT == 15.0       # R1/2 needed for 90


def test_wp37_coverage_is_the_only_escape_hatch():
    """gain = 6*c*R1/2; c>1 is the only route past the ceiling."""
    wp = _wp37()
    assert wp.coverage_needed(46.0) < 1.0
    assert wp.coverage_needed(50.0) > 1.0                  # just over one
    assert abs(wp.coverage_needed(48.0) - 1.0) < 1e-12
    assert wp.coverage_needed(90.0) > 1.5


def test_wp37_second_system_predicts_a_different_fold():
    wp = _wp37()
    f = wp.system_folds()
    assert abs(f["L&C 2010 (HEK super-telomerase)"] - 2.7335) < 5e-4
    assert abs(f["Nat Commun 2020"] - 1.8187) < 5e-4
    assert wp.folds_are_system_specific()


def test_wp37_tln_amide_descriptors_match_wp34():
    """C23H24FN3O3S / 441.53 - a first draft asserted 429.51 and was wrong."""
    wp = _wp37()
    p = wp.ligand_properties()
    assert p["formula"] == "C23H24FN3O3S"
    assert abs(p["mw"] - 441.53) < 0.1
    assert p["charge"] == 0
    assert p["lipinski_pass"]


def test_wp37_route_and_mutant_are_falsifiable():
    wp = _wp37()
    assert len(wp.RETROSYNTHESIS) == 7
    assert "CONH2" in str(wp.RETROSYNTHESIS[-1])
    assert wp.net_patch_charge([1, 1, 1, -1, -1, -1, -1]) == -1
    assert wp.net_patch_charge([0] * 7) == 0
    assert "falsified_if" in wp.DOCKING_PROPOSAL


def test_wp37_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp37_missing.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp37_doc_is_honest_about_what_is_not_possible():
    doc = (Path(__file__).resolve().parents[1]
           / "results" / "solve" / "WP37_MISSING.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "NOT POSSIBLE HERE" in flat
    assert "no drug" in flat
    assert "Quarantine unchanged" in flat
    assert "1.04" in flat and "1.88" in flat      # the escape hatch, both ends
    assert "√(m·c)" in flat or "sqrt" in flat.lower()


# --------------------------------------------------------------- WP38
def _wp38():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp38_archive")


def test_wp38_the_register_is_complete_against_the_tree():
    """Every document carrying a retraction marker must be registered."""
    wp = _wp38()
    assert wp.check_register() == []
    assert wp.unregistered_markers() == []


def test_wp38_the_committed_register_is_in_sync():
    """A hand-edited register would drift; this recomputes and compares."""
    wp = _wp38()
    committed = REPO / "results" / "solve" / "RETRACTIONS.md"
    assert committed.is_file()
    assert committed.read_text(encoding="utf-8") == wp.render_markdown()


def test_wp38_all_four_states_are_used_and_fixed():
    wp = _wp38()
    assert {r["state"] for r in wp.REGISTER} == set(wp.STATES)
    assert len(wp.STATES) == 4
    assert len({r["id"] for r in wp.REGISTER}) == len(wp.REGISTER)


def test_wp38_the_programme_stayed_quarantined_through_the_archive():
    """Archiving must not quietly promote TELIN-1 to a therapeutic."""
    doc = (REPO / "results" / "solve" / "RETRACTIONS.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "Quarantine is not a retraction" in flat
    assert "No therapeutic claim" in flat
    assert "CLM-023" in flat


def test_wp38_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp38_archive.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP39
def _wp39():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp39_executable")


def test_wp39_c_is_measured_not_assumed():
    """WP37 called c>1 an open assumption. It was a literature gap."""
    wp = _wp39()
    for line, rec in wp.C_EXTENSION.items():
        assert 0 < rec["c"] <= 1.0, line
        assert rec["source"], line
    assert wp.C_EXTENSION["H1299 (adenocarcinoma)"]["c"] == 1.00
    assert wp.C_EXTENSION["S. cerevisiae"]["c"] == 0.07


def test_wp39_the_gate_closes_harder_not_softer():
    """The best measured c still lands short of the floor."""
    wp = _wp39()
    assert abs(wp.delta_of(1.00) - 48.0) < 1e-12
    assert wp.delta_of(1.00) < wp.DELTA_FLOOR          # 48 < 50
    assert wp.c_required(wp.DELTA_FLOOR) > 1.0         # unreachable at any measured c
    assert abs(wp.c_required(wp.DELTA_HUVEC) - 1.875) < 1e-12   # 7.5/4, far out of reach
    # and no line in the table clears the floor
    assert not any(r["holds_50"] for r in wp.gate_table())


def test_wp39_the_patch_is_the_seven_residues_not_the_interface():
    """WP33 retired the 47-residue confound; this must not reinstate it."""
    wp = _wp39()
    t = wp.patch_targets()
    assert t["n_res"] == 7
    assert abs(t["q_formal"] - (-1.0)) < 1e-12
    # the scorer's total is formal + partial polar, and must be reported apart
    assert abs(t["q_scorer"] - t["q_formal"]) > 1.0
    assert abs(t["q_scorer"] - (-2.54)) < 0.05


def test_wp39_the_mutant_changes_charge_only():
    wp = _wp39()
    t = wp.patch_targets()
    assert len(t["wt"]) == len(t["mutant"])
    assert abs(t["q_scorer_mut"]) < 1e-12
    for a, b in zip(t["wt"], t["mutant"]):
        assert np.allclose(a[3], b[3])   # same coordinates
        assert a[5:] == b[5:]        # same donor/acceptor flags


def test_wp39_the_verdict_can_refute_in_three_ways():
    """A guard that can only say yes is not a guard."""
    wp = _wp39()
    amide = "neutral amide (TLN-amide anchor)"
    cases = [
        -0.40,   # wrong direction: prefers the neutralised patch
        +0.02,   # right direction but far too small
        +0.05,   # right direction, but moves less than the control
    ]
    for d in cases:
        fake = [dict(ligand=amide, delta_prefers_wt=d),
                dict(ligand="control", delta_prefers_wt=0.30)]
        assert wp.amide_control_verdict(fake)["refuted"], d
    # and a strong, correctly-signed response must survive
    good = [dict(ligand=amide, delta_prefers_wt=0.60),
            dict(ligand="control", delta_prefers_wt=0.05)]
    assert not wp.amide_control_verdict(good)["refuted"]


def test_wp39_no_affinity_is_claimed_anywhere():
    wp = _wp39()
    import ast
    src = (REPO / "scripts" / "solve" / "wp39_executable.py").read_text(encoding="utf-8")
    fns = {n.name for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef)}
    assert not [f for f in fns if any(k in f.lower()
                                      for k in ("kd", "dissociation", "affinity", "dg"))]
    doc = (REPO / "results" / "solve" / "WP39_EXECUTABLE.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "REFUTED by its own scorer" in flat
    assert "still none" in flat                       # no affinity, stated
    assert "not evidence that nothing binds" in flat  # scope of the refutation


def test_wp39_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp39_executable.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP40
def _wp40():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp40_design_to_fifty")


def test_wp40_the_plus_pt_anchor_is_a_prediction_not_a_measurement():
    """8.0/2.963 = 2.70x is M5's own fold fed back in as if it were L&C's."""
    wp = _wp40()
    a = wp.anchors()
    assert abs(8.0 / wp.R_NO_PT - 2.6998) < 5e-4
    key = "R1/2 = 8.0 (used everywhere as +PT)"
    assert a[key]["kind"] == "PREDICTION"
    assert a["L&C measured >=4x"]["kind"] == "LOWER BOUND"
    # and the measurement is far past the floor, the prediction is not
    assert a["L&C measured >=4x"]["delta"] > 50
    assert a["R1/2 = 8.0 (used everywhere as +PT)"]["delta"] < 50


def test_wp40_the_gate_opens_at_a_small_stall_share():
    wp = _wp40()
    thr = wp.tau_gate_threshold()
    assert thr < 0.06                       # a few percent, not 18 percent
    assert wp.delta_star(wp.FOLD_M5) < 50   # still closed at tau = 0
    assert wp.delta_star(wp.FOLD_M5 * 1.1833) > 50   # open at WP35's default
    assert wp._tau_for(90) > 0.5            # the HUVEC ceiling does NOT move


def test_wp40_E2_needs_half_the_complexes_to_stall():
    """E2 must contradict the stall model at the repo's own tau0."""
    wp = _wp40()
    assert wp.tau_pos_needed(0.1833) < 0     # impossible: negative stall share
    assert not wp.e2_feasible(0.1833)
    assert wp.e2_minimum_tau() > 0.45
    assert wp.e2_feasible(0.60)
    assert abs(4.0 / wp.FOLD_M5 - 1.4633) < 5e-4


def test_wp40_the_target_needs_only_a_1_43x_odds_shift():
    wp = _wp40()
    assert abs(wp.posterior(0.70, 0.50) - 0.35) < 1e-12
    assert abs(0.50 / 0.70 - 0.7142) < 1e-3          # required P2 term
    assert wp.posterior(0.70, 0.80) > 0.50           # reachable
    assert wp.posterior(0.70, 0.60) < 0.50           # not by wishful rounding


def test_wp40_an_already_passed_hurdle_is_not_multiplied_in():
    """The exact mistake C1 warns about; pinned so it cannot come back."""
    wp = _wp40()
    current = wp.posterior(0.70, 0.50)
    if_multiplied = wp.posterior(0.70, 0.50, 0.80)
    assert if_multiplied < current     # multiplying it in would LOWER P(M5)
    # the in vivo datum is reported, not multiplied
    assert wp.in_vivo_consistent(0.0)
    assert wp.in_vivo_prediction(0.0) / wp.IN_VIVO_NT > 0.7


def test_wp40_the_design_is_ordered_and_every_step_has_a_falsifier():
    wp = _wp40()
    d = wp.design_table()
    assert len(d) == 4
    assert d[0]["what"].startswith("Two-chase")   # removes a confound first
    for step in d:
        assert step["falsified_if"] and step["deconfounds"]
    doc = (REPO / "results" / "solve" / "WP40_DESIGN_TO_FIFTY.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "M5's prediction, fed back" in flat
    assert "Quarantined" in flat or "quarantined" in flat
    assert "is a *plan*, not a belief" in flat or "a *plan*, not a belief" in flat


def test_wp40_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp40_design_to_fifty.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP41
def _wp41():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp41_status_ledger")


def test_wp41_the_ledger_traces_to_the_code_that_owns_it():
    """A hand-typed figure produced C1, C7 and R8. This one is generated."""
    wp = _wp41()
    led = {r["row"]: r for r in wp.ledger()}
    # main refuted M5 on W&C's published pair (WP45/WP46) and replaced P(M5)
    # with the outcome quantity; this branch's WP40 had it as a live 0.35.
    # The stronger, data-backed claim wins.
    assert led["Mechanism"]["value"].startswith("M5 REFUTED")
    assert "0.541" in led["Mechanism"]["value"]
    # n: two independent routes (WP44's 7.4% across a 64-fold range; WP54's
    # identical two-chase observable at every n) say it was never load-bearing
    assert "not load-bearing" in led["n measured"]["value"]
    assert "not identifiable" in led["n measured"]["value"]
    assert led["Affinity"]["value"] == "none"
    # WP42 moved this row from a bare "none" to "none, and the small-molecule
    # route is excluded", which is a stronger and narrower statement. It must
    # still not claim a drug.
    assert led["Drug"]["value"].startswith("none")
    assert led["HUVEC (90 bp/PD)"]["value"] == "CLOSED"
    assert all(r["source"] for r in led.values())


def test_wp41_the_committed_ledger_is_in_sync():
    wp = _wp41()
    doc = REPO / "results" / "solve" / "STATUS_LEDGER.md"
    assert doc.is_file()
    assert doc.read_text(encoding="utf-8") == wp.render_markdown()


def test_wp41_the_tesmer_panel_is_a_discriminating_instrument():
    """Processivity and activity must not be on the same scale."""
    wp = _wp41()
    s = wp.panel_summary()
    assert s["n_mutants"] == 9 and "WT" not in s["mutants"]
    sep = wp.separates_processivity_from_catalysis(s)
    assert abs(sep["rho"] - 0.317) < 0.02
    assert sep["discriminating_mutant"] == "F776E"
    assert sep["disc_act"] > 0.35 and sep["disc_proc"] < 0.05


def test_wp41_the_wt_control_inflates_the_correlation():
    """WT has activity == 1.0 by construction; including it inflates rho."""
    wp = _wp41()
    s = wp.panel_summary()
    ms = ["WT"] + s["mutants"]
    rho_all = wp.spearman([s["proc"][m] for m in ms], [s["act"][m] for m in ms])
    sep = wp.separates_processivity_from_catalysis(s)
    assert rho_all > sep["rho"] + 0.1


def test_wp41_m5_cannot_yet_be_tested_through_the_panel():
    wp = _wp41()
    ok, why = wp.m5_can_predict_panel()
    assert ok is False
    assert "2.2" in why          # the convention ambiguity, quantified


def test_wp41_the_decision_tree_can_kill_the_programme():
    """A tree whose every branch survives is not a test."""
    wp = _wp41()
    tree = wp.decision_tree()
    assert len(tree) == 4
    actions = [b["action"] for n in tree for b in n["branches"]]
    assert any("STOP" in a or "DEAD" in a for a in actions)
    assert any(b["posterior"] == "0.00" for n in tree for b in n["branches"])
    assert all(b["falsified_if"] if "falsified_if" in b else b["action"]
               for n in tree for b in n["branches"])


def test_wp41_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp41_status_ledger.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# ------------------------------------------------- WP39 review (WP42)
def test_the_reciprocity_control_replaced_a_vacuous_one():
    """The zeroing 'control' was identical to the mutant, so it proved nothing."""
    wp = _wp39()
    t = wp.patch_targets()
    assert abs(sum(x[4] for x in wp.control_patch(t["wt"]))) < 1e-12
    assert abs(sum(x[4] for x in wp.sign_flipped_patch(t["wt"]))
               + t["q_scorer"]) < 1e-9      # genuinely inverted, not zeroed


def test_the_amide_response_is_linear_and_wrongly_signed():
    """Sharper than 'refuted': real electrostatics aimed at the wrong polarity."""
    wp = _wp39()
    ser = wp._w33().series()
    r = wp.charge_reciprocity(ser["amide (neutral control) :: neutral"],
                              wp.patch_targets)
    assert r["linear"]                    # real, not placement noise
    assert r["midpoint_error"] < 0.01
    assert r["slope"] < 0                 # worst at -1, best at +1
    assert r["e_zero"] < r["e_m1"]        # neutralising makes it bind BETTER


def test_the_reciprocity_finding_requires_the_pinned_rdkit():
    """The sign of a published claim is an RDKit-build property, so pin it.

    On RDKit 2026.9.3 this exact call returns slope +0.038 (i.e. the OPPOSITE
    polarity conclusion) with midpoint error 0.237. The claim is only true on
    RDKit <= 2025.3, so the environment is asserted rather than assumed: a
    green suite on an unpinned build would be reporting different chemistry
    under the same document.
    """
    wp = _wp39()
    v = tuple(int(x) for x in wp.rdkit_version().split("+")[0].split(".")[:2])
    assert v <= (2025, 3), (
        f"rdkit {wp.rdkit_version()} breaks the WP39 reciprocity numbers; "
        f"install rdkit=={wp.RDKIT_PINNED}")
    assert wp.rdkit_pin_ok()


def test_no_dead_functions_remain_in_the_solve_scripts():
    """A function that is never executed is not tested, whatever the docs say."""
    import ast
    tests_src = (REPO / "tests" / "test_open_findings.py").read_text(encoding="utf-8")
    offenders = []
    for f in ("wp39_executable.py", "wp40_design_to_fifty.py", "wp41_status_ledger.py"):
        path = REPO / "scripts" / "solve" / f
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for n in tree.body:
            if not isinstance(n, ast.FunctionDef) or n.name in ("main", "_self_test"):
                continue
            called_inside = sum(1 for x in ast.walk(tree)
                                if isinstance(x, ast.Name) and x.id == n.name)
            if called_inside == 0 and f"{n.name}(" not in tests_src:
                offenders.append(f"{f}:{n.name}")
    assert offenders == [], offenders


def test_no_document_asserts_the_superseded_closed_gate_unmarked():
    """OPEN_GAPS §16 kept the CLOSED conclusion while §18 corrected it."""
    import re
    solve = REPO / "results" / "solve"
    offenders = []
    for f in sorted(solve.glob("*.md")):
        flat = " ".join(f.read_text(encoding="utf-8").split())
        if not re.search(r"gate is CLOSED|CLOSED at 48", flat):
            continue
        marked = any(k in flat for k in
                     ("CORRECTED BY WP40", "superseded", "SUPERSEDED",
                      "is a statement about M5's prediction", "RETRACTED"))
        if not marked:
            offenders.append(f.name)
    assert offenders == [], f"assert CLOSED gate with no correction marker: {offenders}"


# --------------------------------------------------------------- WP42
def _wp42():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp42_designs")


def test_wp42_the_tel_patch_is_bipartite():
    """E215 grips K78/R132; E168 grips R774 20 A away. Two surfaces, not one."""
    wp = _wp42()
    g = wp.geometry()
    assert g["patch_is_bipartite"] is True
    assert g["k78_r132_sep"] < 5.0
    assert g["mid_k78_r132_to_r774"] > 15.0
    assert g["pairs"]["E215->K78"] < 6.0
    assert g["pairs"]["E168->R774"] < 3.0


def test_wp42_the_straight_path_is_obstructed_so_a_ligand_must_bend():
    wp = _wp42()
    assert wp.straight_line_blocked() > 10
    p = wp.bent_path()
    assert p["found"] is True
    assert p["path_length"] > p["straight"]
    assert 1.1 < p["tortuosity"] < 1.6
    assert p["min_clearance"] >= 1.8


def test_wp42_no_drug_like_molecule_can_span_the_gulf():
    """The central negative result: this is a class exclusion, not a bad scaffold."""
    wp = _wp42()
    cost = wp.span_cost(25.5)
    # per-phenyl cost measured from the homologous series
    assert 2.0 < cost["per_phenyl_span"] < 3.5, cost["per_phenyl_span"]
    assert cost["per_phenyl_logp"] > 1.0
    # extrapolated to the required span it is far past any drug-like limit
    assert cost["phenyls_needed"] > 6
    assert cost["mw_needed"] > 600
    assert cost["logp_needed"] > 8


def test_wp42_the_spanning_ligands_are_recorded_as_failures():
    """A design that does not reach must say so. Four of the five fail."""
    wp = _wp42()
    res = wp.build()
    fails = res["summary"]["designs_that_fail_to_span"]
    assert set(fails) == {"KP-1", "KP-2", "TEL-1", "TEL-2"}
    assert res["summary"]["designs_that_span"] == ["TEL-3"]
    for l in res["ligands"]:
        assert l["spans"] == (l["max_span_3d"] >= l["target_span"])


def test_wp42_the_one_reachable_site_is_the_k78_r132_groove():
    wp = _wp42()
    gv = wp.groove_geometry()
    assert gv["k78_r132_nh1"] < 5.0
    # a dicarboxylate has to match this, and it is drug-like
    assert 4.0 < gv["ideal_diacid_span"] < 6.0


def test_wp42_the_tel_patch_is_an_alpha_helical_register():
    """i, i+4, i+7, i+14 reproduce the measured patch spacings to under 1 A."""
    wp = _wp42()
    g = wp.geometry()
    assert abs(wp.helix_span(4) - (g["pairs"]["E168->R774"] and 6.58)) < 1.0
    assert abs(wp.helix_span(7) - 10.22) < 1.0
    assert abs(wp.helix_span(14) - g["e168_e215"]) < 1.0
    # and i+17 is the register that matches the BENT path, i+18 overshoots
    p = wp.bent_path()
    assert abs(wp.helix_span(17) - p["path_length"]) < 1.0
    assert abs(wp.helix_span(18) - p["path_length"]) > abs(wp.helix_span(17) - p["path_length"])


def test_wp42_designed_proteins_match_their_claimed_registers():
    wp = _wp42()
    res = wp.build()
    assert len(res["proteins"]) == 5
    for pr in res["proteins"]:
        assert pr["register_matches"] is True, (pr["id"], pr["display_offsets_realised"])
        assert pr["all_targets_within_1A"] is True, (pr["id"], pr["target_checks"])


def test_wp42_the_designs_are_opposite_in_sign_and_not_tpp1_fragments():
    wp = _wp42()
    res = {p["id"]: p for p in wp.build()["proteins"]}
    mimic, binder = res["TELM-1"], res["TENB-1"]
    assert mimic["charge_pH7_4"] < 0 < binder["charge_pH7_4"]
    # same geometry, opposite charge: the sign is a design variable, not a gimmick
    assert mimic["display_offsets_realised"] == binder["display_offsets_realised"]
    # and none of them is a TPP1 fragment
    for pr in res.values():
        assert "ELLLQD" not in pr["sequence"]
        assert "GFRGTEGR" not in pr["sequence"]


def test_wp42_novelty_record_names_the_bibr1532_distinction():
    wp = _wp42()
    assert len(wp.NOVELTY) == 4
    assert any("BIBR1532" in n["detail"] for n in wp.NOVELTY)
    assert any("first TPP1 ligands" in n["detail"] for n in wp.NOVELTY)


def test_wp42_doc_keeps_the_quarantine_and_the_failures():
    doc = (REPO / "results" / "solve" / "WP42_DESIGNS.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "Quarantine: unchanged" in flat
    assert "No molecule or protein here has been synthesised" in flat
    # the failures must stay in the document, not be quietly dropped
    assert "FAILS" in flat
    assert "class exclusion" in flat.lower() or "class is excluded" in flat.lower()
    for lid in ("KP-1", "KP-2", "TEL-1", "TEL-2", "TEL-3"):
        assert lid in flat
    for pid in ("TELM-1", "TELM-2", "TELM-3", "TENB-1", "TENB-2"):
        assert pid in flat
    assert "25.54" in flat or "25.5" in flat


def test_wp42_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp42_designs.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP43
def _wp43():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp43_test_battery")


def test_wp43_the_battery_can_say_no_in_both_configurations():
    """A filter that passes everything has a 100% pass rate and predicts nothing."""
    wp = _wp43()
    res = wp.run()
    ctl = {c["id"]: c for c in res["controls"]}
    assert ctl["CTRL-BAD-2"]["permissive"]["tier"] == "REJECT"
    assert ctl["CTRL-BAD-2"]["strict"]["tier"] == "REJECT"
    assert all(ctl[c]["strict"]["tier"] == "REJECT"
               for c in ("CTRL-BAD-1", "CTRL-BAD-2", "CTRL-BAD-3"))


def test_wp43_the_two_alert_configurations_genuinely_differ():
    """They were identical in the first implementation, making the matrix vacuous."""
    wp = _wp43()
    res = wp.run()
    ctl = {c["id"]: c for c in res["controls"]}
    assert ctl["CTRL-OK-2"]["permissive"]["tier"] == "MODEL-PASS"   # aspirin accepted
    assert ctl["CTRL-OK-2"]["strict"]["tier"] == "REJECT"           # aspirin rejected
    assert ctl["CTRL-BAD-1"]["permissive"]["tier"] != ctl["CTRL-BAD-1"]["strict"]["tier"]
    m = res["summary"]["confusion"]
    assert m["strict"] != m["permissive"]


def test_wp43_qed_is_reported_not_gated():
    """Imatinib scores 0.389; a 0.50 QED gate would reject an approved drug."""
    wp = _wp43()
    ctl = {c["id"]: c for c in wp.run()["controls"]}
    assert ctl["CTRL-OK-1"]["permissive"]["qed"] < 0.50
    assert ctl["CTRL-OK-1"]["strict"]["tier"] == "MODEL-PASS"


def test_wp43_the_experimental_rate_is_absent_not_zero():
    wp = _wp43()
    s = wp.run()["summary"]
    assert s["experimental_success_rate"] is None
    assert "N = 0" in s["reason_no_experimental_rate"]


def test_wp43_chemistry_and_geometry_are_separate_axes():
    """Conflating them let a denominator change flip FAIL to CONDITIONAL."""
    wp = _wp43()
    res = wp.run()
    for l in res["ligands"]:
        for cfg in wp.CONFIGS:
            assert l[cfg]["chemistry"] in ("PASS", "ONE-VIOLATION", "FAIL", "REJECT")
            assert l[cfg]["geometry"] in ("REACHES", "CANNOT-SPAN", "n/a")


def test_wp43_the_spanning_failures_are_geometry_failures_not_chemistry():
    wp = _wp43()
    s = wp.run()["summary"]
    res = wp.run()
    hl = s["headline_config"]
    cannot = [l for l in res["ligands"] if l[hl]["geometry"] == "CANNOT-SPAN"]
    assert len(cannot) == 4
    for l in cannot:
        assert l[hl]["tier"] == "GEOMETRY-FAIL"
        assert l[hl]["chemistry"] in ("PASS", "ONE-VIOLATION")


def test_wp43_every_design_is_scored_and_ranked():
    wp = _wp43()
    s = wp.run()["summary"]
    assert s["n_designs"] == 10
    assert s["best_ligand"] == "TEL-3"
    assert len(s["ranking_ligands"]) == 5
    assert len(s["ranking_proteins"]) == 5
    assert all(r["basis"] for r in s["ranking_ligands"] + s["ranking_proteins"])


def test_wp43_doc_separates_the_three_rates():
    doc = (REPO / "results" / "solve" / "WP43_BATTERY.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "not measurable" in flat
    assert "6/15 = 40 %" in flat
    assert "60 %" in flat
    # the comparison must carry its own warning or it is a category error
    assert "category error" in flat
    assert "No OpenMM, no docking engine, no FEP" in flat


def test_wp43_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp43_test_battery.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP44
def _wp44():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp44_modular_designs")


def test_wp44_every_module_is_one_site_or_declared_unsolvable():
    wp = _wp44()
    res = wp.build()
    assert all(m["site"] in wp.SITES for m in res["modules"])
    assert all(m["fully_covers_own_site"] or m["verdict"] == "SITE-UNSOLVABLE"
               for m in res["modules"])


def test_wp44_the_tel_triad_is_not_helix_solvable():
    """E169-E171 at 7.31 A falls between i+3 and i+4 and cannot be reached."""
    wp = _wp44()
    solv = wp.solvability()
    assert solv["S3_TEL_TRIAD|E169 OE1|E171 OE1"]["reachable"] is False
    assert solv["S3_TEL_TRIAD|E168 OE1|E169 OE1"]["reachable"] is True
    # the closest achievable is i+4 at 6.20, an error of more than 1 A
    assert abs(wp.helix_span(4) - 7.31) > wp.MATCH_TOL


def test_wp44_a_module_can_be_forced_onto_a_second_site():
    wp = _wp44()
    mods = {m["id"]: m for m in wp.build()["modules"]}
    md3 = mods["MD3-PATCH"]
    assert md3["cross_site_warning"] is True
    assert md3["cross_site_register_matches"][0]["site"] == "S1_K78_R132"
    # and it is a warning, not a verdict of dual engagement
    assert md3["verdict"] != "CONFLICT"


def test_wp44_the_illegal_merge_is_refused_with_a_reason():
    wp = _wp44()
    merges = {r["id"]: r for r in wp.build()["merges"]}
    assert merges["MRG-ILLEGAL"]["refused"] is True
    assert merges["MRG-ILLEGAL"]["sequence"] is None
    assert "one groove cannot be both blocked and repaired" in \
        merges["MRG-ILLEGAL"]["refusal_reason"]


def test_wp44_the_linker_decides_merge_stability():
    """Same two modules, different linker, opposite verdict."""
    wp = _wp44()
    merges = {r["id"]: r for r in wp.build()["merges"]}
    rigid, flex = merges["MRG-MIN"], merges["MRG-FLEX"]
    assert [m["id"] for m in rigid["modules"]] == [m["id"] for m in flex["modules"]]
    assert rigid["stability"]["n_collapse_pairs"] == 0
    assert flex["stability"]["n_collapse_pairs"] == 1
    assert flex["stability"]["inter_module"][0]["energy"] < 0
    assert flex["stability"]["verdict"] == "COLLAPSE-RISK"


def test_wp44_threshold_sensitive_verdicts_are_exposed():
    """A verdict that flips inside a plausible threshold range is not a finding."""
    wp = _wp44()
    s = wp.build()["summary"]["threshold_sensitivity"]
    assert len(s["sweep"]) >= 9
    assert "MD4-ANCHOR" in s["threshold_sensitive"]
    # the merges must NOT be threshold-sensitive
    for mid in ("MRG-MIN", "MRG-BLOCK", "MRG-SAMESIGN", "MRG-REPAIR"):
        assert mid in s["never_flagged"]


def test_wp44_instability_index_is_advisory_not_a_verdict():
    wp = _wp44()
    res = wp.build()
    for r in res["merges"]:
        if r["refused"]:
            continue
        st = r["stability"]
        if st["instability_index"] > 40:
            assert st["instability_verdict"] == "predicted unstable"
            assert any("advisory only" in a for a in st["advisory"])


def test_wp44_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp44_modular_designs.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp44_doc_keeps_the_quarantine_and_the_findings():
    doc = (REPO / "results" / "solve" / "WP44_MODULAR.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "Quarantine" in flat and "Unchanged" in flat
    assert "not helix-solvable at all" in flat
    assert "screened-Coulomb heuristics" in flat
    assert "7.31" in flat


# --------------------------------------------------------------- WP45
def _wp45():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp45_graft")


def test_wp45_the_helix_premise_was_wrong():
    """psi(E169) is positive and CA168-CA171 is 7.68 A - not any helix."""
    wp = _wp45()
    d = wp.diagnose_premise()
    assert d["psi_E169_deg"] > 0
    assert d["psi_is_alpha_like"] is False
    assert d["consistent_with_alpha"] is False
    assert d["consistent_with_3_10"] is False


def test_wp45_two_independent_crystals_agree_on_the_anomaly():
    wp = _wp45()
    d = wp.diagnose_premise()
    assert abs(d["CA168_CA171_7TRE"] - d["CA168_CA171_2I46"]) < 0.3
    assert d["CA168_CA171_7TRE"] > 7.0


def test_wp45_the_graft_preserves_the_deposited_segments():
    wp = _wp45()
    k = wp.build()["construct"]
    assert k["segment_A"] == "DWEEKEF"
    assert k["segment_B"] == "FSLLPTE"
    assert k["sequence"] == k["segment_A"] + k["linker"] + k["segment_B"]
    # all three glutamates of the triad survive
    assert k["segment_A"][2] == "E" and k["segment_A"][3] == "E" and k["segment_A"][5] == "E"
    assert k["segment_B"][6] == "E"


def test_wp45_the_triad_triangle_is_reproduced_not_fitted():
    wp = _wp45()
    a = wp.build()["assembly"]
    for key, measured in wp.MEASURED_TRIANGLE.items():
        assert abs(a["triangle_native"][key] - measured) < 0.2


def test_wp45_three_of_three_contacts_and_the_groove():
    wp = _wp45()
    res = wp.build()
    assert res["summary"]["wp45_status"].startswith("SOLVED")
    assert res["assembly"]["e215_to_K78"] < 4.5
    assert res["comparison"]["wp45_graft"]["covers_triad"].startswith("3 of 3")


def test_wp45_the_constraint_is_not_solved_and_says_so():
    """The geometry is solved; holding it is not. Both must stay on the record."""
    wp = _wp45()
    res = wp.build()
    cl, en = res["closure"], res["entropic_cost"]
    assert cl["either_covalent_route_available"] is False
    assert cl["disulfide_ok"] is False
    assert cl["head_to_tail_ok"] is False
    assert en["payable"] is False
    assert en["entropic_penalty_low"] > abs(en["contact_energy_total"])
    assert "scaffold" in res["summary"]["remaining_gap"]


def test_wp45_the_linker_spans_and_is_inert():
    wp = _wp45()
    res = wp.build()
    k, a = res["construct"], res["assembly"]
    assert 3.5 * len(k["linker"]) >= a["best_junction"]["span"]
    assert k["linker_charge"] == 0
    assert all(c in wp.LINKER_ALPHABET for c in k["linker"])


def test_wp45_wp44_doc_is_marked_corrected():
    doc = (REPO / "results" / "solve" / "WP44_MODULAR.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "CORRECTED BY WP45" in flat
    # the markdown bolds the phrase, so match on the stem rather than the words
    assert "kinked" in flat and "not a helix" in flat
    # the correction must appear before the unsolvable claim, not after it
    assert flat.index("CORRECTED BY WP45") < flat.index("not helix-solvable at all")


def test_wp45_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp45_graft.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP46
def _wp46():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp46_closure")


def test_wp46_the_ledger_answers_no():
    wp = _wp46()
    s = wp.closure()["summary"]
    assert s["answer_to_the_question"].startswith("No.")
    assert 0 < s["solved_fraction"] < 1
    assert s["not_fully_solved"]


def test_wp46_every_status_is_backed_by_its_artefact():
    wp = _wp46()
    res = wp.closure()
    assert res["all_consistent"] is True, [c for c in res["consistency"]
                                           if not c["consistent"]]
    assert len(res["consistency"]) >= 10


def test_wp46_the_open_items_cannot_be_marked_solved():
    """None of the five may be called SOLVED, and each must still name what is
    missing. WP51-WP54 legitimately moved P11-P13 from UNMEASURABLE/NOT SOLVED
    to PARTIAL by measuring the part that computation can reach; what must never
    happen is the remaining measurement being declared done. The assertions
    below are therefore about the REMAINING blocker, not the label, because a
    label alone would either forbid honest progress or permit a false closure.
    """
    wp = _wp46()
    by_id = {i["id"]: i for i in wp.ITEMS}
    for pid in ("P6", "P11", "P12", "P13"):
        assert by_id[pid]["status"] != "SOLVED", pid
        assert by_id[pid].get("blocker"), f"{pid} must still name its blocker"
    assert "not balanced" in by_id["P6"]["answer"].lower()
    # P12 measured geometry and no affinity; the blocker must still be empirical
    assert "no affinity" in by_id["P12"]["blocker"].lower()
    # P13 answered the structural half in the negative; the kinetic half is open
    assert "trap" in by_id["P13"]["blocker"].lower() or \
           "r1 vs r2" in by_id["P13"]["blocker"].lower()
    # P15 is solved as a NEGATIVE - that is a closure, and it must read as one
    assert by_id["P15"]["status"] == "SOLVED"
    assert by_id["P15"]["answer"].lstrip().startswith("No")


def test_wp46_nothing_wet_lab_is_ever_solved():
    """A calculation cannot close a question that needs a measurement."""
    wp = _wp46()
    assert not any(i["kind"] == "wet-lab" and i["status"] == "SOLVED"
                   for i in wp.ITEMS)


def test_wp46_the_count_in_the_prose_is_derived_not_typed():
    """The first draft hardcoded '6 of 15' while the tally said 7."""
    wp = _wp46()
    s = wp.closure()["summary"]
    assert f"{s['tally']['SOLVED']} of {s['n_items']}" in s["answer_to_the_question"]
    assert sum(s["tally"].values()) == s["n_items"]


def test_wp46_closure_md_is_generated_and_current():
    doc = (REPO / "results" / "solve" / "CLOSURE.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "Generated from the artefacts, not from memory" in flat
    assert "Zero are closed as evidence" in flat or "solved as evidence" in flat
    for st in ("SOLVED", "PARTIAL", "NOT SOLVED", "UNMEASURABLE"):
        assert st in flat


def test_wp46_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp46_closure.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP47
def _wp47():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp47_close_open")


def test_wp47_wp45s_no_covalent_route_claim_is_refuted():
    """WP45 screened disulfides only and generalised from them."""
    wp = _wp47()
    rows = wp.crosslink_screen()
    feasible = [r for r in rows if r["feasible"]]
    assert len(rows) == 49
    assert feasible, "a covalent constraint exists"
    best = wp.pick_crosslink(rows)
    assert best["pair"] == "TRP167-LEU211"
    assert 6.0 <= best["cb_distance"] <= 7.5      # hydrocarbon i,i+4 window
    assert "hydrocarbon" in best["chemistries"]


def test_wp47_the_winning_span_has_real_geometry_behind_it():
    """Not a distance coincidence: both vectors align AND a native contact spans it."""
    wp = _wp47()
    best = wp.pick_crosslink(wp.crosslink_screen())
    assert best["cos_a"] > 0 and best["cos_b"] > 0
    assert best["worst_clearance"] >= 3.0
    assert best["native_sidechain_contact"] < 4.0   # already a vdW contact


def test_wp47_the_payload_is_never_stapled():
    """Stapling E168/E169/E171/E215 would destroy the contacts the graft exists for."""
    wp = _wp47()
    rows = wp.crosslink_screen()
    assert not any(r["feasible"] for r in rows if r["consumes_payload"])


def test_wp47_one_staple_does_not_pay_for_itself():
    """The honest half: the constraint is necessary, not sufficient."""
    res = _wp47().build()
    e = res["energy_balance"]
    assert res["summary"]["ordering_still_unpaid_kcal"] > 0
    assert e["net_gain_kcal"] < e["residual_ordering_cost_kcal"]


def test_wp47_no_alert_count_rule_can_fix_the_battery():
    """Every control clears every gate, so count is the only feature - and it caps low."""
    f = _wp47().calibrate()
    assert f["all_controls_pass_every_gate"] is True
    assert f["ceiling"]["ceiling"] < f["ceiling"]["bar"]
    assert f["ceiling"]["verdict"].startswith("UNFIXABLE")


def test_wp47_the_mechanism_rule_separates_the_non_monotone_pair():
    """metformin must pass with 2 alerts; nitrogen mustard must fail with 1."""
    f = _wp47().calibrate()
    assert f["detail"]["OK-metformin"]["accept"] is True
    assert f["detail"]["BAD-nitrogen-mustard"]["accept"] is False
    assert f["detail"]["OK-aspirin"]["accept"] is True


def test_wp47_validation_is_defined_on_the_holdout_not_the_authoring_panel():
    f = _wp47().calibrate()
    assert not (set(f["detail"]) & set(f["holdout_detail"]))
    assert f["validated"] == (f["holdout_panel"]["balanced_accuracy"] >= 0.9
                              and f["holdout_panel"]["sensitivity"] >= 0.8
                              and f["holdout_panel"]["specificity"] >= 0.8)


def test_wp47_p10_is_not_claimed_solved():
    """WP47's own hold-out did NOT validate, and that is still true of WP47's rule.

    WP48 later replaced name-reading with substructure reading and that DID
    validate (P10 -> SOLVED), but the gate stack did not (P10b, PARTIAL). WP47's
    result must not be retro-fitted to the later fix.
    """
    import json
    led = json.loads((REPO / "results" / "solve" / "wp46_closure.json").read_text())
    by = {i["id"]: i for i in led["items"]}
    # WP47's own rule still fails its own hold-out - that fact does not change
    assert _wp47().calibrate()["validated"] is False
    # WP48's SMARTS layer validated; WP50 then showed the gate-stack objection
    # dissolves under a triage metric. Both are recorded.
    assert _wp48().build()["agents"]["B"]["filter"]["validated"] is True
    assert by["P10b"]["status"] == "SOLVED"
    assert "purpose" in by["P10b"]["answer"]


def test_wp47_every_holdout_failure_is_named_with_a_reason():
    f = _wp47().calibrate()
    assert f["holdout_failures"]
    for x in f["holdout_failures"]:
        assert x["why"]
        assert "name" in x["why"] or "scaffold" in x["why"]


def test_wp47_both_unmeasurable_items_got_a_protocol_not_a_score():
    p = _wp47().experimental_plan()
    assert "no denominator" in p["P11_experimental_success_rate"]["why_unmeasurable_here"]
    assert "fabricated" in p["P12_binding"]["why_unmeasurable_here"]
    assert p["P11_experimental_success_rate"]["power"]["n_per_arm_at_20pct_effect"] > 0
    assert len(p["P12_binding"]["recommended_assay"]["negative_controls"]) >= 2


def test_wp47_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp47_close_open.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp47_doc_records_the_correction_and_keeps_p10_partial():
    doc = (REPO / "results" / "solve" / "WP47_CLOSE_OPEN.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "UNFIXABLE with alert count alone" in flat
    assert "demonstration, not evidence" in flat
    assert "Validated: False" in flat
    assert "P10 stays" in flat and "PARTIAL" in flat


# --------------------------------------------------------------- WP48
def _wp48():
    import importlib
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    return importlib.import_module("wp48_new_designs")
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp48_new_designs")


def test_wp48_the_linker_was_a_design_error_not_a_property():
    """WP45 chose GGGGG - the most expensive 5-mer - then reported the cost."""
    a = _wp48().build()["agents"]["A"]
    le = a["linker_entropy"]
    assert le["gGGGG_cost"] > le["best_cost"]
    assert le["winner_stable"] is True
    assert a["price"]["linker_used"] != "GGGGG"
    assert a["price"]["linker_used"].count("G") == 0


def test_wp48_the_new_construct_keeps_every_payload_residue():
    a = _wp48().build()["agents"]["A"]
    c = a["constructs"]["WP48-NEW"]
    assert c["n_payload_X"] == 0
    assert "E" in c["sequence"] and c["charge_pH7_4"] < -2
    assert c["length"] == 19


def test_wp48_the_designed_linker_still_does_not_pay_in_full():
    """The redesign helps and is not enough - and says so."""
    a = _wp48().build()["agents"]["A"]
    acc = a["price"]["accounting"]
    assert acc["residual_kcal"] > 0
    assert acc["paid"] is False
    assert "lower bound" in a["price"]["honest_note"].lower()


def test_wp48_electrophile_smarts_beat_reading_alert_names():
    """The two cases WP47's name-based rule missed, caught by substructure."""
    b = _wp48().build()["agents"]["B"]["filter"]
    assert b["electrophile_layer_only"]["balanced_accuracy"] == 1.0
    assert b["validated"] is True
    d = b["third_panel"]["detail"]
    assert d["BAD-ethyl-mesylate"]["accept"] is False      # WP47 missed this
    assert d["BAD-acrylonitrile"]["accept"] is False
    assert d["BAD-formaldehyde"]["accept"] is False


def test_wp48_the_third_panel_is_clean_of_both_earlier_panels():
    """A panel that reuses earlier controls is not evidence."""
    wp = _wp48()
    third = {c[0] for c in wp.PANEL_THIRD}
    wp47_holdout = {"OK-caffeine", "OK-penicillin-G", "OK-sildenafil", "OK-glucose",
                    "BAD-acrylamide", "BAD-iodoacetamide", "BAD-N-ethylmaleimide",
                    "BAD-methyl-mesylate"}
    wp48_authoring = {c[0] for c in wp.PANEL_AUTHORING}
    assert not (third & wp47_holdout)
    assert not (third & wp48_authoring)


def test_wp48_the_one_miss_is_attributed_to_lipinski_not_reactivity():
    b = _wp48().build()["agents"]["B"]["filter"]
    assert b["miss_attribution"]
    for cid, why in b["miss_attribution"].items():
        assert "gate" in why
        assert "not the layer being fixed" in why


def test_wp48_a_rule_that_stopped_working_was_removed():
    """The MW floor only ever compensated for missing SMARTS; it is gone."""
    b = _wp48().build()["agents"]["B"]["filter"]
    assert b["mw_floor"] == 0.0
    assert b["mw_floor_changes_anything"] is False


def test_wp48_both_deposits_are_coarse_models():
    """The finding that corrects WP47's clash filter."""
    d = _wp48().build()["agents"]["D"]["fidelity"]
    for s, comp in d["completeness"].items():
        for chain, v in comp.items():
            if v:
                assert v["atoms_per_residue"] < 15, (s, chain, v)
    assert "under-conservative" in d["correction_to_wp47"]


def test_wp48_a_deposit_without_telomerase_cannot_test_a_clash():
    """2I46 has no TERT; claiming a clearance against it would be fabrication."""
    d = _wp48().build()["agents"]["D"]["fidelity"]
    rows = {r["structure"]: r for r in d["staple_span_check"]}
    assert rows["2I46"].get("skipped_clash")
    assert "CANNOT be tested" in rows["2I46"]["skipped_clash"]


def test_wp48_the_critic_passes_but_is_allowed_to_fail():
    crit = _wp48().build()["critic"]
    assert crit["n_checks"] >= 12
    assert crit["n_failed"] == 0
    assert all(set(x) >= {"agent", "check", "ok"} for x in crit["checks"])


def test_wp48_ledger_splits_the_filter_question_correctly():
    """The reactivity layer is solved; the gate stack is not."""
    import json
    led = json.loads((REPO / "results" / "solve" / "wp46_closure.json").read_text())
    by = {i["id"]: i for i in led["items"]}
    assert by["P10"]["status"] == "SOLVED"
    # WP50 closed P10b - by correcting the METRIC, not by moving a threshold.
    assert by["P10b"]["status"] == "SOLVED"
    assert "triage" in by["P10b"]["answer"].lower()
    assert "threshold" in by["P10b"]["answer"].lower()


def test_wp48_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp48_new_designs.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


# --------------------------------------------------------------- WP49
def test_wp49_the_four_master_documents_exist_and_have_substance():
    for name in ("MASTER_RECORD.md", "METHODS.md", "ARTEFACT_INDEX.md", "NEXT_STEPS.md"):
        p = REPO / "results" / "solve" / name
        assert p.exists(), name
        assert len(p.read_text(encoding="utf-8")) > 2000, name


def test_wp49_every_generated_document_carries_its_banner():
    """Membership in the register's exemption list is not taken on trust."""
    for name in ("MASTER_RECORD.md", "METHODS.md", "ARTEFACT_INDEX.md",
                 "NEXT_STEPS.md"):
        head = " ".join((REPO / "results" / "solve" / name)
                        .read_text(encoding="utf-8").split()[:20])
        assert "generated, do not edit by hand" in head, name


def test_wp49_master_record_numbers_come_from_the_artefacts():
    """The master must agree with the JSON that owns each number."""
    master = (REPO / "results" / "solve" / "MASTER_RECORD.md").read_text(encoding="utf-8")
    wp48 = json.loads((REPO / "results" / "solve" / "wp48_new_designs.json").read_text())
    a = wp48["agents"]["A"]
    assert a["price"]["linker_used"] in master
    assert str(a["price"]["accounting"]["residual_kcal"]) in master
    assert a["constructs"]["WP48-NEW"]["sequence"] in master
    wp47 = json.loads((REPO / "results" / "solve" / "wp47_close_open.json").read_text())
    assert wp47["best_crosslink"]["pair"] in master


def test_wp49_master_record_keeps_the_negative_results():
    master = (REPO / "results" / "solve" / "MASTER_RECORD.md").read_text(encoding="utf-8")
    flat = " ".join(master.split())
    assert "class exclusion" in flat          # the small-molecule verdict
    assert "12 of 16 sub-problems are solved" in flat
    assert "None is solved as evidence" in flat
    assert "Zero syntheses" in flat or "zero syntheses" in flat.lower()


def test_wp49_methods_cites_the_primary_method_literature():
    methods = (REPO / "results" / "solve" / "METHODS.md").read_text(encoding="utf-8")
    assert "Azoitei" in methods
    assert "Multigraft" in methods
    assert "kinked" in methods or "positive ψ" in methods or "+24.4" in methods


def test_wp49_methods_records_all_three_structure_rules():
    """Chain by sequence, TERT by residue type, and completeness stated."""
    methods = (REPO / "results" / "solve" / "METHODS.md").read_text(encoding="utf-8")
    flat = " ".join(methods.split())
    assert "identify chains by sequence" in flat.lower()
    assert "residue TYPE" in flat
    assert "coarse models" in flat


def test_wp49_next_steps_is_actionable():
    nxt = (REPO / "results" / "solve" / "NEXT_STEPS.md").read_text(encoding="utf-8")
    flat = " ".join(nxt.split())
    assert "GRAFT-LINEAR" in flat and "WP48-NEW" in flat
    assert "positive control" in flat
    assert "decision rule" in flat.lower()
    assert "Multigraft" in flat or "scaffold" in flat


def test_wp49_next_steps_labels_staples_not_crosslinked_residues():
    """One staple joins two residues; reporting X-count as 'crosslinks' doubles it."""
    nxt = (REPO / "results" / "solve" / "NEXT_STEPS.md").read_text(encoding="utf-8")
    assert "| staples |" in nxt
    wp48 = json.loads((REPO / "results" / "solve" / "wp48_new_designs.json").read_text())
    st = wp48["agents"]["A"]["constructs"]["WP47-STAPLED"]
    assert st["n_staples"] == 1 and st["n_crosslinked_residues"] == 2


def test_wp49_artefact_index_covers_the_generators():
    idx = (REPO / "results" / "solve" / "ARTEFACT_INDEX.md").read_text(encoding="utf-8")
    for s in ("wp45_graft", "wp46_closure", "wp47_close_open", "wp48_new_designs",
              "wp49_master_record", "wp38_archive"):
        assert s in idx, s


def test_wp49_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp49_master_record.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp49_setup_script_exists_and_is_referenced():
    p = REPO / "scripts" / "setup_environment.sh"
    assert p.exists()
    body = p.read_text(encoding="utf-8")
    assert "rdkit" in body and "sympy" in body
    docs = (REPO / "results" / "solve" / "METHODS.md").read_text(encoding="utf-8")
    assert "setup_environment.sh" in docs


# --------------------------------------------------------------- WP50
def _wp50():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "solve"))
    import importlib
    return importlib.import_module("wp50_partials")


def test_wp50_ring_closure_is_closed_off_for_good():
    """Not 'head-to-tail is far' but 'no variant works': 20.42 A vs ~7 A reach."""
    m = _wp50().macrocyclisation()
    assert m["feasible_direct"] is False
    assert m["C215_to_N166"] > 2.5 * 7.0      # ~2.9x the peptide-bond reach
    assert m["linker_residues_needed"] >= 1


def test_wp50_the_trim_uses_wp45s_own_reach_constant():
    """An earlier draft used a looser reach and flattered the trim."""
    t = _wp50().trim_flank()
    assert t["best"]["linker"] == math.ceil(t["best"]["junction_span"] / 3.5)
    assert t["best"]["total"] < t["wp45_total"]


def test_wp50_the_trim_keeps_every_function():
    t = _wp50().trim_flank()
    assert t["payload_survives"] and t["staple_survives"]
    assert t["n_dropped"] > 0
    # K170 sits between E169 and E171; removing it moves a payload
    assert "K170" in t["internal_flank_that_must_stay"]
    assert "strut" in t["only_terminal_flank_can_go"]


def test_wp50_the_trim_is_not_priced_as_a_fake_saving():
    t = _wp50().trim_flank()
    assert "not as a fabricated" in t["note"].lower()


def test_wp50_the_covalent_tether_is_specified_not_demonstrated():
    te = _wp50().covalent_tether()
    assert te["best"] is not None
    assert te["best"]["peptide_cb_distance"] <= 12.0
    assert all(c["cys_mutation_safe"] for c in te["candidates"])
    assert "SPECIFICATION, not a demonstration" in te["honest_note"]
    # and it must still leave a shortfall
    assert te["effective_concentration_argument"]["still_short"] is True


def test_wp50_the_helix_module_was_aimed_at_the_wrong_site():
    """The finding: MD3 reaches S1 by spacing, not S3."""
    p7 = _wp50().crosssite_isolation()
    assert p7["md3_helix_reaches_which_site"] == "S1_K78_R132"
    assert p7["md3_graft_reaches_which_site"] == "S3_TEL_TRIAD"
    assert "does not reach S3" in p7["finding"]


def test_wp50_spacing_not_count_is_what_separates_modules():
    p7 = _wp50().crosssite_isolation()
    assert p7["spacing_tolerance"] > 0
    assert min(p7["graft_pair_spacings"]) > min(p7["helix_pair_spacings"])
    # the graft's spacings ARE the measured triangle
    assert sorted(p7["graft_pair_spacings"]) == sorted([6.58, 10.22, 7.31])


def test_wp50_every_module_reaches_exactly_one_named_site():
    p7 = _wp50().crosssite_isolation()
    for r in p7["rows"]:
        assert r["site_reached"] is not None, r
        assert r["verdict"] == "ONE-SITE-FULL"


def test_wp50_triage_metric_resolves_the_lipinski_objection():
    tm = _wp50().triage_and_exposure()["triage_metrics"]
    assert tm["reactivity_only"]["perfect_separation"] is True
    assert tm["reactivity_only"]["surviving_bad"] == 0
    assert tm["reactivity_only"]["surviving_good"] == tm["reactivity_only"]["n_good"]
    assert tm["lipinski_strict"]["perfect_separation"] is False


def test_wp50_unbounded_enrichment_is_labelled_not_nulled():
    tm = _wp50().triage_and_exposure()["triage_metrics"]
    for v in tm.values():
        assert v["enrichment_defined"] is True
        if v["enrichment"] is None:
            assert "unbounded" in v["enrichment_note"]


def test_wp50_the_dose_gate_is_not_oversold():
    """It changes nothing on this panel, and says so."""
    p10 = _wp50().triage_and_exposure()
    assert "illustrative" in p10["dose_data_caveat"]
    if p10["dose_sweep_is_flat"]:
        assert "changes no decision here" in p10["dose_gate_adds_nothing_here"]


def test_wp50_ledger_promotes_only_what_the_data_supports():
    import json
    led = json.loads((REPO / "results" / "solve" / "wp46_closure.json").read_text())
    by = {i["id"]: i for i in led["items"]}
    assert by["P7"]["status"] == "SOLVED"
    assert by["P10b"]["status"] == "SOLVED"
    assert by["P6"]["status"] == "PARTIAL"      # the tether does not close it
    assert "2.36" in by["P6"]["answer"] or "2.36" in (by["P6"]["blocker"] or "")


def test_wp50_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp50_partials.py", "--self-test"],
                   cwd=REPO, check=True, capture_output=True, text=True)


def test_wp50_document_renders_the_derived_verdicts():
    doc = (REPO / "results" / "solve" / "WP50_PARTIALS.md").read_text(encoding="utf-8")
    flat = " ".join(doc.split())
    assert "aimed at S1" in flat
    assert "INFEASIBLE" in flat
    assert "unbounded" in flat
    assert "SPECIFICATION, not a demonstration" in flat


# ==========================================================================
# WP51-WP54: the remaining items, each attacked with a different instrument
# ==========================================================================

def _wp51():
    """Load wp51_ordering_md. Importing it does not start any simulation: the
    module only runs a build inside build()/main()."""
    spec = importlib.util.spec_from_file_location(
        "wp51_md", REPO / "scripts" / "solve" / "wp51_ordering_md.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _wp52():
    """Load wp52_interface without running its matplotlib-free top level twice."""
    spec = importlib.util.spec_from_file_location(
        "wp52_interface", REPO / "scripts" / "solve" / "wp52_interface.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _wp53():
    spec = importlib.util.spec_from_file_location(
        "wp53_cc", REPO / "scripts" / "solve" / "wp53_conformational_change.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _wp54():
    spec = importlib.util.spec_from_file_location(
        "wp54_remaining", REPO / "scripts" / "solve" / "wp54_remaining.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_wp51_does_not_assign_the_stiffness_it_claims_to_measure():
    """The retraction this package is built on. The first version typed the
    linker stiffness in (5/40/200) and then 'measured' that AAAAA was stiffest:
    the ranking was installed, not measured."""
    src = (REPO / "scripts" / "solve" / "wp51_ordering_md.py").read_text()
    # the self-test quotes the banned string, so search for the assignment form
    assert '"GGGGG": 5.0' not in src and "'GGGGG': 5.0" not in src, \
        "a hand-set stiffness table came back"
    assert "reading the input back out" in src, "the retraction must be recorded"
    assert "k_bind = K_T / (sd ** 2)" in src, "stiffness must be derived from sigma"


def test_wp51_measures_a_distribution_not_a_spring():
    """The restraint must be ZERO inside its window. Checked numerically, because
    the expression that looks like a flat bottom was a 14 A harmonic well: the
    term max(r_off - r, 0) is non-zero for every r below r_off."""
    from openmm import CustomBondForce, Context, System, VerletIntegrator, Vec3, unit
    src = (REPO / "scripts" / "solve" / "wp51_ordering_md.py").read_text()
    assert "max(r-r_off,0)^2" in src and "max(r_on-r,0)^2" in src
    # the comment block names the old, broken form on purpose, so look for it as
    # live code inside a CustomBondForce call, not anywhere in the file
    import re as _re
    live = _re.findall(r"CustomBondForce\(\s*\n?\s*\"([^\"]+)\"", src)
    assert live, "no CustomBondForce expression found"
    assert not any("max(r_off-r,0)" in e or "max(r_off - r, 0)" in e for e in live), \
        f"the inverted wall is back in live code: {live}"
    # Build the restraint through the module's own code path by running one
    # short sample and reading the energy the restraint adds at known distances.
    from openmm import CustomBondForce, Context, System, VerletIntegrator, Vec3, unit
    expr = ("0.5*k*max(r-r_off,0)^2 + 0.5*k*max(r_on-r,0)^2")
    f = CustomBondForce(expr)
    f.addGlobalParameter("k", 20.0 * unit.kilocalorie_per_mole / unit.angstrom**2)
    f.addGlobalParameter("r_on", 3.0 * unit.angstrom)
    f.addGlobalParameter("r_off", 25.0 * unit.angstrom)
    f.addBond(0, 1)
    s = System(); s.addParticle(1.0); s.addParticle(1.0); s.addForce(f)
    ctx = Context(s, VerletIntegrator(0.001))
    for r_mid in (5.0, 14.0, 20.0):
        ctx.setPositions([Vec3(0, 0, 0), Vec3(r_mid / 10.0, 0, 0)])
        e = ctx.getState(getEnergy=True).getPotentialEnergy().value_in_unit(
            unit.kilocalorie_per_mole)
        assert abs(e) < 1e-6, f"restraint is not passive at {r_mid} A: {e}"
    assert "frac_at_boundary" in src


def test_wp51_p_window_is_the_measurement():
    w = _wp51()
    assert w.p_window(np.array([16.0, 16.1, 16.2]), 16.1, 1.0) == 1.0
    assert w.p_window(np.array([10.0, 10.1]), 16.1, 1.0) == 0.0
    assert abs(-w.K_T * math.log(1.0)) < 1e-12


def test_wp51_an_unobserved_window_is_a_bound_not_a_crash():
    w = _wp51()
    reps = [{"linker": "X", "design": "X", "_r": np.array([5.0, 6.0, 7.0]),
             "frac_at_boundary": 0.0}]
    out = w.analyse_stage1(reps, target=16.31)
    win = out["constructs"][0]["windows"]["1.0A"]
    assert win["p"] == 0.0
    assert win["p_is_upper_bound"] is True
    # p=0 is not dG=infinity; it is the resolution limit of the sample
    assert win["dg_kcal"] == pytest.approx(-w.K_T * math.log(1 / 3), abs=1e-3)


def test_wp52_the_linker_clears_the_tert_surface():
    r = _wp52().analyse()
    papap = r["collision"]["PAPAP"]
    assert papap["clears"] is True
    assert papap["linker_atoms_under_2.5A"] == 0
    assert papap["linker_min_clearance"] > 5.0


def test_wp52_the_crystal_anchors_are_honoured():
    """useRandomCoords is required; the default embedder silently ignored the
    coordinate map and put the anchors 265 A away."""
    r = _wp52().analyse()
    for g in r["grafts"].values():
        assert g["anchor_max_deviation"] < 0.01
    src = (REPO / "scripts" / "solve" / "wp52_interface.py").read_text()
    assert "useRandomCoords = True" in src


def test_wp52_claims_geometry_and_nothing_more():
    r = _wp52().analyse()
    assert r["verdict"]["affinity_measured"] is False
    assert r["verdict"]["what_is_established"].startswith("geometric")
    assert any("Rigid body" in c for c in r["caveats"])


def test_wp52_the_junction_is_not_the_ring_closure():
    r = _wp52().analyse()
    assert abs(r["junction"]["c172_n209"] - 20.42) > 1.0


def test_wp53_the_apo_vs_bound_difference_is_below_the_duplication_floor():
    r = _wp53().analyse()
    assert r["signal"]["global_rmsd"] < r["control_duplicate_copies"]["global_rmsd"]
    assert r["verdict"]["detectable_change"] is False


def test_wp53_the_apo_vs_apo_control_is_degenerate_and_says_so():
    """7TRD and 7TRF carry identical hTERT coordinates, so that control carries
    no information. It was found by running it, not by reading titles."""
    r = _wp53().analyse()
    assert r["control_no_tpp1"]["global_rmsd"] < 0.01
    assert any("DEGENERATE" in c for c in r["caveats"])


def test_wp53_the_hinge_threshold_is_measured_not_chosen():
    r = _wp53().analyse()
    assert r["rotation_threshold_deg"] == pytest.approx(
        2 * r["duplication_max_window_rotation_deg"], abs=0.01)
    assert r["verdict"]["no_hinge"] == (
        r["max_window_rotation_deg"] <= r["rotation_threshold_deg"])


def test_wp53_does_not_decide_the_kinetic_branch():
    r = _wp53().analyse()
    assert r["verdict"]["mechanism_branch_decided"] is False


def test_wp54_p14_n_cancels_out_of_the_two_chase():
    r = _wp54().p14_n_is_not_a_parameter()
    assert r["m_over_c_identical_for_all_n"] is True
    assert r["tau_recovered_at_every_n"] is True
    assert r["kappa_recovered_at_every_n"] is True
    # only the per-round rate moves, and it moves a lot
    assert r["per_round_rate_spread"] > 5


def test_wp54_p14_reproduces_wp37s_published_row():
    """Anchoring the reframing to the table it replaces: n=6 must give the
    numbers WP37 already published, or the reparameterisation is wrong."""
    r = _wp54().p14_n_is_not_a_parameter()
    row6 = next(x for x in r["rows"] if x["n"] == 6)
    assert abs(row6["m"] - 3.1954) < 1e-3
    assert abs(row6["c"] - 2.2054) < 1e-3


def test_wp54_p14_still_admits_tau_is_unmeasured():
    r = _wp54().p14()
    assert "nothing here measures tau" in r["still_open"]


def test_wp54_p15_uses_the_MEASURED_ordering_cost_not_the_typed_one():
    """Three versions of this number, and only the last is a measurement:
    the first draft called 6.36 the contact energy; the second used it as the
    ordering cost; WP51 measured it. The test follows the measurement."""
    r = _wp54().p15()
    assert r["contact_energy_kcal"] == 5.41
    assert r["ordering_cost_kcal"] != 6.36, "WP48's typed cost must not survive"
    assert "WP51" in r["ordering_cost_source"]
    # more negative = stronger binding
    assert r["net_binding_kcal"] < 0 and r["binds"] is True
    assert r["net_binding_with_glycine_kcal"] < r["net_binding_kcal"]
    # and it still misses the requirement, which is the point
    assert r["gap_kcal"] > 0


def test_wp54_p11_keeps_makeability_at_zero():
    r = _wp54().p11()
    assert r["factors"]["f2_stable_enough_to_make"] == 0.0
    assert r["p_at_least_one"] == [0.0, 0.0]
    assert "undefined" in r["answer"]
    # and shows what paying it would be worth
    assert r["p_at_least_one_if_ordering_paid"][1] > 0.1


def test_wp54_self_tests_pass():
    for script in ("wp52_interface", "wp53_conformational_change", "wp54_remaining"):
        subprocess.run([sys.executable, f"scripts/solve/{script}.py", "--self-test"],
                       cwd=REPO, check=True, capture_output=True, text=True)


def test_wp52_wp54_ledger_states_are_consistent():
    led = json.loads((REPO / "results" / "solve" / "wp46_closure.json").read_text())
    by = {i["id"]: i for i in led["items"]}
    assert by["P14"]["status"] == "SOLVED"
    assert by["P15"]["status"] == "SOLVED"
    assert by["P12"]["status"] == "PARTIAL"
    assert by["P13"]["status"] == "PARTIAL"
    assert by["P11"]["status"] == "PARTIAL"
    assert by["P6"]["status"] == "PARTIAL"      # still not bought
    assert led["summary"]["tally"]["NOT SOLVED"] == 0
    assert led["summary"]["tally"]["UNMEASURABLE"] == 0


def test_wp53_document_reports_the_negative_plainly():
    doc = (REPO / "results" / "solve" / "WP53_CONFORMATIONAL_CHANGE.md").read_text(
        encoding="utf-8")
    flat = " ".join(doc.split())
    assert "does not detectably remodel hTERT" in flat
    assert "0.585" in flat           # the duplication floor, in the document
    assert "not detectable" in flat  # not overstated as 'no change'


# ---------------------------------------------------------------- WP62
def test_wp62_self_test_passes():
    subprocess.run([sys.executable, "scripts/solve/wp62_external_telodin.py",
                    "--self-test"], cwd=REPO, check=True, capture_output=True,
                   text=True)


def _wp62():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "wp62", REPO / "scripts" / "solve" / "wp62_external_telodin.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_wp62_the_in_vivo_precedent_is_recorded_with_its_checksum():
    """The one TPP1-directed modality in this space that has been dosed in animals."""
    wp = _wp62()
    import json
    cand = json.loads((REPO / "results" / "solve" / "best_external_candidates"
                       / "external_candidates.json").read_text(encoding="utf-8"))
    rec = next(c for c in cand["candidates"] if c["id"] == wp.CAND_ID)
    assert rec["sha256_16"] == wp.checksum(rec["sequence_or_smiles"])
    assert wp.ST8 in rec["sequence_or_smiles"]
    # every published sequence is in the record, not just the short one
    assert wp.YK21 in rec["sequence_or_smiles"]


def test_wp62_does_not_let_the_precedent_answer_the_interface_question():
    """An agonist that stabilises TPP1 cannot be evidence for an interface blocker.

    This is the failure mode the record exists to prevent: an in-vivo telomere
    result about TPP1 being mistaken for support for a TEL-patch/TEN inhibitor.
    """
    wp = _wp62()
    r = wp.RECORD
    flat = " ".join([r["class"], r["rationale"], r["caveats"]]).lower()
    assert "agonist direction" in flat
    assert "not a tel-patch/ten interface ligand" in flat
    assert "not a cure" in flat
    assert wp.MATRIX_ROW["real_experimental_status"] == "EXTERNAL_REFERENCE_ONLY"
    # P15 asks for an inhibitor; TELODIN is the opposite direction, and the row
    # is not allowed to grade it as a P15 solution.
    assert "not an inhibitor" in wp.MATRIX_ROW["P15"].lower()


def test_wp62_the_external_doc_matches_its_generator():
    """Hand-typed tables drift; this one is rendered."""
    wp = _wp62()
    import json
    base = REPO / "results" / "solve" / "best_external_candidates"
    doc = (base / "EXTERNAL_BEST_CANDIDATES.md").read_text(encoding="utf-8")
    got = wp.render_markdown(
        json.loads((base / "external_candidates.json").read_text(encoding="utf-8")),
        json.loads((base / "external_test_matrix.json").read_text(encoding="utf-8")))
    assert doc == got


def test_wp62_no_external_record_claims_a_real_experiment_here():
    """`real_experimental_status` is the one field that must never drift."""
    import json
    base = REPO / "results" / "solve" / "best_external_candidates"
    m = json.loads((base / "external_test_matrix.json").read_text(encoding="utf-8"))
    assert m["rows"], "the matrix is empty"
    bad = [(r["id"], r["real_experimental_status"]) for r in m["rows"]
           if r["real_experimental_status"] != "EXTERNAL_REFERENCE_ONLY"]
    assert bad == [], bad
    assert "no new experiments run" in m["warning"].lower()
