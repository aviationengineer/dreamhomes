"""Sustainable Living — Container Family Compound. Original illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
VIDEO = "https://youtube.com/shorts/O5_U7C-6gHI"
st.set_page_config(page_title="Sustainable Living — Container Family Compound", page_icon="♻️", layout="wide")

ZONES = [
    ("Wing", "my_house", "My House — Container Wing",
     "Labelled 'MY HOUSE' in the video. One private wing for the owner generation: wood-clad shipping "
     "containers under a dark roof with solar panels, connected to the shared centre so privacy and "
     "togetherness are both one short walk away.",
     "Confirmed: label, wood cladding, solar roof · Inferred: interior layout"),
    ("Wing", "parents_house", "Parents House — Container Wing",
     "Labelled 'PARENTS HOUSE' in the video. A self-contained wing for parents — own bedroom, bath and "
     "sitting space (inferred fit-out), sharing meals and gatherings in the central hub.",
     "Confirmed: label + wing form · Inferred: fit-out"),
    ("Wing", "grandparents_house", "Grandparents House — Container Wing",
     "Labelled 'GRANDPARENTS HOUSE' in the video. Ground-level living suits ageing in place: step-free "
     "entry, wide doors and a walk-in shower are sensible inferred adaptations, with family support "
     "in the same compound rather than across town.",
     "Confirmed: label + wing form · Inferred: accessibility fit-out"),
    ("Wing", "children_house", "Children House — Container Wing",
     "Labelled 'CHILDREN HOUSE' in the video. Bedrooms and study space for children (inferred), opening "
     "toward lawns and garden beds between the wings — play space inside the fenced lot.",
     "Confirmed: label + wing form · Inferred: fit-out"),
    ("Centre", "central_hub", "Central Hub — Shared Centre",
     "The four wings radiate from a central hub building with a dark pitched/pyramid roof, as shown. "
     "Its function is not labelled in the video; the sensible reading is the shared heart of the home — "
     "kitchen, dining and living room where all four generations meet.",
     "Confirmed: hub building + dark pitched roof · Inferred: shared kitchen/living"),
    ("Site", "courtyard_parking", "Courtyard, Parking Court & Gate",
     "Finished frames show a fenced rectangular lot with a paved central parking court (3 cars) and a "
     "gate to the road. One frame shows the site under construction — dirt/gravel, wings going up — "
     "so the video documents build through to completion.",
     "Confirmed: fence, paved court, 3 cars, gate, construction frame"),
    ("Site", "gardens", "Gardens, Lawns & Forest Edge",
     "Green lawns and garden beds fill the spaces between wings, inside a forest setting of tall "
     "evergreens. Multigenerational labour plus shared beds make food growing part of daily life, "
     "not a weekend project.",
     "Confirmed: lawns, garden beds, evergreen forest"),
    ("Energy", "solar_energy", "Solar & Energy",
     "Solar panels sit on the dark roof of every wing in the video. Inferred completion: a shared "
     "battery/inverter in the hub, rainwater collection from the large roof area, and heavy insulation "
     "so steel containers stay warm through an Alberta winter.",
     "Confirmed: rooftop solar on wings · Inferred: battery, rainwater, insulation spec"),
]

COSTS = [
    ("Used 40 ft containers, delivered (8–12 units, inferred count)", 32000, 72000),
    ("Site work, foundations/piers, servicing (septic/well or hookups)", 60000, 130000),
    ("Container modification: cutting, welding, reinforcement, windows/doors", 70000, 140000),
    ("Insulation + interior fit-out, 4 wings (Alberta winter spec)", 160000, 300000),
    ("Central hub building (shared kitchen/living)", 90000, 180000),
    ("Wood cladding + dark metal roofs, all wings + hub", 55000, 105000),
    ("Solar array + battery/inverter (shared)", 35000, 75000),
    ("Rainwater, plumbing, electrical, heating (heat pumps)", 60000, 120000),
    ("Parking court, fencing, gate, landscaping, garden beds", 35000, 80000),
    ("Permits, design, engineering (Alberta)", 20000, 45000),
]

if "zone" not in st.session_state:
    st.session_state.zone = 0

st.title("♻️ Sustainable Living — Container Family Compound")
st.markdown(f"**Video reference:** [{VIDEO}]({VIDEO}) — “home ideas” by The Winning Mind (@seatubes). "
            "This page documents the design **as shown in the video**; anything not visible is "
            "labelled *inferred*.")
st.caption("Original illustrations only — no video frames. Costs are CAD estimates for Calgary/Alberta 2026, "
           "not quotes and not construction drawings.")

with st.sidebar:
    st.header("Navigate the compound")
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
    st.markdown("**X-plan (as shown in video)**")
    plan = ASSETS / "x_plan.svg"
    if plan.exists():
        st.image(str(plan), use_container_width=True)

st.divider()
st.header("The design, as shown in the video")
st.markdown("""
**Confirmed from the video frames**
- **X-shaped (cross) compound:** four shipping-container wings radiating from a central hub building
  with a dark pitched/pyramid roof.
- **One wing per generation**, labelled in the video: **MY HOUSE · PARENTS HOUSE ·
  GRANDPARENTS HOUSE · CHILDREN HOUSE** — a multigenerational family compound with a shared centre.
- Each wing is **wood-clad** (warm brown vertical siding) under a **dark roof with solar panels**.
- **Forest setting** of tall evergreens; one frame shows the dirt/gravel site **under construction**.
- Finished: **fenced rectangular lot**, green lawns, garden beds, **paved central parking court
  with 3 cars**, and a gate to the road.
- A **communications tower** appears in frames/at the site corner — observed; its purpose is
  unconfirmed (not part of this design documentation).

**Inferred (not shown — sensible completion, clearly labelled)**
- Container count/size per wing: assume **2–3 × 40 ft containers per wing** (8–12 total), joined
  side-by-side for room width.
- Interior layouts per wing; hub function as **shared kitchen / dining / living**.
- Battery storage, rainwater system and insulation specification.
""")
if (ASSETS / "x_plan.svg").exists():
    st.image(str(ASSETS / "x_plan.svg"), use_container_width=True)

st.divider()
st.header("Why it is sustainable")
st.markdown("""
- **Reuse first:** retired shipping containers become structure instead of scrap — the steel shell,
  floor and frame are already built.
- **Solar on every wing:** four roofs of panels feed one shared system; the hub is the natural home
  for battery + inverter.
- **Multigenerational sharing:** one kitchen, one heating plant, one laundry, shared vehicles in one
  court — four households' footprint for far less than four separate houses.
- **Food on site:** garden beds between the wings, watered by roof rainwater collection.
- **Alberta winter reality:** steel conducts cold, so continuous exterior insulation under the wood
  cladding, air sealing and heat pumps are non-negotiable here — budgeted in the estimate below.
""")

st.divider()
st.header("Cost estimate (CAD, Calgary/Alberta 2026 — estimates, not quotes)")
rows = [{"Item": n, "Low ($)": lo, "High ($)": hi} for n, lo, hi in COSTS]
sub_lo, sub_hi = sum(c[1] for c in COSTS), sum(c[2] for c in COSTS)
rows.append({"Item": "Subtotal", "Low ($)": sub_lo, "High ($)": sub_hi})
rows.append({"Item": "Contingency 15%", "Low ($)": round(sub_lo * 0.15), "High ($)": round(sub_hi * 0.15)})
rows.append({"Item": "TOTAL compound (excl. land)", "Low ($)": round(sub_lo * 1.15), "High ($)": round(sub_hi * 1.15)})
st.table(rows)
st.write(f"**Total: roughly ${round(sub_lo*1.15):,} – ${round(sub_hi*1.15):,} CAD excluding land** — "
         "for four self-contained family wings plus a shared hub. The comparison that matters is not "
         "one house, but four: four separate Calgary homes would cost several times this, with four "
         "kitchens, four furnaces and four driveways to run.")

with st.expander("Design brief"):
    brief = Path(__file__).parent / "DESIGN_BRIEF.md"
    st.markdown(brief.read_text() if brief.exists() else "See DESIGN_BRIEF.md in the repo.")
