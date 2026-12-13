# Parrish House Tour — Streamlit

Navigate the Jumanji (1995) Parrish house replica concept room by room:
front yard/exterior, foyer, living room, library, dining room, kitchen, parlor,
upper landing, bedrooms, bathrooms, guest rooms and the tremendous attic.
Sidebar floor/room selector, Previous/Next tour, floor plans, design brief.
Original SVG illustrations in `assets/` — no film stills.

The film house was a temporary façade in Vancouver with studio interiors in
Burnaby; this is an original design interpretation, not construction drawings.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
- Repository: `aviationengineer/dreamhomes`
- Branch: `main`
- Main file path: `parrish-house/app.py`

## Update 2026-12-13
- Go to each room directly (room grid + sidebar room list).
- Four illustration images per room (56 total): main view + 3 details, thumbnail browser with Image 1 of 4 counter.
