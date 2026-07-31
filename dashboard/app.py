import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="F1 Racing Analytics", layout="wide")

# Data files live in the repo root, one level above this script's folder.
# Build the path relative to this file's location so it works no matter
# what directory Streamlit Cloud runs the app from.
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

@st.cache_data
def load_data():
    races = pd.read_csv(os.path.join(DATA_DIR, "races.csv"))
    results = pd.read_csv(os.path.join(DATA_DIR, "race_results.csv"))
    quali = pd.read_csv(os.path.join(DATA_DIR, "qualifying_results.csv"))
    pitstops = pd.read_csv(os.path.join(DATA_DIR, "pitstops.csv"))
    constructors = pd.read_csv(os.path.join(DATA_DIR, "constructors.csv"))
    drivers = pd.read_csv(os.path.join(DATA_DIR, "drivers.csv"))
    return races, results, quali, pitstops, constructors, drivers

races, results, quali, pitstops, constructors, drivers = load_data()

st.title("🏎️ Formula 1 Racing Analytics")
st.caption("Ergast F1 dataset, 1950-2024")

view = st.sidebar.radio("View", ["Overview", "Driver Explorer", "Constructor Comparison"])

if view == "Overview":
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Seasons covered", f"{races['season'].min()}-{races['season'].max()}")
    col2.metric("Total races", races.shape[0])
    col3.metric("Drivers", results['driverId'].nunique())
    col4.metric("Constructors", results['constructorId'].nunique())

    st.subheader("Race wins by decade — top constructors")
    r = results.copy()
    r["decade"] = (r["season"] // 10) * 10
    winners = r[r["position"] == 1]
    wins_by_decade = winners.groupby(["decade", "constructorName"]).size().reset_index(name="wins")
    top = wins_by_decade.sort_values("wins", ascending=False).groupby("decade").head(5)
    fig = px.bar(top, x="decade", y="wins", color="constructorName", title="Top 5 constructors by wins per decade")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Grid position vs. finishing position")
    r2 = results[(results["grid"] > 0) & (results["position"] > 0)]
    fig2 = px.density_heatmap(r2, x="grid", y="position", nbinsx=20, nbinsy=20)
    st.plotly_chart(fig2, use_container_width=True)

elif view == "Driver Explorer":
    driver_names = sorted(results["driverName"].dropna().unique())
    selected = st.selectbox("Pick a driver", driver_names, index=driver_names.index("Lewis Hamilton") if "Lewis Hamilton" in driver_names else 0)

    d = results[results["driverName"] == selected]
    col1, col2, col3 = st.columns(3)
    col1.metric("Race starts", d.shape[0])
    col2.metric("Wins", (d["position"] == 1).sum())
    col3.metric("Podiums", (d["position"] <= 3).sum())

    pts_by_season = d.groupby("season")["points"].sum().reset_index()
    fig = px.bar(pts_by_season, x="season", y="points", title=f"{selected} — points per season")
    st.plotly_chart(fig, use_container_width=True)

    compare = st.multiselect("Compare with", [n for n in driver_names if n != selected], max_selections=3)
    if compare:
        comp_df = results[results["driverName"].isin([selected] + compare)]
        comp_pts = comp_df.groupby(["season", "driverName"])["points"].sum().reset_index()
        fig2 = px.line(comp_pts, x="season", y="points", color="driverName", title="Points per season — comparison")
        st.plotly_chart(fig2, use_container_width=True)

else:
    constructor_names = sorted(results["constructorName"].dropna().unique())
    selected = st.multiselect("Pick constructors to compare", constructor_names,
                               default=[c for c in ["Ferrari", "McLaren", "Red Bull", "Mercedes"] if c in constructor_names])
    if selected:
        c = results[results["constructorName"].isin(selected)]
        pts_by_season = c.groupby(["season", "constructorName"])["points"].sum().reset_index()
        fig = px.line(pts_by_season, x="season", y="points", color="constructorName",
                       title="Constructor points per season")
        st.plotly_chart(fig, use_container_width=True)

        wins = c[c["position"] == 1].groupby("constructorName").size().reset_index(name="wins")
        fig2 = px.bar(wins, x="constructorName", y="wins", title="Total race wins")
        st.plotly_chart(fig2, use_container_width=True)

        dnf_rate = c.assign(dnf=~c["status"].isin(["Finished"])).groupby("constructorName")["dnf"].mean().reset_index()
        dnf_rate["dnf_pct"] = dnf_rate["dnf"] * 100
        fig3 = px.bar(dnf_rate, x="constructorName", y="dnf_pct", title="DNF rate (%)")
        st.plotly_chart(fig3, use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.caption("Data: Ergast Developer API (via muharsyad/formula-one-datasets)")
