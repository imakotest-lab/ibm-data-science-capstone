import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output

# Fichier attendu dans le même dossier : spacex_launch_dash.csv
df = pd.read_csv("spacex_launch_dash.csv")
min_p, max_p = df["Payload Mass (kg)"].min(), df["Payload Mass (kg)"].max()

app = Dash(__name__)
app.layout = html.Div([
    html.H1("Tableau de bord des lancements SpaceX"),
    dcc.Dropdown(
        id="site",
        options=[{"label": "Tous les sites", "value": "ALL"}]
        + [{"label": s, "value": s} for s in df["Launch Site"].unique()],
        value="ALL", clearable=False),
    dcc.Graph(id="pie"),
    dcc.RangeSlider(id="payload", min=0, max=10000, step=1000,
                    value=[min_p, max_p]),
    dcc.Graph(id="scatter"),
])

@app.callback(Output("pie", "figure"), Input("site", "value"))
def pie(site):
    if site == "ALL":
        return px.pie(df[df["class"] == 1], names="Launch Site",
                      title="Réussites par site")
    d = df[df["Launch Site"] == site]
    return px.pie(d, names="class", title=f"Réussite / échec - {site}")

@app.callback(Output("scatter", "figure"),
              Input("site", "value"), Input("payload", "value"))
def scatter(site, rng):
    d = df[df["Payload Mass (kg)"].between(rng[0], rng[1])]
    if site != "ALL":
        d = d[d["Launch Site"] == site]
    return px.scatter(d, x="Payload Mass (kg)", y="class",
                      color="Booster Version Category",
                      title="Charge utile vs réussite")

if __name__ == "__main__":
    app.run(debug=True)
