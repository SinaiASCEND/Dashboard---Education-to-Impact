"""One-off (2026-12-11): G2.2 KPI targets and baselines made specific at reviewers' request
(Mizuki Wada's "Updated KPIs" email and the Dec 11 planning-meeting minutes). K1 keeps the Apr 2, 2027
EEC date set on Dec 6. Also moves the open Assessment seat to Chronic Care (Dec 11 decision).
Run from the repo root: python3 tools/kpi_revisions_g22_dec11.py"""
import json, re

NOTE = "Targets and baselines made specific Dec 11, 2026 at reviewers' request (charter KPI table)."
REV = {
 "G2.2-K1": dict(
   text="Every Tier 1 and Tier 2 gap on the confirmed register (8 gaps) receives a documented EEC decision (Address, Defer or Monitor) at the Apr 2, 2027 EEC meeting, after the March PCCS, CCS and CIS meetings; each Address decision comes with its plan. Monitor gaps are held for the G3.1 process. Evidence: EEC minutes.",
   base="0 of 8 Tier 1 and Tier 2 gaps decided (Nov 2026, gap register).",
   due="2027-04-02",
   doneBy="Apr 2, 2027 (all 8 Tier 1 and Tier 2 gaps)"),
 "G2.2-K2": dict(
   text="The master curriculum map fields gap review needs (the five societal problems, the Phase 2 assessment, keyword and RCE fields, AOC subdomains) are complete on at least 80% of sessions in all three phases by Mar 18, 2027, and PCCS, CCS and CIS use the map in their March reviews; a yearly upkeep routine (who updates which fields) is approved by May 2027. Evidence: the curriculum map.",
   base="Societal Problem field on 15% of sessions, Phase 1 only; Phase 2 0% (Nov 2026, AY 2026–27 curriculum map).",
   due="2027-05-31",
   doneBy="Mar 18, 2027 (fields ≥80% complete); May 31, 2027 (upkeep routine approved)"),
 "G2.2-K3": dict(
   text="The Annual Curriculum Gap Report is presented to the EEC by May 7, 2027, with its sections shared with PCCS, CCS and CIS first. It draws on student surveys, assessment outcomes, AAMC SCOPE, the curriculum map and the LCME Standard 7 coverage check.",
   base="No annual report; one-time AY 2025–26 Strategic Curriculum Gap Analysis.",
   due="2027-05-31",
   doneBy="May 31, 2027 (EEC May 7)"),
 "G2.2-K4": dict(
   text="At least 50% of the gaps the EEC designates Address are closed by their approved target terms (changes inside existing sessions in AY 2027–28; new sessions or clerkship experiences in AY 2028–29). Year 1 sets the baseline: the Address gaps, each with owner, plan and target term, at the July 2027 EEC meeting; closure is tracked in the Annual Curriculum Gap Report.",
   base="No Address gaps yet; baseline set at the July 2027 EEC meeting.",
   due="2027-07-31",
   horizon="Year 1",
   doneBy="Jul 31, 2027 (baseline at the July EEC); ≥50% closed by target term (AY 2027–28 and AY 2028–29)"),
}

p = "index.html"; s = open(p, encoding="utf-8").read()
for kid, upd in REV.items():
    m = re.search(r'\{"id": "' + re.escape(kid) + r'", [^{}]*\}', s)
    rec = json.loads(m.group(0))
    rec.update(upd)
    if NOTE not in rec.get("issue", ""):
        rec["issue"] = (rec.get("issue", "").rstrip() + " " + NOTE).strip()
    s = s[:m.start()] + json.dumps(rec, ensure_ascii=False) + s[m.end():]
# show the baseline in the KPI panel
old = '${dl([["Done by",esc(k.doneBy||fmt(k.due))],'
if old in s:
    assert s.count(old) == 1
    s = s.replace(old, '${dl([...(k.base?[["Baseline",esc(k.base)]]:[]),["Done by",esc(k.doneBy||fmt(k.due))],')
open(p, "w", encoding="utf-8").write(s)

# charter page
p = "docs/g22-charter.html"; c = open(p, encoding="utf-8").read()
def rep(old, new):
    global c
    if new in c: return
    assert c.count(old) == 1, old[:80]
    c = c.replace(old, new)
rep("<p>KPI IDs are unchanged; names, wording and due dates are proposed for the Change Log (Nov 13).</p>",
    "<p>KPI IDs are unchanged; names, wording and due dates are proposed for the Change Log (Nov 13). Targets and baselines made specific Dec 11, 2026.</p>")
rep("<th>Baseline, Oct 2026</th>", "<th>Baseline (value · as of · source)</th>")
rows = {
 "G2.2-K1": ("Gap Decisions: every Tier 1 and Tier 2 gap on the confirmed register (8 gaps) receives a documented EEC decision; the Monitor gaps are held for the G3.1 process (EEC minutes)",
             "0 of 8 Tier 1 and Tier 2 gaps decided · Nov 2026 · gap register",
             "All 8 Tier 1 and Tier 2 gaps decided at the Apr 2 EEC meeting, each Address decision with its plan", "Apr 2, 2027"),
 "G2.2-K2": ("Curriculum Map as the Evidence Base: the fields gap review needs, used by PCCS, CCS and CIS, with a yearly upkeep routine (curriculum map)",
             "Societal Problem field on 15% of sessions, Phase 1 only; Phase 2 0% · Nov 2026 · AY 2026–27 curriculum map",
             "Master map fields complete on ≥80% of sessions in all three phases by Mar 18, 2027; used in the March reviews; yearly upkeep routine approved by May 2027", "May 31, 2027"),
 "G2.2-K3": ("Annual Curriculum Gap Report to the EEC, with sections shared with PCCS, CCS and CIS",
             "No annual report; one-time AY 2025–26 Strategic Curriculum Gap Analysis",
             "Report presented to the EEC by May 7, 2027, with sections shared with PCCS, CCS and CIS", "May 31, 2027"),
 "G2.2-K4": ("Address Gaps Closed: Address gaps closed by their approved target terms",
             "No Address gaps yet; baseline set at the July 2027 EEC meeting",
             "≥50% of Address gaps closed by their approved target term (AY 2027–28 for changes inside existing sessions, AY 2028–29 for new sessions or clerkship experiences); Year 1: baseline of Address gaps set at the July 2027 EEC", "Jul 31, 2027 (baseline)"),
}
for kid, (ind, base, tgt, due) in rows.items():
    m = re.search(r'<tr><td class="key">' + re.escape(kid) + r'</td>.*?</tr>', c)
    new = f'<tr><td class="key">{kid}</td><td>{ind}</td><td>{base}</td><td>{tgt}</td><td>{due}</td></tr>'
    c = c[:m.start()] + new + c[m.end():]
# members: the Assessment seat becomes Chronic Care (Dec 11)
rep("Five members have joined. Two seats remain to be filled: an Assessment and Evaluation Subcommittee member and the Nutrition Content Area Director (named by December 2026).",
    "Five members have joined. The Nutrition seat remains open. The seat first planned for an Assessment and Evaluation Subcommittee member goes to Chronic Care (Dec 11, 2026): Kathryn Scharbach is invited from the January meeting.")
rep('<tr><td class="key">Assessment and Evaluation Subcommittee member (to be named)</td><td>Member</td><td>Assessment-outcome data for the Annual Curriculum Gap Report; leads the action-plan proposals before they go to the EEC</td></tr>',
    '<tr><td class="key">Kathryn Scharbach (invited, from the January meeting)</td><td>Member, Chronic Care</td><td>Continuity and transitions of care</td></tr>')
rep("<li>The co-leads name the Assessment and Evaluation Subcommittee member.</li>",
    "<li>Chronic Care takes the seat first planned for an Assessment and Evaluation Subcommittee member (Dec 11, 2026); Kathryn Scharbach is invited from the January meeting.</li>")
# Appendix H: Dec 11 KPI entry
rep('<section><div class="section-head"><h2>Appendix H. Pending actions</h2></div><div class="panel"><ol>',
    '<section><div class="section-head"><h2>Appendix H. Pending actions</h2></div><div class="panel"><ol><li>G2.2-K1 to K4: targets and baselines made specific at reviewers&#x27; request, Dec 11, 2026 (K1: 8 Tier 1 and Tier 2 gaps, baseline 0 of 8; K2: map fields ≥80% complete in all three phases by Mar 18, 2027, upkeep routine by May 2027; K3 unchanged in substance; K4: ≥50% of Address gaps closed by target term, Year 1 baseline at the July 2027 EEC). Goes to the Change Log with the charter.</li>')
open(p, "w", encoding="utf-8").write(c)
print("done")
