import requests
import pandas as pd
import plotly.express as px

iso = "PAN"
indicator = "IT.NET.USER.ZS"
start_year = 2000
end_year = 2024

url = (
    f"https://api.worldbank.org/v2/country/{iso}/indicator/{indicator}"
    f"?date={start_year}:{end_year}&format=json&per_page=2000"
)

print("Downloading data from:", url)
r = requests.get(url)
data = r.json()
rows = data[1]
years = []
values = []
if rows is not None:
    for item in rows:
        try:
            y = int(item.get("date"))
        except:
            continue
        v = item.get("value")
        years.append(y)
        values.append(v)

df = pd.DataFrame({"year": years, "internet_pct": values}).sort_values("year")

all_years = pd.DataFrame({"year": list(range(start_year, end_year + 1))})
df = all_years.merge(df, on="year", how="left")

print("Last rows (note 2024 may be NaN):")
print(df.tail())

title = f"Panamá – Usuarios de Internet (% de la población) {start_year}-{end_year}"
fig = px.line(
    df,
    x="year",
    y="internet_pct",
    markers=True,
    title=title,
    labels={"year": "Año", "internet_pct": "% de la población"},
)
fig.update_traces(connectgaps=False)
fig.update_layout(template="plotly_white")
fig.update_xaxes(range=[start_year, end_year])
fig.update_yaxes(range=[0, 100], ticksuffix="%")

fig.add_vline(x=end_year, line_dash="dot", line_color="gray", opacity=0.6)
fig.add_annotation(
    x=end_year, xref="x", y=1.02, yref="paper",
    text=f"{end_year}: sin dato (World Bank)",
    showarrow=False, font=dict(size=12, color="gray"), align="left"
)

fig.add_annotation(
    text="Fuente: World Bank (IT.NET.USER.ZS)",
    xref="paper", yref="paper", x=0, y=-0.16,
    showarrow=False, font=dict(size=12, color="gray")
)

fig.show()
fig.write_html("Panama Internet Growth 2000-2024.html", include_plotlyjs="cdn")
print("Done! Panama_Internet_Growth_2000-2024.html")
