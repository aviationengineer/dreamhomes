"""Parrish House Tour — Jumanji (1995) replica concept. Original illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
st.set_page_config(page_title="Parrish House Tour", page_icon="🏠", layout="wide")

ROOMS = [
    # floor, key, title, description, highlights
    ("Exterior", "front_yard", "Front Yard & Exterior",
     "White clapboard Colonial Revival façade, black shutters, classical columns, stone entry, lion-head knockers, '1356' numbers, lawn and mature trees.",
     "Symmetrical 5-bay façade · steep gable roof with dormers · brick chimneys"),
    ("Ground Floor", "foyer", "Grand Foyer",
     "Marble ground floor, grand staircase, grandfather-clock alcove. The first room Alan — and later Judy and Peter — would see.",
     "11 ft ceilings · oak staircase · marble tile"),
    ("Ground Floor", "living_room", "Vaulted Living Room",
     "Vaulted ceiling and an oversized fireplace 'large enough to roast a side of beef'.",
     "Vaulted ceiling · brick fireplace · garden views"),
    ("Ground Floor", "library", "Library",
     "Floor-to-ceiling shelves, carved oak doors, bust niche for General Angus Parrish, portrait walls.",
     "Oak shelving · bust niche · reading desk"),
    ("Ground Floor", "dining_room", "Dining Room",
     "Formal dining for a large family and guests, chandelier, shuttered windows.",
     "Seats 10–12 · chandelier"),
    ("Ground Floor", "kitchen", "Kitchen & Pantry",
     "Modernised kitchen with pantry, styled to the period — where the monkeys caused mayhem in the film.",
     "Pantry · island-ready · garden door"),
    ("Ground Floor", "parlor", "Parlor / Reception",
     "Aunt Nora's bed-and-breakfast idea: reception area with a bar in the parlor.",
     "B&B reception · guest lounge"),
    ("Upper Floor", "landing", "Upper Landing & Balcony",
     "Landing with balcony over the entry portico; stair continues to the attic.",
     "Balcony · attic stair"),
    ("Upper Floor", "primary_bedroom", "Primary Bedroom",
     "The grand bedroom — in the film, the one with a lion sleeping in it.",
     "Ensuite · fireplace-ready"),
    ("Upper Floor", "bedroom_2", "Bedroom 2", "Generous bedroom with shuttered windows.", "10 ft ceilings"),
    ("Upper Floor", "bedroom_3", "Bedroom 3 — Judy & Peter's Wing",
     "Children's wing bedrooms.", "Two further bedrooms nearby"),
    ("Upper Floor", "bathrooms", "Bathrooms (4)",
     "Four bathrooms across the house, period-styled with modern plumbing; clawfoot-style tubs.",
     "4 baths · marble-look tile"),
    ("Upper Floor", "servants_rooms", "Guest / Servants' Rooms",
     "Rooms for a large family and servants, as in the original mansion description.",
     "Guest-ready · ensuite option"),
    ("Attic", "attic", "The Tremendous Attic",
     "Full open attic under the steep roof: dormers, portraits, trunks — and the game table at the centre, where it was found.",
     "~1,800 sq ft · dormers · storage"),
]
PLANS = {"Exterior": "plan_ground.svg", "Ground Floor": "plan_ground.svg",
         "Upper Floor": "plan_upper.svg", "Attic": "plan_attic.svg"}

if "idx" not in st.session_state:
    st.session_state.idx = 0

st.title("🏠 Parrish House Tour")
st.caption("Jumanji (1995) replica concept — original design interpretation. The film house was a Vancouver "
           "façade with studio interiors in Burnaby; no original house or plans exist. Not construction drawings.")

floors = ["All"] + sorted({r[0] for r in ROOMS}, key=lambda f: ["Exterior", "Ground Floor", "Upper Floor", "Attic"].index(f))
with st.sidebar:
    st.header("Navigate the house")
    floor = st.selectbox("Floor", floors)
    visible = [i for i, r in enumerate(ROOMS) if floor == "All" or r[0] == floor]
    labels = [f"{ROOMS[i][2]}" for i in visible]
    current = visible.index(st.session_state.idx) if st.session_state.idx in visible else 0
    pick = st.selectbox("Room", labels, index=current)
    st.session_state.idx = visible[labels.index(pick)]
    c1, c2 = st.columns(2)
    if c1.button("⬅ Previous", use_container_width=True):
        st.session_state.idx = (st.session_state.idx - 1) % len(ROOMS); st.rerun()
    if c2.button("Next ➡", use_container_width=True):
        st.session_state.idx = (st.session_state.idx + 1) % len(ROOMS); st.rerun()
    st.progress((st.session_state.idx + 1) / len(ROOMS),
                text=f"Room {st.session_state.idx + 1} of {len(ROOMS)}")

floor_name, key, title, desc, highlights = ROOMS[st.session_state.idx]
st.subheader(f"{title}  ·  {floor_name}")
left, right = st.columns([3, 2])
with left:
    st.image(str(ASSETS / f"{key}.svg"), use_container_width=True)
with right:
    st.write(desc)
    st.info(highlights)
    st.markdown("**Floor plan**")
    st.image(str(ASSETS / PLANS[floor_name]), use_container_width=True)

st.divider()
with st.expander("📐 Replica design brief"):
    st.markdown("""
**Style:** Colonial Revival mansion — white clapboard, black shutters, symmetrical 5-bay façade,
classical columns, stone entry, steep gable roof with dormers, brick chimneys.

**Size:** 60 × 40 ft footprint (18.3 × 12.2 m), 2 main floors + full attic,
~4,800 sq ft + ~1,800 sq ft attic, 5–6 bedrooms, 4 baths. Ceilings 11 ft ground / 10 ft upper.

**Materials:** white painted clapboard, black shutters, natural stone entry, oak doors/floors/staircase,
marble foyer tile, brick fireplace/chimneys, slate-look shingles.

**Calgary build notes:** deep frost footings, R-24+ walls / R-50 attic, triple-pane double-hung-style
windows, snow-load roof. Rough custom-build range **$1.2M–$2.0M CAD** excluding land (2026) — get local quotes.
Next step: architect converts concept to permit drawings; check lot zoning/setbacks.
""")
st.caption("Original illustrations generated for this concept — no film stills used.")
