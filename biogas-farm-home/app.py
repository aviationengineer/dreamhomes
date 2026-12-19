"""Biogas Farm Home — Self-Powered Farmstead. Original illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
VIDEO = "https://youtube.com/shorts/jwYj_US31rk"
st.set_page_config(page_title="Biogas Farm Home — Self-Powered Farmstead", page_icon="🐄", layout="wide")

ZONES = [
    ("Home", "farmhouse", "Farmhouse — Powered by the Farm",
     "The one inferred piece: a family farmhouse on the farmstead, running on electricity and "
     "recovered heat from the farm's own biogas digester. The video shows the energy system, "
     "not a house — this home is our clearly-labelled adaptation of it.",
     "Inferred: farmhouse form/layout · Confirmed: electricity + heat outputs"),
    ("Farm", "dairy_barn", "Dairy Barn — 300 Cows, 15 Tonnes a Day",
     "The video's starting point: one cow makes about 50 kg of manure a day, so a 300-cow farm "
     "deals with around 15 tonnes daily. At that scale manual shovelling is impossible — the "
     "whole system exists because the waste stream never stops.",
     "Confirmed: ~50 kg/cow/day, 300 cows, ~15 tonnes/day"),
    ("System", "scrapers", "Automated Scrapers",
     "A cable/winch-driven steel blade continuously pushes manure down the barn alley into a "
     "collection channel — replacing the tractor scraper shown as the earlier step. The barn "
     "cleans itself, all day, every day.",
     "Confirmed: automated cable-driven scraper blade + channel"),
    ("System", "pit_pump", "Collection Pit, Pump & Storage Tank",
     "From the channel, a pump moves manure to a large outdoor storage tank. Inside, sand "
     "settles at the bottom and a hard crust forms on top; an agitator breaks the crust — "
     "releasing the foul-smelling gas that hints at the energy trapped inside.",
     "Confirmed: pit, pump, tank, sand settling, crust, agitator"),
    ("Energy", "digester", "Sealed Anaerobic Digester",
     "The clever step: manure goes into a sealed digester dome. With no oxygen inside, bacteria "
     "break it down and produce biogas — about 60% methane. Waste becomes fuel, and the smell "
     "problem becomes an energy supply.",
     "Confirmed: sealed digester, anaerobic bacteria, ~60% methane biogas"),
    ("Energy", "generator", "Engine-Generator — Electricity & Heat",
     "The biogas fuels an engine-generator set. Electricity powers the farm — and, at the "
     "video's 300-cow scale, the surrounding town — while engine heat is recovered for hot "
     "water and heating instead of being thrown away.",
     "Confirmed: engine-generator, electricity + reused heat"),
    ("Loop", "digestate", "Digestate — Low-Smell Fertilizer",
     "What is left after digestion — digestate — has far less odour than raw manure and is "
     "spread on the fields as fertilizer, growing the corn that feeds the cows. The loop "
     "closes: feed → cows → manure → gas → power → fertilizer → feed.",
     "Confirmed: digestate fertilizer, corn grown for feed, daily cycle"),
    ("Site", "site_plan", "Site Plan — The Closed Loop",
     "Our inferred arrangement of the confirmed chain on one farmstead: barn, pit and pump, "
     "digester dome, generator, farmhouse and fields, with setbacks so the house sits upwind "
     "of the working yard. The video shows the chain; the layout is ours.",
     "Confirmed: system chain · Inferred: site layout + farmhouse position"),
]

COSTS = [
    ("Farmhouse (inferred adaptation, Alberta winter spec)", 450000, 750000),
    ("Dairy barn, 300-cow scale (structure, stalls, ventilation)", 600000, 1100000),
    ("Automated scraper system + collection channel", 60000, 130000),
    ("Manure pit, pump, storage tank + agitator", 120000, 260000),
    ("Sealed anaerobic digester (insulated/heated for Alberta)", 350000, 700000),
    ("Biogas engine-generator (CHP) + grid interconnection", 250000, 500000),
    ("Digestate storage + spreading equipment", 80000, 180000),
    ("Site work, fencing, fields, servicing", 90000, 200000),
    ("Permits, design, engineering, environmental approvals (Alberta)", 50000, 120000),
]

if "zone" not in st.session_state:
    st.session_state.zone = 0

st.title("🐄 Biogas Farm Home — Self-Powered Farmstead")
st.markdown(f"**Video reference:** [{VIDEO}]({VIDEO}) — “Why Farmers Never Throw Away Cow Poop?” "
            "This page documents the system **as shown in the video**; the farmhouse is a "
            "clearly-labelled *inferred* adaptation, since the video shows an energy system, "
            "not a house.")
st.caption("Original illustrations only — no video frames. Costs are CAD estimates for Alberta 2026, "
           "not quotes and not construction drawings.")

with st.sidebar:
    st.header("Follow the loop")
    st.markdown(f"[▶ Watch the reference Short]({VIDEO})")
    names = [z[2] for z in ZONES]
    pick = st.selectbox("Go to a zone", names, index=st.session_state.zone)
    if names.index(pick) != st.session_state.zone:
        st.session_state.zone = names.index(pick)
        st.rerun()
    c1, c2 = st.columns(2)
    if c1.button("⬅ Previous", disabled=st.session_state.zone == 0):
        st.session_state.zone -= 1; st.rerun()
    if c2.button("Next ➡", disabled=st.session_state.zone == len(ZONES) - 1):
        st.session_state.zone += 1; st.rerun()
    st.write(f"Zone {st.session_state.zone + 1} of {len(ZONES)}")

area, key, title, desc, highlights = ZONES[st.session_state.zone]
st.subheader(f"{title} · {area}")
left, right = st.columns([3, 2])
with left:
    img = ASSETS / f"{key}.svg"
    if img.exists():
        st.image(str(img), use_container_width=True)
    st.write(desc)
    st.caption(highlights)
with right:
    st.markdown("**Site plan — the closed loop**")
    plan = ASSETS / "site_plan.svg"
    if plan.exists():
        st.image(str(plan), use_container_width=True)

st.divider()
st.header("The system, as shown in the video")
st.markdown("""
**Confirmed from the video**
- **The problem:** ~**50 kg of manure per cow per day**; **300 cows ≈ 15 tonnes a day**.
- **Automated scrapers:** cable/winch-driven steel blade pushes manure down the barn alley
  into a **collection channel**.
- **Pit + pump + tank:** pumped to a large storage tank; **sand settles**, a **crust forms**,
  an **agitator** breaks it.
- **Sealed anaerobic digester:** no oxygen; bacteria produce **biogas, about 60% methane**.
- **Engine-generator:** biogas makes **electricity** (farm + surrounding town at this scale)
  and **reused heat**.
- **Digestate:** low-odour leftover spread as **fertilizer**, growing **corn to feed the cows**
  — the cycle repeats every day.

**Inferred (not shown — clearly labelled)**
- **The farmhouse** itself and the **site layout** are this project's adaptation.
- Energy sizing at 300 cows is **commercial scale** (order of 100+ kW electric, estimate);
  a home-scale version needs far fewer animals or a shared plant.
- Alberta winter adaptations: insulated/heated digester and lines, odour setbacks,
  digestate storage for frozen months, grid interconnection for surplus.
""")
if (ASSETS / "site_plan.svg").exists():
    st.image(str(ASSETS / "site_plan.svg"), use_container_width=True)

st.divider()
st.header("Why it is sustainable")
st.markdown("""
- **Waste becomes fuel:** methane that would escape from open manure storage is captured and
  burned for power — energy and emissions win in the same step.
- **Nothing leaves the loop:** digestate returns nutrients to the fields; the fields grow the
  feed; the cows make the manure. Fertilizer is made on site, not trucked in.
- **Heat is not wasted:** combined heat and power means the engine warms the house and water
  while it generates.
- **Alberta reality check:** digestion slows in the cold, so insulation, heating and winter
  digestate storage are budgeted — and a 300-cow plant is a business, not a backyard project.
""")

st.divider()
st.header("Cost estimate (CAD, Alberta 2026 — estimates, not quotes)")
rows = [{"Item": n, "Low ($)": lo, "High ($)": hi} for n, lo, hi in COSTS]
sub_lo, sub_hi = sum(c[1] for c in COSTS), sum(c[2] for c in COSTS)
rows.append({"Item": "Subtotal", "Low ($)": sub_lo, "High ($)": sub_hi})
rows.append({"Item": "Contingency 15%", "Low ($)": round(sub_lo * 0.15), "High ($)": round(sub_hi * 0.15)})
rows.append({"Item": "TOTAL farmstead (excl. land + livestock)", "Low ($)": round(sub_lo * 1.15), "High ($)": round(sub_hi * 1.15)})
st.table(rows)
st.write(f"**Total: roughly ${round(sub_lo*1.15):,} – ${round(sub_hi*1.15):,} CAD excluding land and "
         "livestock** — because the video's 300-cow system is commercial scale. The dream-home "
         "lesson scales down: even a small digester turns a waste problem into cooking gas, "
         "heat and fertilizer.")

with st.expander("Design brief"):
    brief = Path(__file__).parent / "DESIGN_BRIEF.md"
    st.markdown(brief.read_text() if brief.exists() else "See DESIGN_BRIEF.md in the repo.")
