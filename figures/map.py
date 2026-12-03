import pandas as pd, numpy as np, shapely
df = pd.read_csv("map_points.csv")
peak = {"Kashmore":25.2,"Shikarpur":66.3,"Jacobabad":78.4,"Larkana":59.6,"Kambar Shahdad Kot":84.0,"Dadu":57.6,"Sukkur":21.1,"Khairpur":27.8,"Naushahro Feroze":33.7}
short = {"Kambar Shahdad Kot":"Kambar\\\\Shahdad Kot","Naushahro Feroze":"Naushahro\\\\Feroze"}
# crop to northern/central Sindh around the study area
st = df[df.study == 1]
xmin, xmax = st.x_km.min() - 60, st.x_km.max() + 40; ymin, ymax = st.y_km.min() - 70, st.y_km.max() + 25
S = 1/40.0   # cm per km
X = lambda x: (x - xmin) * S; Y = lambda y: (y - ymin) * S
def col(v):  # white -> okblue -> dark navy, sequential
    t = min(max(v / 90, 0), 1)
    return f"okblue!{int(12 + t / 0.6 * 88)}" if t < 0.6 else f"okblue!{int(100 - (t - 0.6) / 0.4 * 50)}!black"
out = [r"\begin{tikzpicture}[font=\scriptsize]",
       rf"\clip (0,0) rectangle ({X(xmax):.2f},{Y(ymax):.2f});",
       rf"\fill[black!3] (0,0) rectangle ({X(xmax):.2f},{Y(ymax):.2f});"]
labels = []
for (d, part), g in df.groupby(["district", "part"], sort=False):
    pts = " -- ".join(f"({X(x):.2f},{Y(y):.2f})" for x, y in zip(g.x_km, g.y_km))
    if g.study.iloc[0]:
        out.append(rf"\filldraw[fill={col(peak[d])}, draw=black!70, line width=0.5pt] {pts} -- cycle;")
    else:
        out.append(rf"\filldraw[fill=white, draw=black!35, line width=0.3pt] {pts} -- cycle;")
for d, g in df[df.study == 1].groupby("district"):
    polys = [shapely.Polygon(list(zip(h.x_km, h.y_km))) for _, h in g.groupby("part") if len(h) >= 4]
    p = max(polys, key=lambda q: q.area).representative_point()
    txt = short.get(d, d)
    tc = "white" if peak[d] > 45 else "black"
    labels.append(rf"\node[align=center, text={tc}, font=\tiny\bfseries] at ({X(p.x):.2f},{Y(p.y):.2f}) {{{txt}\\{peak[d]:.0f}\%}};")
out += labels
# neighbouring-province labels (approximate positions inside the crop)
out.append(rf"\node[black!45, font=\scriptsize\itshape] at ({X(xmin+45):.2f},{Y(ymax-30):.2f}) {{Balochistan}};")
out.append(rf"\node[black!45, font=\scriptsize\itshape] at ({X(xmax-60):.2f},{Y(ymax-15):.2f}) {{Punjab}};")
# scale bar and north arrow
x0, y0 = X(xmax) - 3.0, 0.4
out.append(rf"\draw[line width=1pt] ({x0:.2f},{y0}) -- ({x0+100*S:.2f},{y0}); \node[above] at ({x0+50*S:.2f},{y0}) {{100 km}};")
out.append(rf"\draw[-{{Stealth[length=2.5mm]}}, line width=0.8pt] ({X(xmax)-0.5:.2f},{Y(ymax)-1.6:.2f}) -- ({X(xmax)-0.5:.2f},{Y(ymax)-0.6:.2f}) node[above] {{N}};")
# colour legend
lx, ly = 0.35, 0.35
for i, v in enumerate((10, 30, 50, 70, 90)):
    out.append(rf"\fill[{col(v)}] ({lx + i*0.55:.2f},{ly}) rectangle ({lx + (i+1)*0.55:.2f},{ly+0.28});")
out.append(rf"\draw[black!60] ({lx},{ly}) rectangle ({lx+2.75},{ly+0.28});")
out.append(rf"\node[anchor=south west, align=left] at ({lx-0.05},{ly+0.3}) {{Peak population newly cut off, 2022}};")
for i, v in enumerate((0, 20, 40, 60, 80, 100)):
    pass
out.append(rf"\node[anchor=north] at ({lx},{ly}) {{0\%}}; \node[anchor=north] at ({lx+2.75},{ly}) {{90\%}};")
out.append(r"\end{tikzpicture}")
open("tex/fig_map.tex", "w").write("\n".join(out) + "\n")
print("map size cm:", round(X(xmax),1), round(Y(ymax),1))
