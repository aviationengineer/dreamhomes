"""Underground Courtyard Home — Dikengyuan Pit Village. Original illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
VIDEO = "https://youtube.com/shorts/R6NfMNvKkAU"
st.set_page_config(page_title="Underground Courtyard Home — Dikengyuan", page_icon="🕳️", layout="wide")
# Readability: force dark text on light background in both themes
st.markdown("""<style>
.stApp{background:#faf6ec;color:#241a10}
.stApp p,.stApp li,.stApp h1,.stApp h2,.stApp h3,.stApp td,.stApp th{color:#241a10 !important}
section[data-testid="stSidebar"]{background:#f0e6d2}
section[data-testid="stSidebar"] *{color:#241a10 !important}
</style>""", unsafe_allow_html=True)

ZONES = [
    ("Village", "aerial_village", "The Village From Above",
     "Dikengyuan, Shanzhou, Henan: from the air the village is a field of rectangular pits "
     "sunk into the earth — shown green in summer and white under snow. The narration says "
     "people have lived underground here for hundreds of years, in a tradition thousands of "
     "years old.",
     "Confirmed: underground village, Shanzhou Henan, pits visible from above"),
    ("Construction", "pit_section", "Dig the Pit — 6 to 7 Metres Deep",
     "Construction begins by digging a massive rectangular pit, usually around 6 to 7 metres "
     "deep. Instead of building houses inside the pit, workers carve rooms directly into all "
     "four surrounding walls.",
     "Confirmed: rectangular pit 6–7 m deep, rooms carved into the walls"),
    ("Plan", "courtyard_plan", "Rooms on All Four Sides",
     "The carved rooms connect around a central open courtyard. Each courtyard contains "
     "several rooms where families live, cook, store food and carry out daily activities — "
     "a complete home, one level below the fields.",
     "Confirmed: central courtyard, rooms for living/cooking/storage"),
    ("Rooms", "arched_rooms", "Arched Cave Rooms",
     "Vaulted, arch-fronted rooms open onto the courtyard, their brick-lined faces set into "
     "the earth walls. The arch is both structure and doorway — the shape that lets a carved "
     "room hold up the ground above it.",
     "Confirmed: arched room fronts opening on the courtyard"),
    ("Access", "entry_ramp", "Down the Entry Ramp",
     "Sloped passages and stairs lead from the surface down into the courtyard — the daily "
     "route in and out, shown in the video with residents carrying baskets and stools down "
     "into their homes.",
     "Confirmed: sloped/stair entries from surface to courtyard"),
    ("Climate", "thermal", "Earth as Insulation",
     "The design's genius: thick layers of earth naturally protect the homes from extreme "
     "temperatures, keeping them warm during winter and cool during summer — climate "
     "control long before modern air conditioning existed.",
     "Confirmed: warm in winter, cool in summer, no AC needed"),
    ("Life", "courtyard_life", "Sunlight & Fresh Air",
     "The open courtyard allows sunlight and fresh air to enter the underground living "
     "spaces. Daily life happens around the court — cooking, storage, sitting out — under "
     "open sky, one storey down.",
     "Confirmed: courtyard brings sun and air underground"),
    ("Site", "site_plan", "Site Plan — One Pit Home",
     "Our inferred adaptation: a single family pit home using the confirmed form — "
     "rectangular pit, rooms in four walls, central courtyard. In Alberta this needs "
     "engineered retaining, waterproofing, drainage and egress; Calgary soil cannot be "
     "hand-carved like Henan loess.",
     "Confirmed: pit-courtyard form · Inferred: one-home layout + Alberta engineering"),
]

COSTS = [
    ("Excavation of 6–7 m pit + spoil removal (Calgary)", 60000, 120000),
    ("Engineered retaining / structural lining of pit walls", 180000, 320000),
    ("Waterproofing, drainage, snowmelt management for open pit", 70000, 140000),
    ("Carved-room fit-out: vaults, brick arch fronts, finishes", 150000, 280000),
    ("Courtyard paving, entry ramp/stairs, guardrails", 40000, 80000),
    ("Below-grade services: plumbing, septic/sewer, electrical, ventilation, radon", 70000, 130000),
    ("Heating/cooling top-up (earth-tempered, small system)", 25000, 50000),
    ("Permits, geotechnical, structural design, code/egress compliance (Alberta)", 50000, 100000),
]

if "zone" not in st.session_state:
    st.session_state.zone = 0

st.title("🕳️ Underground Courtyard Home — Dikengyuan Pit Village")
st.markdown(f"**Video reference:** [{VIDEO}]({VIDEO}) — \u201cThis Entire Village Is Living "
            "Underground\u201d (Forged Mind). This page documents the design **as shown in "
            "the video**; the one-family Alberta adaptation is clearly-labelled *inferred*.")
st.caption("Original illustrations only — no video frames. Costs are CAD estimates for Alberta 2026, "
           "not quotes and not construction drawings.")

with st.sidebar:
    st.header("Descend into the pit")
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
    st.markdown("**Site plan — one pit home**")
    plan = ASSETS / "site_plan.svg"
    if plan.exists():
        st.image(str(plan), use_container_width=True)

st.divider()
st.header("The design, as shown in the video")
st.markdown("""
**Confirmed from the video**
- **Di Keng Yuan (Dikengyuan)**, Shanzhou, Henan, China — a village living underground for
  **hundreds of years**, in a tradition **thousands of years** old.
- Dig a **massive rectangular pit, usually 6–7 m deep**; **carve rooms into all four walls**
  instead of building inside the pit.
- Rooms connect around a **central open courtyard** — several rooms per courtyard for
  **living, cooking, food storage and daily life**.
- **Thick earth insulates**: warm in winter, cool in summer, **before air conditioning**.
- The open courtyard brings **sunlight and fresh air** underground.

**Inferred (not shown — clearly labelled)**
- A **single-family Alberta version**: room count, sizes and site layout are ours.
- Alberta engineering: structural lining, **waterproofing/drainage** for snowmelt,
  egress/fire code, ventilation, radon, below-grade plumbing, permits. Henan loess can be
  hand-carved; Calgary soil cannot — this becomes an engineered earth-sheltered build.
""")
if (ASSETS / "site_plan.svg").exists():
    st.image(str(ASSETS / "site_plan.svg"), use_container_width=True)

st.divider()
st.header("Why it is sustainable")
st.markdown("""
- **The earth is the insulation:** metres of soil flatten temperature swings, so heating
  and cooling loads collapse compared with an above-ground house in the same climate.
- **Almost no building material above ground:** the structure is the ground itself,
  finished with brick arch fronts — minimal concrete, steel and cladding.
- **Daylight and air without machines:** the courtyard is a light well and ventilation
  stack in one, exactly as the video describes.
- **Alberta reality check:** our enemy is water, not temperature — snowmelt into an open
  pit, frost, and code egress drive the cost. The concept travels; the carving does not.
""")

st.divider()
st.header("Cost estimate (CAD, Alberta 2026 — estimates, not quotes)")
rows = [{"Item": n, "Low ($)": lo, "High ($)": hi} for n, lo, hi in COSTS]
sub_lo, sub_hi = sum(c[1] for c in COSTS), sum(c[2] for c in COSTS)
rows.append({"Item": "Subtotal", "Low ($)": sub_lo, "High ($)": sub_hi})
rows.append({"Item": "Contingency 15%", "Low ($)": round(sub_lo * 0.15), "High ($)": round(sub_hi * 0.15)})
rows.append({"Item": "TOTAL one pit home (excl. land)", "Low ($)": round(sub_lo * 1.15), "High ($)": round(sub_hi * 1.15)})
st.table(rows)
st.write(f"**Total: roughly ${round(sub_lo*1.15):,} – ${round(sub_hi*1.15):,} CAD excluding land** — "
         "an engineered earth-sheltered home, not a hand-carved cave. The thousand-year-old "
         "lesson is free: dig down, face a courtyard, let the earth do the heating and cooling.")

with st.expander("Design brief"):
    brief = Path(__file__).parent / "DESIGN_BRIEF.md"
    st.markdown(brief.read_text() if brief.exists() else "See DESIGN_BRIEF.md in the repo.")
