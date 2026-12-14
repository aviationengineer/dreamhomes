"""Garden Home — old home turned into a garden. Original concept illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
st.set_page_config(page_title="Garden Home", page_icon="🌿", layout="wide")

ZONES = [
    ("Exterior", "front_exterior", "Front Exterior — Garden Facade",
     "The old house keeps its bones and gains a green skin: climbing vines on trellis, window boxes, and front-yard raised beds instead of lawn.",
     "Trellis vines · window boxes · pollinator beds"),
    ("Garden Core", "greenhouse_atrium", "Greenhouse Atrium",
     "South-facing glass atrium attached to the old south wall. Citrus, tomatoes and vines grow year-round; a thermal-mass wall stores daytime heat for Calgary winter nights.",
     "28 × 16 ft · triple-wall polycarbonate · thermal mass"),
    ("Garden Core", "raised_beds", "Raised Beds Hall",
     "Former living/dining rooms become waist-high raised beds with drip irrigation and LED grow-light rails for short winter days.",
     "24 × 16 ft · 8 beds · drip irrigation"),
    ("Garden Core", "hydroponics", "Hydroponics & Propagation",
     "NFT channels for greens and herbs, seedling shelves, nutrient tank and sensors for pH/EC, temperature and humidity.",
     "20 × 14 ft · NFT + propagation shelves"),
    ("Living", "kitchen_garden", "Kitchen Garden",
     "Kitchen opens to a herb wall and hydroponic tower; harvest counter beside the sink — pick, wash, cook in three steps.",
     "18 × 14 ft · herb wall · harvest counter"),
    ("Living", "living_room", "Living Room Among Plants",
     "Sofa under an indoor fig tree, skylights, reading nook. The garden is the decor; furniture sits between planters.",
     "20 × 16 ft · skylights · indoor tree"),
    ("Living", "bedroom_garden", "Bedroom Garden",
     "Calm greens and air-purifying plants, with humidity control and blackout blinds so sleep stays sleep.",
     "16 × 14 ft · humidity control"),
    ("Living", "bathroom_garden", "Bathroom Garden",
     "Rain shower among ferns; greywater (shower/sink, filtered) feeds ornamental beds — never edible crops.",
     "12 × 10 ft · greywater to ornamentals"),
    ("Utility", "compost_utility", "Compost & Utility",
     "Compost bins, rainwater tank, potting bench and tool storage — the engine room that feeds the beds.",
     "14 × 10 ft · rain tank · compost"),
    ("Exterior", "rooftop_terrace", "Rooftop / Terrace Garden",
     "Deck beds and cold frames extend the season; solar pergola shades summer seating and powers pumps/lights.",
     "Cold frames · solar pergola"),
]

COSTS = [
    ("Structural repairs to old house (roof, foundation, envelope)", 40000, 90000),
    ("Greenhouse atrium (28×16 ft, polycarbonate, foundation)", 45000, 85000),
    ("Insulation + air sealing upgrade (Calgary winter)", 18000, 35000),
    ("Raised beds, soil, paths (interior + front yard)", 8000, 18000),
    ("Irrigation: drip, rainwater tank, pumps, greywater filter", 9000, 20000),
    ("Hydroponics + propagation (NFT, tanks, sensors)", 6000, 15000),
    ("Grow lighting (LED rails) + electrical upgrade", 8000, 18000),
    ("Heating/ventilation: heat pump, fans, dehumidification", 15000, 32000),
    ("Kitchen + bathroom garden finishes", 25000, 55000),
    ("Solar pergola / rooftop array (3–5 kW)", 12000, 24000),
    ("Permits, design, engineering (Calgary)", 8000, 18000),
]

if "zone" not in st.session_state:
    st.session_state.zone = 0

st.title("🌿 Garden Home — Old Home Turned Into a Garden")
st.caption("Concept design inspired by the idea of converting an old house into a living garden. "
           "Estimates in CAD, Calgary 2026 — not quotes, not construction drawings.")

with st.sidebar:
    st.header("Navigate the garden home")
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
    st.markdown("**Layout plan**")
    plan = ASSETS / "layout_plan.svg"
    if plan.exists():
        st.image(str(plan), use_container_width=True)

st.divider()
st.header("Layout plan")
st.write("South at top for Calgary sun. The atrium buffers the old south wall against winter cold; "
         "wet zones (hydroponics, bathroom, utility) cluster on one plumbing wall; living spaces sit "
         "between garden zones so every room looks into green. Water loop: roof → rain tank → drip "
         "irrigation → filtered greywater to ornamental beds. Electrical: dedicated circuits for grow "
         "lights, pumps and heat pump; solar pergola offsets daytime load.")
if (ASSETS / "layout_plan.svg").exists():
    st.image(str(ASSETS / "layout_plan.svg"), use_container_width=True)

st.divider()
st.header("Cost estimate (CAD, Calgary 2026 — estimates, not quotes)")
rows = [{"Item": n, "Low ($)": lo, "High ($)": hi} for n, lo, hi in COSTS]
sub_lo, sub_hi = sum(c[1] for c in COSTS), sum(c[2] for c in COSTS)
rows.append({"Item": "Subtotal", "Low ($)": sub_lo, "High ($)": sub_hi})
rows.append({"Item": "Contingency 15%", "Low ($)": round(sub_lo * 0.15), "High ($)": round(sub_hi * 0.15)})
rows.append({"Item": "TOTAL conversion", "Low ($)": round(sub_lo * 1.15), "High ($)": round(sub_hi * 1.15)})
st.table(rows)
st.write(f"**Conversion total: roughly ${round(sub_lo*1.15):,} – ${round(sub_hi*1.15):,} CAD** "
         "(excluding land and the old house purchase). A comparable new build with the same garden "
         "systems typically runs $650k–$1.1M+ in Calgary. Operating: winter heating + grow lights "
         "are the main costs — budget roughly $250–$450/month extra in winter, partly offset by "
         "solar and home-grown food.")

with st.expander("Design brief"):
    brief = Path(__file__).parent / "DESIGN_BRIEF.md"
    st.markdown(brief.read_text() if brief.exists() else "See DESIGN_BRIEF.md in the repo.")
