"""Shorts Dream Home — concept inspired by a YouTube Short reference.
Original illustrations only; no video frames/stills are used.
"""
from pathlib import Path
import streamlit as st

VIDEO_URL = "https://youtube.com/shorts/O5_U7C-6gHI"
ASSETS = Path(__file__).parent / "assets"
st.set_page_config(page_title="Shorts Dream Home", page_icon="🏡", layout="wide")

ZONES = [
    ("Exterior", "exterior", "Front Exterior",
     "Modern welcoming facade, covered entry, large windows and a landscaped front yard.",
     "Covered entry · large windows · low-maintenance planting"),
    ("Living", "great_room", "Great Room",
     "Double-height living space with a fireplace wall and wide views to the rear garden.",
     "Fireplace · garden views · open plan"),
    ("Living", "kitchen", "Kitchen & Dining",
     "Island kitchen, dining for eight, walk-in pantry and doors to the terrace.",
     "Island · pantry · terrace doors"),
    ("Private", "primary", "Primary Suite",
     "Quiet wing with ensuite, walk-in closet and a private terrace door.",
     "Ensuite · walk-in closet · terrace"),
    ("Private", "bedrooms", "Family Bedrooms",
     "Three bedrooms with study nooks and a shared family bathroom.",
     "3 bedrooms · study nooks"),
    ("Work", "office", "Office / Library",
     "Work-from-home room with built-in shelves and a garden view.",
     "Built-ins · quiet zone"),
    ("Outdoor", "courtyard", "Courtyard & Terrace",
     "Sheltered outdoor room with pergola, fire table and raised planters — usable more of the Calgary year.",
     "Pergola · fire table · planters"),
    ("Utility", "utility", "Utility & Garage",
     "Mudroom, laundry, storage wall and a two-car garage with EV charging.",
     "Mudroom · laundry · EV charging"),
]

COSTS = [
    ("Design, permits, engineering (Calgary)", 25000, 60000),
    ("Site work, foundation, framing (approx. 2,400 sq ft)", 320000, 520000),
    ("Envelope: roof, windows, insulation, siding", 90000, 160000),
    ("Mechanical/electrical/plumbing + heat pump", 70000, 130000),
    ("Kitchen, bathrooms, finishes", 110000, 220000),
    ("Courtyard/terrace, landscaping, garage fit-out", 45000, 110000),
]

if "zone" not in st.session_state:
    st.session_state.zone = 0

st.title("🏡 Shorts Dream Home — Concept Design")
st.markdown(f"**Video reference:** [{VIDEO_URL}]({VIDEO_URL})")
st.warning("Identification note: the Short's title/description could not be retrieved when this "
           "concept was built (2026-12-16), so the design below is an inferred, editable "
           "dream-home concept inspired by the reference — not a confirmed copy of the home "
           "in the video. Tell us the features you loved in the video and this concept will "
           "be revised to match. All illustrations are original; no video frames are used.")
st.caption("Estimates in CAD, Calgary 2026 — not quotes, not construction drawings.")

with st.sidebar:
    st.header("Navigate the home")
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
    st.markdown(f"[▶ Watch the reference Short]({VIDEO_URL})")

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
    st.markdown("**Concept floor plan**")
    plan = ASSETS / "layout_plan.svg"
    if plan.exists():
        st.image(str(plan), use_container_width=True)

st.divider()
st.header("Layout concept")
st.write("Single-storey-plus-loft concept of roughly 2,400 sq ft: public rooms (great room, "
         "kitchen/dining) open to a sheltered courtyard; the primary suite sits in a quiet "
         "wing; family bedrooms and office cluster opposite; mudroom/laundry/garage form the "
         "utility edge. South-facing glass with deep overhangs for Calgary sun and snow, "
         "high-insulation envelope, heat pump with backup heat.")
if (ASSETS / "layout_plan.svg").exists():
    st.image(str(ASSETS / "layout_plan.svg"), use_container_width=True)

st.divider()
st.header("Cost estimate (CAD, Calgary 2026 — estimates, not quotes)")
rows = [{"Item": n, "Low ($)": lo, "High ($)": hi} for n, lo, hi in COSTS]
sub_lo, sub_hi = sum(c[1] for c in COSTS), sum(c[2] for c in COSTS)
rows.append({"Item": "Subtotal", "Low ($)": sub_lo, "High ($)": sub_hi})
rows.append({"Item": "Contingency 12%", "Low ($)": round(sub_lo * 0.12), "High ($)": round(sub_hi * 0.12)})
rows.append({"Item": "TOTAL build (excl. land)", "Low ($)": round(sub_lo * 1.12), "High ($)": round(sub_hi * 1.12)})
st.table(rows)
st.write(f"**Build total: roughly ${round(sub_lo*1.12):,} – ${round(sub_hi*1.12):,} CAD** "
         "excluding land, servicing and financing. Final cost depends on lot, finishes and "
         "how closely the final design follows the reference video.")

with st.expander("Design brief"):
    brief = Path(__file__).parent / "DESIGN_BRIEF.md"
    st.markdown(brief.read_text() if brief.exists() else "See DESIGN_BRIEF.md in the repo.")
