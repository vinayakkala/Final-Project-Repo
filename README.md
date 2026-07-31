# Formula 1: Seven Decades of Racing Data — Final Individual Project

Data Visualization · Summer 2026

**Dataset:** Ergast Developer API F1 data (via muharsyad/formula-one-datasets), 1950-2024, CC-style attribution to Ergast/FOM.

## Contents

| File/folder | What's in it |
|---|---|
| `F1_Racing_Analysis.ipynb` | Full analysis notebook — 10 analytical questions, each with a Plotly figure |
| `F1_Racing_Analysis.html` | HTML export of the notebook |
| `F1_Racing_Analysis.pdf` | PDF export of the notebook |
| `F1_Racing_Analysis_Deck.pptx` / `.pdf` | Slide deck summarizing the analysis |
| `dashboard/` | Streamlit app (`app.py`) — deploy to Streamlit Community Cloud |
| `*.csv` | Raw dataset (races, results, drivers, constructors, qualifying, pit stops, status, seasons, circuits) |

## Running the notebook locally

```bash
pip install pandas numpy plotly jupyter kaleido
jupyter notebook F1_Racing_Analysis.ipynb
```

## Running the dashboard locally

```bash
cd dashboard
pip install -r requirements.txt
streamlit run app.py
```

## Deploying the dashboard (Streamlit Community Cloud)

1. Push this repo to a public GitHub repo.
2. Go to share.streamlit.io, sign in with GitHub.
3. New app → select this repo → main file path `dashboard/app.py`.
4. Deploy, then copy the live URL into the deck's dashboard slide.

## Ten analytical questions covered

1. Constructor championship dominance by era
2. Grid position vs. finishing position
3. Reliability: DNF rate by decade
4. Driver era dominance: race wins by decade
5. Points system eras and scoring inflation
6. Circuit specialists: most wins at a single circuit
7. Pit stop duration trends since 2011
8. Qualifying vs. race day: who overperforms their grid slot?
9. Constructor nationality mix over time
10. Biggest single-race comebacks
