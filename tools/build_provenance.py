"""Build data/extraction_provenance.csv.

Counts come from outputs/01_data/*_as_analysed.csv (what the models used),
so the table cannot drift from the analysis. Source locations and
derivations come from the 1 Dec 2026 verification of every cell against
the trial reports (project doc claude/data-verification-2026-12-01.md);
OTEMACS and G-MEMBRANE were added on 2 Dec 2026 (claude/new-trials-2026-12-02.md),
with source locations given at section level.
"""
import sys
import pandas as pd

OUT_DIR = sys.argv[1]          # outputs/ folder of the run
DEST = sys.argv[2]             # destination CSV

DOI = {
    "Bambini Manzato et al. 2025": "10.1007/s00234-025-03632-y",
    "Debs et al. 2024": "10.1016/j.jocn.2024.110783",
    "EMBOLISE (Davies et al. 2024)": "10.1056/NEJMoa2313472",
    "EMMA-CAN (Shankar et al. 2026)": "10.1001/jama.2026.4910",
    "EMPROTECT (Shotar et al. 2025)": "10.1001/jama.2025.7583",
    "Lam et al. 2023": "10.25259/SNI_208_2023",
    "MAGIC-MT (Liu et al. 2024)": "10.1056/NEJMoa2401201",
    "MEMBRANE (Kellner et al. 2026)": "10.1001/jamaneurol.2026.1542",
    "Ng et al. 2020": "10.1136/neurintsurg-2019-015421",
    "STEM (Fiorella et al. 2024)": "10.1056/NEJMoa2409845",
    "Tavakkoli et al. 2025 (Preprint)": "10.1101/2025.04.28.25323504",
    "OTEMACS (Ng et al. 2026)": "10.1016/S1474-4422(26)00360-1",
    "G-MEMBRANE (Goelz et al. 2026)": "10.1038/s41598-026-57303-w",
}

# (outcome, trial) -> (location in trial report, derivation or note)
SRC = {
    ("recur", "Bambini Manzato et al. 2025"): ("Table 2, footnote 2", "Evaluable haematomas (unit of randomisation was the haematoma); recurrence defined as symptomatic enlargement needing another operation."),
    ("recur", "Debs et al. 2024"): ("Table 1", "Symptomatic recurrence requiring repeat neurosurgical intervention."),
    ("recur", "EMBOLISE (Davies et al. 2024)"): ("Table 2 (observed data only)", "Primary end point: recurrence or progression leading to repeat surgery, CEC-adjudicated. Available cases; the imputed ITT counts (8/197 vs 23/203) were not used."),
    ("recur", "EMMA-CAN (Shankar et al. 2026)"): ("Table 2", "Symptomatic recurrence with CT confirmation, centrally adjudicated."),
    ("recur", "EMPROTECT (Shotar et al. 2025)"): ("Table 2", "Six-month composite primary end point; available cases."),
    ("recur", "Lam et al. 2023"): ("Table 4", "Symptomatic recurrence requiring repeat surgical evacuation."),
    ("recur", "MAGIC-MT (Liu et al. 2024)"): ("Table 2", "Primary outcome: symptomatic recurrence or progression within 90 days."),
    ("recur", "MEMBRANE (Kellner et al. 2026)"): ("Results (ITT, observed)", "Residual or re-accumulated cSDH >10 mm (core laboratory) or reoperation at 6 months; available cases."),
    ("recur", "Ng et al. 2020"): ("Table 3; Results", "Radiologically persistent collection with attributable symptoms."),
    ("recur", "STEM (Fiorella et al. 2024)"): ("Table 3", "Haematoma-related components of the mutually exclusive composite: residual/recurrent cSDH >10 mm (4 vs 4) plus reoperation or surgical rescue (12 vs 39). Stroke, myocardial infarction and neurological death not counted."),
    ("recur", "Tavakkoli et al. 2025 (Preprint)"): ("Table 2", "Recurrent symptoms attributable to the haematoma; counts identical at 3 and 6 months."),
    ("recur", "OTEMACS (Ng et al. 2026)"): ("Abstract; Results (primary efficacy outcome)", "Primary composite at 90 days: reoperation or surgical rescue, residual cSDH thickness >10 mm, or death. Modified intention-to-treat population (214 of 247 randomised)."),
    ("recur", "G-MEMBRANE (Goelz et al. 2026)"): ("Results (primary endpoint)", "CT recurrence of at least the same volume (+/-10%), recurrence with midline shift >=5 mm, or recurrence requiring surgery within 3 months; 64 of 93 randomised analysed."),

    ("reop", "Bambini Manzato et al. 2025"): ("Methods; Table 2", "Recurrence required another surgical procedure by definition, so recurrences equal reoperations."),
    ("reop", "Debs et al. 2024"): ("Table 1", "Repeat surgery."),
    ("reop", "EMBOLISE (Davies et al. 2024)"): ("Table 2 (observed data only)", "Primary end point is repeat surgery for recurrence or progression within 90 days."),
    ("reop", "EMMA-CAN (Shankar et al. 2026)"): ("eTable 10", "Repeat surgery with or without embolisation; four further control patients declined indicated surgery and are not counted."),
    ("reop", "EMPROTECT (Shotar et al. 2025)"): ("Table 2", "Repeat surgery for homolateral recurrence."),
    ("reop", "Lam et al. 2023"): ("Table 4", "Repeat evacuation."),
    ("reop", "MAGIC-MT (Liu et al. 2024)"): ("Results; Table S7", "Repeat or rescue surgery within 90 days."),
    ("reop", "MEMBRANE (Kellner et al. 2026)"): ("Table 1", "DERIVED: not reported as counts. Kaplan-Meier 6-month estimates of at least one further surgery (3.8% vs 10.0%) applied to the denominators at risk."),
    ("reop", "Ng et al. 2020"): ("Table 3; Results", "Repeat surgery."),
    ("reop", "STEM (Fiorella et al. 2024)"): ("Table 3", "Reoperation or surgical rescue within 180 days."),
    ("reop", "OTEMACS (Ng et al. 2026)"): ("Abstract; Results", "Reoperation within 90 days; modified intention-to-treat population."),
    ("reop", "G-MEMBRANE (Goelz et al. 2026)"): ("Results (primary endpoint)", "Recurrence requiring surgery within 3 months."),

    ("mrs_0_2", "Debs et al. 2024"): ("Table 1", "mRS 0-2 at last follow-up (mean 39 days MMAE vs 205 days control), not at 90 days; all seven reoperated controls crossed over to MMAE."),
    ("mrs_0_2", "EMBOLISE (Davies et al. 2024)"): ("Table S9", "mRS 0-2 ('good') at 90 days."),
    ("mrs_0_2", "EMMA-CAN (Shankar et al. 2026)"): ("eTable 2", "mRS 0-2 at 90 days."),
    ("mrs_0_2", "MAGIC-MT (Liu et al. 2024)"): ("Table 2", "mRS 0-2 at 90 days."),
    ("mrs_0_2", "MEMBRANE (Kellner et al. 2026)"): ("eTable 15", "mRS 0-2 at 3 months, as-treated set (shift table)."),
    ("mrs_0_2", "OTEMACS (Ng et al. 2026)"): ("Results (secondary outcomes)", "mRS 0-2 at 90 days among patients with an assessed mRS (106 vs 96)."),

    ("mortality", "Bambini Manzato et al. 2025"): ("Table 2", "6.1% vs 11.6%."),
    ("mortality", "EMBOLISE (Davies et al. 2024)"): ("Table 3", "Death from any cause at 90 days."),
    ("mortality", "EMMA-CAN (Shankar et al. 2026)"): ("Table 3", "All-cause death."),
    ("mortality", "EMPROTECT (Shotar et al. 2025)"): ("Table 2", "All-cause death at 6 months; outcome missing for 12 patients."),
    ("mortality", "Lam et al. 2023"): ("Table 4", "No deaths in either arm (contributes to the binomial-normal model only)."),
    ("mortality", "MAGIC-MT (Liu et al. 2024)"): ("Table 3", "All-cause death at 90 days."),
    ("mortality", "MEMBRANE (Kellner et al. 2026)"): ("Results; eTable 11", "All-cause death at 6 months."),
    ("mortality", "Ng et al. 2020"): ("Table 3; Results", "All-cause death."),
    ("mortality", "STEM (Fiorella et al. 2024)"): ("Results", "All-cause death at 180 days."),
    ("mortality", "Tavakkoli et al. 2025 (Preprint)"): ("Table 2", "All-cause death, 0-3 months."),
    ("mortality", "OTEMACS (Ng et al. 2026)"): ("Abstract; Results (primary safety outcome)", "All-cause death at 90 days, reported for the modified intention-to-treat population."),

    ("sae", "EMBOLISE (Davies et al. 2024)"): ("Table S12", "All serious adverse events through the end of follow-up (180 days)."),
    ("sae", "EMMA-CAN (Shankar et al. 2026)"): ("Table 3", "All serious adverse events."),
    ("sae", "EMPROTECT (Shotar et al. 2025)"): ("Table 3", "All serious adverse events; safety denominators 171/171."),
    ("sae", "MAGIC-MT (Liu et al. 2024)"): ("Table 3; Table S7", "All serious adverse events; these include repeat or rescue surgery."),
    ("sae", "MEMBRANE (Kellner et al. 2026)"): ("Results; eTable 11", "All serious adverse events."),
    ("sae", "STEM (Fiorella et al. 2024)"): ("Tables S5-S6", "All serious adverse events, safety population."),

    ("complications", "Bambini Manzato et al. 2025"): ("Results (MMAE); Table 2 (control)", "MMAE: femoral pseudoaneurysm. Control: post-surgical seizures."),
    ("complications", "Debs et al. 2024"): ("Results", "No embolisation-related complications; control-arm surgical complications not reported."),
    ("complications", "EMBOLISE (Davies et al. 2024)"): ("Results; Table S12", "MMAE: two embolisation-related strokes and one intracranial artery dissection (patient overlap not reported). Control-arm patient-level total not reported."),
    ("complications", "EMMA-CAN (Shankar et al. 2026)"): ("eTable 9 (MMAE); eTable 8 (control)", "MMAE: groin haematoma. Control: serious events adjudicated as surgery-related (cranial infection, post-craniotomy seizure)."),
    ("complications", "EMPROTECT (Shotar et al. 2025)"): ("Results; Table 3", "MMAE: MCA occlusion during navigation, transient hemiparesis, transient aphasia. Control: subdural empyema."),
    ("complications", "Lam et al. 2023"): ("Table 4", "No complications in either arm."),
    ("complications", "MAGIC-MT (Liu et al. 2024)"): ("Table 3", "Embolisation-related (MMAE) and burr-hole surgery-related (control) complications."),
    ("complications", "MEMBRANE (Kellner et al. 2026)"): ("eTable 11", "Device- or procedure-related events in the endovascular categories; control arm not reported."),
    ("complications", "Ng et al. 2020"): ("Results", "MMAE: groin haematoma. Control: acute re-bleed on drain removal."),
    ("complications", "Tavakkoli et al. 2025 (Preprint)"): ("Table 2", "Control: subdural empyema. Urinary tract infections and one death attributed to cSDH care are outside the listed categories."),
    ("complications", "OTEMACS (Ng et al. 2026)"): ("Results; Table 3; Table S13", "Procedure- or embolisation-related serious adverse events adjudicated by the clinical events committee (both arms). Not pooled; also why OTEMACS is excluded from the all-cause SAE outcome."),
    ("complications", "G-MEMBRANE (Goelz et al. 2026)"): ("Analysis of secondary endpoints", "No complication attributed to embolisation or to burr-hole drainage."),
}

ORDER = ["recur", "reop", "mrs_0_2", "mortality", "sae", "complications"]
LABEL = {"recur": "Haematoma recurrence", "reop": "Reoperation or rescue surgery",
         "mrs_0_2": "Functional independence (mRS 0-2)", "mortality": "All-cause mortality",
         "sae": "Serious adverse events", "complications": "Procedure-related complications (descriptive only)"}

rows, missing = [], []
for oc in ORDER:
    d = pd.read_csv(f"{OUT_DIR}/01_data/{oc}_as_analysed.csv")
    for _, r in d.iterrows():
        key = (oc, r["author"])
        if key not in SRC:
            missing.append(key)
            continue
        loc, note = SRC[key]
        fmt = lambda v: "" if pd.isna(v) else str(int(v))
        rows.append({
            "outcome_sheet": oc, "outcome": LABEL[oc], "trial": r["author"],
            "events_MMAE": fmt(r["event.e"]), "n_MMAE": fmt(r["n.e"]),
            "events_SOC": fmt(r["event.c"]) if not pd.isna(r["event.c"]) else "NR",
            "n_SOC": fmt(r["n.c"]),
            "follow_up_months": "" if pd.isna(r["follow_up"]) else f"{r['follow_up']:g}",
            "source_in_trial_report": loc, "definition_or_derivation": note,
            "doi": DOI[r["author"]],
        })

extra = set(SRC) - {(oc, t) for oc in ORDER
                    for t in pd.read_csv(f"{OUT_DIR}/01_data/{oc}_as_analysed.csv")["author"]}
if missing or extra:
    raise SystemExit(f"provenance mismatch. missing={missing} extra={extra}")

pd.DataFrame(rows).to_csv(DEST, index=False)
print(f"wrote {len(rows)} rows to {DEST}")
