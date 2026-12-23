"""Ram-Pump Hillside Home — water uphill without electricity. Original illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
VIDEO = "https://youtube.com/shorts/RETLDEI6YOM"
st.set_page_config(page_title="Ram-Pump Hillside Home", page_icon="💧", layout="wide")
# Readability: force dark text on light background in both themes
st.markdown("""<style>
.stApp{background:#f2f7ee;color:#1d3320}
.stApp p,.stApp li,.stApp h1,.stApp h2,.stApp h3,.stApp td,.stApp th{color:#1d3320 !important}
section[data-testid="stSidebar"]{background:#e2edda}
section[data-testid="stSidebar"] *{color:#1d3320 !important}
</style>""", unsafe_allow_html=True)

ZONES = [
    ("Problem", "hillside", "150 Feet of Stairs",
     "The video's setup: you can see the river from your kitchen window, but filling the "
     "house tank means hauling buckets up 150 feet of stairs. An electric pump works — "
     "until the power bill, and until the lights go out and the buckets come back.",
     "Confirmed: river below, house/tank 150 ft up, buckets the default"),
    ("First tries", "pipe_dam", "A Pipe Stops at the 2nd Step, a Dam at the 8th",
     "Lay a pipe from a bend upstream, up alongside the stairs: the water stops at the "
     "second step, level with the river. Build a little stone dam to raise the river and "
     "the water climbs to the eighth step — and stops again. Water finds its own level.",
     "Confirmed: pipe to 2nd step, stone dam to 8th step, then it stops"),
    ("Principle", "water_hammer", "Water Hammer — the Running Start",
     "Replace the uphill section with a valve and drill a tiny upward hole just upstream. "
     "Open the valve and water races downhill and gushes back into the river; slam it shut "
     "and a jet shoots past the eighth step. A whole pipe full of moving water cannot stop "
     "at once — the pressure jumps. That is water hammer, the bang in the wall when a "
     "faucet shuts.",
     "Confirmed: slam valve → pressure surge → jet above dam level"),
    ("Check valve", "check_flap", "The Flap — Bursts Climb, Nothing Falls Back",
     "Reconnect the uphill pipe where the jet came out, with a flap at its foot. Rising "
     "water swings the flap open; falling water pushes it shut. Each burst takes the water "
     "a little higher instead of slipping back down.",
     "Confirmed: flap/check valve traps each surge uphill"),
    ("Self-acting", "waste_valve", "The Water Shuts the Valve Itself",
     "Replace the hand valve with one pointing straight up: water flows around a metal "
     "disk and lifts it until it plugs the outlet. Add a weight to the disk so it closes "
     "later, when the water is moving faster — the slam is stronger, the surge pushes "
     "past the flap, pressure drops, the disk falls, and the cycle restarts without you.",
     "Confirmed: weighted disk impulse valve, fully automatic cycle"),
    ("Smoothing", "air_chamber", "The Air Chamber — a Spring",
     "At the house the water arrives in spurts, so trap air in a chamber above the flap. "
     "The air acts like a spring: each burst squeezes it, and between bursts it expands "
     "and keeps pushing water uphill — a steady stream instead of pulses.",
     "Confirmed: air chamber smooths spurts into steady flow"),
    ("Numbers", "numbers", "50 Gallons Fall 5 Feet, 1 Gallon Climbs 150",
     "Most of the water still spills back into the river — plug that outlet and you lose "
     "the running start. Every gallon falls 5 ft from dam to pump; 50 gallons falling "
     "that far can lift 1 gallon 150 ft to the tank. A 5-gallon bucket might take 10 "
     "minutes — you could carry one faster, but in 8 hours the river delivers 48 "
     "bucketfuls while you sleep. Some of these pumps have lasted 50 years.",
     "Confirmed: 5 ft fall, ~50:1 ratio, 10 min/bucket, 48 buckets/8 h, 50-year life"),
    ("Site", "site_plan", "Site Plan — Alberta Hillside Adaptation",
     "Our inferred adaptation: the confirmed ram-pump system serving a hillside home. "
     "In Alberta the enemies are frost (bury or drain the drive pipe and pump), spring "
     "runoff debris at the intake, water licensing for a stream diversion, and filtration "
     "before river water is drinking water. The house itself is not shown in the video.",
     "Confirmed: dam → drive pipe → ram pump → delivery pipe → tank · Inferred: Alberta layout"),
]

COSTS = [
    ("Hydraulic ram pump unit (commercial, sized to flow/lift)", 1500, 6000),
    ("Stone/concrete intake dam + screened intake", 2000, 8000),
    ("Drive pipe (dam to pump, rigid steel) + fittings", 1500, 5000),
    ("Delivery pipe up the hill (~150 ft lift) + check valve", 2000, 7000),
    ("Storage tank at house (cistern, level controls, overflow)", 3000, 12000),
    ("Filtration + disinfection before household use", 2500, 9000),
    ("Freeze protection: buried/insulated lines, pump house, drain-down", 2000, 8000),
    ("Excavation, trenching, anchors on slope", 3000, 10000),
    ("Water licence / approvals, engineering, permits (Alberta)", 1500, 6000),
]

if "zone" not in st.session_state:
    st.session_state.zone = 0

st.title("💧 Ram-Pump Hillside Home — Water Uphill Without Electricity")
st.markdown(f"**Video reference:** [{VIDEO}]({VIDEO}) — \u201cHow Do You Pump Water "
            "Automatically Without Electricity?\u201d (The Universe Disagrees). This page "
            "documents the system **as shown in the video** — a hydraulic ram pump. It is "
            "a water system for a hillside home, not a house design; the Alberta home "
            "adaptation is clearly-labelled *inferred*.")
st.caption("Original illustrations only — no video frames. Costs are CAD estimates for "
           "Alberta 2026, not quotes and not construction drawings.")

with st.sidebar:
    st.header("Follow the water uphill")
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
    st.markdown("**Site plan — ram-pump hillside home (inferred layout)**")
    plan = ASSETS / "site_plan.svg"
    if plan.exists():
        st.image(str(plan), use_container_width=True)

st.divider()
st.header("The system, as shown in the video")
st.markdown("""
**Confirmed from the video**
- **Problem:** river below, house tank **150 ft up** a stairway; buckets are the default,
  an electric pump means a power bill and no water when the lights go out.
- A plain pipe stops at the **2nd step** (river level); a **little stone dam** raises it
  only to the **8th step**.
- **Water hammer:** give water a running start downhill, slam a valve shut, and the
  pressure surge jets water **past the dam level**.
- A **flap (check valve)** at the foot of the uphill pipe traps each burst.
- A **self-acting impulse valve** — weighted disk lifted by the flow until it plugs the
  outlet — makes the cycle **automatic**, restarting on its own.
- An **air chamber** above the flap acts as a spring, smoothing spurts into a steady stream.
- **Trade-off:** most water spills back to the river. **50 gallons falling 5 ft lift
  1 gallon 150 ft**; ~**10 minutes per 5-gallon bucket**, **48 bucketfuls in 8 hours**;
  some ram pumps have lasted **50 years**. The video names it: a **hydraulic ram pump**.

**Inferred (not shown — clearly labelled)**
- The **house itself**: form, layout and cost are ours; the video shows only the water system.
- Alberta engineering: frost protection, intake screening, water licensing, filtration/
  disinfection, tank sizing for household demand.
""")
if (ASSETS / "site_plan.svg").exists():
    st.image(str(ASSETS / "site_plan.svg"), use_container_width=True)

st.divider()
st.header("Why it is sustainable")
st.markdown("""
- **No electricity, no fuel:** the energy comes from a small fall of a large flow —
  gravity does the pumping, 24 hours a day, including while you sleep.
- **Two moving parts:** the impulse valve disk and the check flap. That simplicity is
  why some units run for **50 years** with basic seal replacement.
- **Honest trade-off:** roughly **98% of the drive water returns to the river** — the
  spill is the engine, so it suits a flowing stream, not a scarce well.
- **Alberta reality check:** winter is the design problem — a frozen drive pipe stops
  everything, and stream diversions need approval. Slow and steady only counts if it
  survives January.
""")

st.divider()
st.header("Cost estimate — water system only (CAD, Alberta 2026, estimates not quotes)")
rows = [{"Item": n, "Low ($)": lo, "High ($)": hi} for n, lo, hi in COSTS]
sub_lo, sub_hi = sum(c[1] for c in COSTS), sum(c[2] for c in COSTS)
rows.append({"Item": "Subtotal", "Low ($)": sub_lo, "High ($)": sub_hi})
rows.append({"Item": "Contingency 15%", "Low ($)": round(sub_lo * 0.15), "High ($)": round(sub_hi * 0.15)})
rows.append({"Item": "TOTAL water system (excl. house & land)", "Low ($)": round(sub_lo * 1.15), "High ($)": round(sub_hi * 1.15)})
st.table(rows)
st.write(f"**Total: roughly ${round(sub_lo*1.15):,} – ${round(sub_hi*1.15):,} CAD for the "
         "water system alone** (house and land excluded). The pump itself is the cheap "
         "part — trenching, the tank, treatment and frost-proofing are where Alberta "
         "money goes. In exchange: water that climbs 150 feet with no power bill, "
         "filling the tank while you sleep.")

with st.expander("Design brief"):
    brief = Path(__file__).parent / "DESIGN_BRIEF.md"
    st.markdown(brief.read_text() if brief.exists() else "See DESIGN_BRIEF.md in the repo.")
