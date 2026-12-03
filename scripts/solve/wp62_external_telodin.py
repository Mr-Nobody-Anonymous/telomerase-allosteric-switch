#!/usr/bin/env python3
"""WP62 - add the TELODIN/FBW7 peptidomimetic to the external candidate matrix.

Why this record exists
----------------------
Every external candidate this programme had collected before WP62 shares one
property: it is aimed at *blocking* something - the hTR template (imetelstat), the
hTERT catalytic pocket (BIBR1532), or the TPP1 TEL-patch/TEN interface (the native
patch and the OB dominant-negative). None of them had been through an animal.

TELODIN has. It is an 8-mer (ST8) / 21-mer (YK21, TAT-fused) synthetic peptide
mimetic of the seventh beta-strand of the FBW7 WD40 propeller. It competitively
blocks stress-induced FBW7 binding to TPP1, which blocks TPP1 polyubiquitination
and degradation. Wang et al., *Cell Metabolism* 2020;32:860-877.e9 report that it
prevents telomere uncapping and shortening, expands the alveolar AEC2 stem-cell
population, and protects pulmonary respiratory function in mice exposed to
bleomycin or ionising radiation. Two 2026 papers extend it to hepatic fibrosis and
hair regeneration.

That makes it the single best in-vivo precedent in this programme's target space,
and it is still NOT a solution to P15, for a reason that has to be stated plainly:
it acts UPSTREAM of the interface and in the AGONIST direction. It stabilises TPP1
so that more TPP1 exists to recruit telomerase. A telomerase-recruitment
*inhibitor* - what P15 asks for - has to do the opposite. So TELODIN is a route and
material precedent, not a competitor to C6/C9 and not an answer to P15.

What this script does NOT do
---------------------------
It does not add TELODIN to the frozen candidate inventory, does not model it, and
does not claim any measurement. It records an external literature result with its
citation so the matrix is honest about what exists in the world. Nothing here was
made or measured in this repository.

The record is additive and idempotent: existing entries keep their bytes (and
therefore their checksums), and re-running the script changes nothing.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "results" / "solve" / "best_external_candidates"
CANDIDATES = OUT / "external_candidates.json"
MATRIX = OUT / "external_test_matrix.json"
DOC = OUT / "EXTERNAL_BEST_CANDIDATES.md"

CAND_ID = "EXT_TELODIN_FBW7_PEPTIDE"

#: The two sequences actually published. ST8 is the minimal active 8-mer; YK21 is
#: the TAT47-57 (YGRKKRRQRRR) fusion that was used to get the peptide into cells.
#: Retro-inverso (all-D) versions - DYK21 / DKY21 - are described in the 2020 paper
#: and the WO2019134574A1 filing; the chemistry, not just the sequence, is part of
#: the active product, which is why the caveat below says so.
ST8 = "SRNGTEET"
TAT = "YGRKKRRQRRR"
YK21 = TAT + "G" + ST8 + "K"

RECORD = {
    "id": CAND_ID,
    "gap_best_for": ["P15_in_vivo_precedent", "G4_material_precedent",
                     "P6_in_vivo_precedent"],
    "class": ("Peptidomimetic TPP1 stabiliser - FBW7 WD40 beta-strand-7 mimetic "
              "(TELODIN); blocks stress-induced TPP1 ubiquitination/degradation"),
    "modality": ("Synthetic peptide; cell-penetrating TAT47-57 fusion; "
                 "retro-inverso (all-D) versions reported"),
    "sequence_or_smiles": f"{ST8} (ST8, minimal 8-mer); {YK21} (YK21, TAT-fused 21-mer)",
    "provenance": [
        ("Wang L, Chen R, Li G, Wang Z, Liu J, Liang Y, Liu J-P. FBW7 mediates "
         "senescence and pulmonary fibrosis through telomere uncapping. "
         "Cell Metab 2020;32(5):860-877.e9. doi:10.1016/j.cmet.2020.10.004"),
        ("STAR Protoc 2021;2(3):100620 - TIF-assay screen that identified TELODIN; "
         "ST8 named as the 8-mer active truncation"),
        "WO2019134574A1 - peptide family, YK21/DYK21/DKY21/ST8 designations",
        ("2026 extensions: hepatic fibrosis (PMID 42873809); hair regeneration "
         "(PMID 42663085)"),
    ],
    "rationale": (
        "The only TPP1-directed modality in this programme's target space with "
        "published in-vivo activity, and therefore the material/QC bar a "
        "TPP1-directed peptide is actually held to. It acts UPSTREAM of the "
        "TEL-patch/TEN interface and in the AGONIST direction (it stabilises TPP1, "
        "increasing telomerase recruitment), so it informs P15/G4 without "
        "answering the interface question."),
    "caveats": (
        "NOT a TEL-patch/TEN interface ligand and NOT a test of the interface "
        "hypothesis in this repository. Mechanism is TPP1 stabilisation, not "
        "interface blockade; direction is pro-recruitment, i.e. opposite to the "
        "anti-telomerase goal of P15. In-vivo evidence is mouse and preclinical; "
        "there is no oncology indication and it is not a cure. The sequence alone "
        "is not the active product (TAT fusion and/or retro-inverso chemistry is "
        "part of it). Not in this repo's frozen inventory; never made or measured "
        "here."),
    "status": "EXTERNAL_PRECLINICAL_INVIVO_PRECEDENT",
}

MATRIX_ROW = {
    "id": CAND_ID,
    "class": RECORD["class"],
    "status": RECORD["status"],
    "P6": ("EXTERNAL_INVIVO_REFERENCE (TPP1 protein is stabilised in vivo; does "
           "not measure TEL-patch geometry and cannot)"),
    "P12": ("NOT_APPLICABLE/NOT_TESTED (no direct TEL-patch binding measurement; "
            "peptide acts via FBW7, not at the interface)"),
    "P11": ("EXTERNAL_INVIVO_PRECEDENT (functional TPP1 stabilisation and "
            "recruitment in mice - the AGONIST direction)"),
    "P13": "NOT_APPLICABLE/NOT_TESTED (no processivity/two-chase readout)",
    "P15": ("EXTERNAL_PRECLINICAL_INVIVO_PRECEDENT - mouse pulmonary fibrosis and "
            "hair regeneration via TPP1 stabilisation; pro-recruitment, not an "
            "inhibitor; not anti-cancer; not a cure"),
    "G1": "NOT_APPLICABLE/NOT_TESTED",
    "G2": "NOT_APPLICABLE/NOT_TESTED",
    "G4": ("MATERIAL_PRECEDENT (synthesised at 95% purity, dosed in vivo - the "
           "reachable QC bar for any TPP1-directed peptide here)"),
    "G5": "NOT_APPLICABLE/NOT_TESTED",
    "real_experimental_status": "EXTERNAL_REFERENCE_ONLY",
}


def checksum(text: str) -> str:
    """The convention already used by every other record in this file."""
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def add_candidate(doc: dict) -> tuple[dict, bool]:
    """Insert the record if absent. Returns (doc, changed)."""
    doc = json.loads(json.dumps(doc))          # deep copy, JSON-safe
    for c in doc["candidates"]:
        if c["id"] == CAND_ID:
            return doc, False
    rec = dict(RECORD)
    rec["sha256_16"] = checksum(RECORD["sequence_or_smiles"])
    doc["candidates"].append(rec)
    return doc, True


def add_row(doc: dict) -> tuple[dict, bool]:
    doc = json.loads(json.dumps(doc))
    for r in doc["rows"]:
        if r["id"] == CAND_ID:
            return doc, False
    doc["rows"].append(dict(MATRIX_ROW))
    return doc, True


def render_markdown(cand: dict, matrix: dict) -> str:
    """Generated from the JSON, so the two cannot drift apart."""
    L = []
    L.append("# Best External Candidates/References by Gap (deep-search addendum)")
    L.append("")
    L.append("> **Boundary:** " + cand["warning"])
    L.append("")
    L.append("## Candidates")
    L.append("")
    for c in cand["candidates"]:
        L.append(f"### {c['id']}")
        L.append(f"- **Best for:** {', '.join(c['gap_best_for'])}")
        L.append(f"- **Class/modality:** {c['class']} / {c['modality']}")
        L.append(f"- **Sequence/SMILES/ref:** `{c['sequence_or_smiles']}`")
        prov = c["provenance"]
        if isinstance(prov, list):
            L.append("- **Provenance:**")
            for p in prov:
                L.append(f"  - {p}")
        else:
            L.append(f"- **Provenance:** {prov}")
        L.append(f"- **Rationale:** {c['rationale']}")
        L.append(f"- **Caveats:** {c['caveats']}")
        L.append(f"- **Status:** {c['status']}")
        L.append(f"- **`sha256_16`:** `{c['sha256_16']}` "
                 f"(of the sequence/reference string)")
        L.append("")
    L.append("## Per-gap assessment matrix")
    L.append("")
    L.append("| id | P6 | P11 | P12 | P13 | P15 | G1 | G2 | G4 | G5 |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    gaps = ["P6", "P11", "P12", "P13", "P15", "G1", "G2", "G4", "G5"]
    for r in matrix["rows"]:
        cells = [r["id"]] + [str(r.get(g, "-")).replace("|", "/") for g in gaps]
        L.append("| " + " | ".join(cells) + " |")
    L.append("")
    L.append(f"_Rows: {len(matrix['rows'])}. Every "
             "`real_experimental_status` in this file is "
             "`EXTERNAL_REFERENCE_ONLY`: no experiment in this table was run by "
             "this repository._")
    L.append("")
    return "\n".join(L)


def main() -> int:
    cand = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    matrix = json.loads(MATRIX.read_text(encoding="utf-8"))

    cand, c1 = add_candidate(cand)
    matrix, c2 = add_row(matrix)

    CANDIDATES.write_text(json.dumps(cand, indent=1) + "\n", encoding="utf-8")
    MATRIX.write_text(json.dumps(matrix, indent=1) + "\n", encoding="utf-8")
    DOC.write_text(render_markdown(cand, matrix), encoding="utf-8")

    print(f"  candidate added: {c1}   matrix row added: {c2}")
    print(f"  candidates now: {len(cand['candidates'])}")
    print(f"  rows now:       {len(matrix['rows'])}")
    print(f"  sha256_16:      {checksum(RECORD['sequence_or_smiles'])}")
    print(f"  wrote {DOC.relative_to(REPO)}")
    return 0


def _self_test() -> int:
    checks = []

    def chk(name, ok):
        checks.append((name, bool(ok)))

    # --- the two published sequences are the published ones
    chk("ST8 is 8 residues", len(ST8) == 8)
    chk("ST8 is SRNGTEET", ST8 == "SRNGTEET")
    chk("TAT47-57 is YGRKKRRQRRR", TAT == "YGRKKRRQRRR")
    chk("YK21 is 21 residues", len(YK21) == 21)
    chk("YK21 starts with the TAT tag", YK21.startswith(TAT))
    chk("YK21 ends with the ST8 core and the C-terminal K",
        YK21.endswith(ST8 + "K"))

    # --- the record is honest about what it is and is not
    flat = " ".join(str(RECORD[k]) for k in
                    ("class", "rationale", "caveats", "modality")).lower()
    chk("the record says NOT an interface ligand",
        "not a tel-patch/ten interface ligand" in flat)
    chk("the record says agonist, opposite to P15", "agonist direction" in flat)
    chk("the record says not a cure", "not a cure" in flat)
    chk("the record says mouse/preclinical", "preclinical" in flat)
    chk("the record says never made here", "never made or measured here" in flat)
    chk("no affinity/Kd/IC50 is claimed for it",
        not any(t in flat for t in (" kd ", "ic50", "ic₅₀", "kd of")))
    chk("status is a precedent, not a validation",
        RECORD["status"] == "EXTERNAL_PRECLINICAL_INVIVO_PRECEDENT")
    chk("matrix row is reference-only",
        MATRIX_ROW["real_experimental_status"] == "EXTERNAL_REFERENCE_ONLY")

    # --- additive + idempotent, and the other records keep their bytes
    live = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    before = {c["id"]: c["sha256_16"] for c in live["candidates"]}
    once, _ = add_candidate(live)
    twice, changed2 = add_candidate(once)
    chk("adding is idempotent", (not changed2) and once == twice)
    for cid, h in before.items():
        got = next(c["sha256_16"] for c in once["candidates"] if c["id"] == cid)
        chk(f"{cid} checksum unchanged", got == h)

    # --- every checksum in the file actually matches its record
    for c in once["candidates"]:
        chk(f"{c['id']} sha256_16 verifies",
            c["sha256_16"] == checksum(c["sequence_or_smiles"]))

    # --- the matrix row covers every gap column the renderer emits
    for g in ("P6", "P11", "P12", "P13", "P15", "G1", "G2", "G4", "G5"):
        chk(f"matrix row has {g}", g in MATRIX_ROW)

    # --- the doc is generated, not hand-typed
    doc = DOC.read_text(encoding="utf-8")
    chk("the doc is what the renderer produces",
        doc == render_markdown(json.loads(CANDIDATES.read_text(encoding="utf-8")),
                               json.loads(MATRIX.read_text(encoding="utf-8"))))
    chk("the doc carries the reference-only footer",
        "EXTERNAL_REFERENCE_ONLY" in doc)
    chk("the doc lists the new candidate", CAND_ID in doc)

    bad = [n for n, ok in checks if not ok]
    print(f"WP62 self-test: {len(checks) - len(bad)} passed, {len(bad)} failed")
    for n in bad:
        print(f"  FAILED: {n}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(_self_test() if "--self-test" in sys.argv else main())
