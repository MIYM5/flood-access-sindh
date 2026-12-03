import pandas as pd, numpy as np, textwrap, os
OK = dict(blue="0072B2", orange="E69F00", green="009E73", red="D55E00", purple="CC79A7", sky="56B4E9", yellow="F0E442", grey="7F7F7F")
pre = r"""% Shared style for all figures (Okabe-Ito colour-blind-safe palette)
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usepgfplotslibrary{groupplots,fillbetween,colormaps}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,fit,backgrounds,calc}
""" + "\n".join(rf"\definecolor{{ok{k}}}{{HTML}}{{{v}}}" for k, v in OK.items()) + r"""
\pgfplotsset{every axis/.append style={font=\footnotesize, tick style={black!60}, axis line style={black!60},
  grid style={black!12, line width=0.3pt}, legend style={draw=none, fill=none, font=\scriptsize}, label style={font=\footnotesize}}}
"""
open("figstyle.tex", "w").write(pre)
F = {}

# ---------- F1 pipeline ----------
F["fig_pipeline"] = r"""\begin{tikzpicture}[node distance=4mm and 6mm, font=\scriptsize, execute at begin node={\hyphenpenalty=10000},
  box/.style={draw=black!55, rounded corners=2pt, align=center, minimum height=9mm, text width=28mm, fill=white},
  dbox/.style={box, fill=okblue!10, draw=okblue!70},
  pbox/.style={box, fill=okorange!12, draw=okorange!80},
  obox/.style={box, fill=okgreen!12, draw=okgreen!80},
  arr/.style={-{Stealth[length=2mm]}, black!60, line width=0.5pt}]
% column 1: open data
\node[dbox] (gfm) {Copernicus GFM\\(EODC STAC, 20\,m)};
\node[dbox, below=of gfm] (s1) {Sentinel-1 GRD\\(own change detection)};
\node[dbox, below=of s1] (ghsl) {GHSL built-up\\(urban cores)};
\node[dbox, below=of ghsl] (osm) {OSM roads +\\HDX facilities};
\node[dbox, below=of osm] (pop) {WorldPop, COD-AB,\\terrain};
\node[dbox, below=of pop] (met) {IMERG rainfall,\\GloFAS discharge};
% column 2: label construction
\node[pbox, right=of s1] (fuse) {Three-source fusion\\GFM $\rightarrow$ SAR $\rightarrow$ unknown};
\node[pbox, below=of fuse] (rules) {Hold 12\,d, June baseline,\\recurrent-water mask};
\node[pbox, below=of rules] (route) {Road removal, routing,\\travel time and 2SFCA};
\node[obox, below=of route] (lab) {Onset labels\\4 scenarios $\times$ 3 events};
% column 3: learning
\node[pbox, right=of fuse] (feat) {30 features: state, rain,\\static, neighbourhood, river};
\node[pbox, below=of feat] (models) {Gradient boosting (central)\\MLP: FedAvg, FedProx};
\node[pbox, below=of models] (eval) {E1--E12: cross-event, strict,\\AoA, equity, SHAP, validation};
\node[obox, below=of eval] (warn) {Ranked early warning\\per district, 0--12\,d};
\draw[arr] (gfm.east) -- ++(3mm,0) |- (fuse.west);
\draw[arr] (s1) -- (fuse);
\draw[arr] (ghsl.east) -- ++(3mm,0) |- (fuse.west);
\draw[arr] (osm.east) -- ++(3mm,0) |- (route.west);
\draw[arr] (pop.east) -- ++(3mm,0) |- (route.west);
\draw[arr] (fuse) -- (rules); \draw[arr] (rules) -- (route); \draw[arr] (route) -- (lab);
\coordinate (bus) at ($(lab.east)+(3mm,0)$);
\draw[arr] (met.east) -- (met.east -| bus) -- (bus |- feat.west) -- (feat.west);
\draw[black!60, line width=0.5pt] (lab.east) -- (bus |- lab.east);
\draw[arr] (feat) -- (models); \draw[arr] (models) -- (eval); \draw[arr] (eval) -- (warn);
\begin{scope}[on background layer]
\node[fit=(gfm)(met), draw=okblue!40, dashed, rounded corners, inner sep=2.5mm, label={[font=\scriptsize\bfseries]above:Open data}] {};
\node[fit=(fuse)(lab), draw=okorange!50, dashed, rounded corners, inner sep=2.5mm, label={[font=\scriptsize\bfseries]above:Labels (Section 3)}] {};
\node[fit=(feat)(warn), draw=okgreen!50, dashed, rounded corners, inner sep=2.5mm, label={[font=\scriptsize\bfseries]above:Forecasting (Sections 4--6)}] {};
\end{scope}
\end{tikzpicture}"""

# ---------- F2 timelines ----------
gfm = {2022: [25,30,31,49,62,97,297,782,1307,3759,1653,3185,2608,13796,9590,14916,8142,9789,5168,7190,3882,5778,3208,4794,2750,3583],
       2024: [174,238,159,287,213,236,172,371,280,684,2261,1610,1652,6931,2096,4723,1251,1361,635,763,492,619,349,581,308,474],
       2025: [406,623,374,598,613,978,963,1669,1829,2201,1649,1808,895,1958,2235,2144,1463,3148,3040,2648,1322,1358,934,1051,710,929]}
cut = {2022: [0,0,0,0,0,.329,.462,1.323,2.427,9.796,5.106,9.138,10.500,43.347,42.852,43.538,38.601,30.530,23.579,21.922,16.217,17.473,13.040,14.709,11.709,9.891],
       2024: [0,0,0,0,0,.112,.114,.439,.740,.992,8.930,5.993,5.798,23.114,11.281,10.728,5.158,2.680,1.587,1.239,1.707,1.382,.984,1.414,.797,.937],
       2025: [0,0,0,0,0,1.468,1.907,4.406,7.375,9.007,5.503,8.586,2.146,5.487,5.987,5.835,3.963,6.812,7.384,6.589,3.291,2.624,2.161,1.382,1.408,1.207]}
sar = {2022: [0,0,0,0,0,.507,.704,1.690,3.300,6.123,5.219,6.891,9.035,34.944,38.103,37.818,33.375,27.739,22.653,20.133,16.843,16.707,13.720,12.609,11.135,11.244],
       2024: [0,0,0,0,0,.332,.389,1.582,2.334,2.568,7.693,4.177,5.559,14.817,7.901,7.541,4.316,2.682,1.974,1.857,1.727,1.569,1.569,1.712,1.317,1.338],
       2025: [0,0,0,0,0,1.174,.547,2.827,1.781,4.247,3.530,3.825,1.758,3.640,4.603,4.180,2.894,3.693,5.949,5.344,1.439,1.397,1.314,1.122,.779,.875]}
x = [6*i + 3 for i in range(26)]  # mid-window day since 1 June
def coords(v): return " ".join(f"({a},{b})" for a, b in zip(x, v))
months = r"xtick={0,30,61,92,122}, xticklabels={1 Jun,1 Jul,1 Aug,1 Sep,1 Oct}, xmin=0, xmax=156"
gp = []
for j, yr in enumerate((2022, 2024, 2025)):
    gp.append(rf"""\nextgroupplot[title={{{yr}}}, {months}, xticklabels={{}}, ymin=0, ymax=16, {"ylabel={Flooded (10$^3$\,km$^2$)}, ylabel style={yshift=-1mm}," if j==0 else "yticklabels={},"} ybar, bar width=2.4pt]
\addplot[fill=okblue!70, draw=none] coordinates {{{coords([g/1000 for g in gfm[yr]])}}};""")
for j, yr in enumerate((2022, 2024, 2025)):
    leg = r"\legend{Main labels, Own SAR only}" if j == 1 else ""
    gp.append(rf"""\nextgroupplot[{months}, ymin=0, ymax=46, {"ylabel={Cut off (\% of pop.)}, ylabel style={yshift=-1mm}," if j==0 else "yticklabels={},"} grid=major{", legend pos=north east" if j==1 else ""}]
\addplot[okred, line width=1pt, mark=*, mark size=0.8pt] coordinates {{{coords(cut[yr])}}};
\addplot[okgrey, dashed, line width=0.8pt] coordinates {{{coords(sar[yr])}}};
{leg}""")
F["fig_timelines"] = r"""\begin{tikzpicture}
\begin{groupplot}[group style={group size=3 by 2, horizontal sep=4mm, vertical sep=4mm}, width=0.38\textwidth, height=4.2cm, xticklabel style={rotate=0}]
""" + "\n".join(gp) + "\n\\end{groupplot}\n\\end{tikzpicture}"

# ---------- F3 E1 interval plot ----------
E1 = {"Full (30 features)": {2022: (.850, .797, .905), 2024: (.851, .719, .937), 2025: (.847, .800, .898)},
      "Base (15 features)": {2022: (.844, .805, .882), 2024: (.906, .846, .946), 2025: (.852, .818, .893)},
      "GraphSAGE (base)": {2022: (.761, .670, .820), 2024: (.878, .781, .947), 2025: (.855, .821, .893)},
      "Flood-proximity heuristic": {2022: (.700, .632, .766), 2024: (.729, .639, .800), 2025: (.760, .688, .809)}}
cols = ["okblue", "okgreen", "okpurple", "okgrey"]; marks = ["*", "square*", "diamond*", "triangle*"]
pl = []
for (name, d), c, m, off in zip(E1.items(), cols, marks, (-0.27, -0.09, 0.09, 0.27)):
    pts = " ".join(f"({v[0]},{i+1+off}) -= ({v[0]-v[1]:.3f},0) += ({v[2]-v[0]:.3f},0)" for i, (yr, v) in enumerate(sorted(d.items())))
    pl.append(rf"\addplot[{c}, mark={m}, mark size=1.6pt, only marks, error bars/.cd, x dir=both, x explicit, error bar style={{line width=0.7pt}}] coordinates {{{pts}}};" + "\n" + rf"\addlegendentry{{{name}}}")
F["fig_e1"] = r"""\begin{tikzpicture}
\begin{axis}[width=0.62\textwidth, height=5.4cm, xmin=0.6, xmax=1.0, ymin=0.5, ymax=3.5, ytick={1,2,3}, yticklabels={2022,2024,2025},
  y dir=reverse, xlabel={AUC on the held-out event (95\% block-bootstrap interval)}, ylabel={Held-out event}, xmajorgrids,
  legend pos=outer north east, legend cell align=left]
""" + "\n".join(pl) + "\n\\end{axis}\n\\end{tikzpicture}"

# ---------- F4 E2 heatmap ----------
dist = ["Kashmore","Shikarpur","Jacobabad","Larkana","Kambar Shahdad Kot","Dadu","Sukkur","Khairpur","Naushahro Feroze"]
E2 = [[.847,.827,.736],[.752,.860,.841],[.757,.802,.781],[.829,.837,.786],[.772,.753,.840],[.774,.850,.808],[.900,.904,.865],[.855,.899,.876],[.865,.863,.917]]
cells = []
for i, row in enumerate(E2):
    for j, v in enumerate(row):
        cells.append(f"({j},{i}) [{v}]")
nodes = "\n".join(rf"\node[font=\scriptsize, text={'white' if v>0.87 else 'black'}] at (axis cs:{j},{i}) {{{v:.3f}}};" for i, row in enumerate(E2) for j, v in enumerate(row))
F["fig_e2"] = r"""\begin{tikzpicture}
\begin{axis}[width=7cm, height=8.4cm, enlargelimits=false, axis on top, xtick={0,1,2}, xticklabels={2022,2024,2025},
  ytick={0,...,8}, yticklabels={""" + ",".join(dist) + r"""}, y dir=reverse, xlabel={Held-out event}, tick style={draw=none},
  colormap={okb}{color=(white) color=(okblue!35) color=(okblue)}, point meta min=0.70, point meta max=0.95,
  colorbar, colorbar style={ylabel={AUC}, width=2.5mm, ytick={0.70,0.75,0.80,0.85,0.90,0.95}, yticklabel style={font=\scriptsize}}]
\addplot[matrix plot*, mesh/cols=3, point meta=explicit] coordinates {""" + " ".join(cells) + r"""};
""" + nodes + "\n\\end{axis}\n\\end{tikzpicture}"

# ---------- F5 E6 federated ----------
seen = {"Local MLP": [.700,.821,.771], "FedAvg": [.788,.839,.811], "FedProx": [.776,.851,.825], "Central MLP": [.718,.797,.762], "Central GB": [.837,.852,.841]}
unseen = {"FedAvg": [.752,.811,.782], "Central MLP": [.716,.746,.736], "Heuristic": [.692,.737,.763]}
cs = {"Local MLP": "okgrey!60", "FedAvg": "okblue", "FedProx": "oksky", "Central MLP": "okorange", "Central GB": "okgreen", "Heuristic": "okgrey"}
def bars(d):
    return "\n".join(rf"\addplot[fill={cs[k]}, draw=none] coordinates {{(2022,{v[0]}) (2024,{v[1]}) (2025,{v[2]})}};\addlegendentry{{{k}}}" for k, v in d.items())
F["fig_e6"] = r"""\begin{tikzpicture}
\begin{groupplot}[group style={group size=2 by 1, horizontal sep=14mm}, ybar, ymin=0.65, ymax=0.88, height=5.2cm,
  symbolic x coords={2022,2024,2025}, xtick=data, ymajorgrids, enlarge x limits=0.25, ylabel={Mean AUC over districts}, area legend, legend style={at={(0.5,1.02)}, anchor=south, legend columns=3}]
\nextgroupplot[title={Seen clients (in the federation)}, width=0.56\textwidth, bar width=5pt, title style={yshift=6mm}]
""" + bars(seen) + r"""
\nextgroupplot[title={Unseen clients (left out)}, width=0.42\textwidth, bar width=6pt, title style={yshift=6mm}]
""" + bars(unseen) + "\n\\end{groupplot}\n\\end{tikzpicture}"

# ---------- F6 equity ----------
Q = ["Q1","Q2","Q3","Q4","Q5"]
onset = {2022: [6.1,5.0,4.6,3.4,1.0], 2024: [3.0,2.2,2.0,1.2,0.2], 2025: [2.8,2.1,1.8,1.4,0.3]}
recall = {2022: [.44,.40,.36,.31,.21], 2024: [.51,.49,.43,.39,.29], 2025: [.59,.59,.55,.51,.29]}
auc = {2022: [.817,.834,.843,.869,.928], 2024: [.830,.842,.834,.868,.922], 2025: [.806,.845,.855,.867,.874]}
ec = {2022: ("okred", "*"), 2024: ("okorange", "square*"), 2025: ("okblue", "triangle*")}
def lines(d, legend=False):
    out = []
    for yr, v in d.items():
        c, m = ec[yr]
        out.append(rf"\addplot[{c}, mark={m}, line width=0.9pt, mark size=1.6pt] coordinates {{{' '.join(f'({i+1},{a})' for i, a in enumerate(v))}}};" + (rf"\addlegendentry{{{yr}}}" if legend else ""))
    return "\n".join(out)
qt = r"xtick={1,...,5}, xticklabels={Q1\\(poorest),Q2,Q3,Q4,Q5\\(richest)}, xticklabel style={align=center, font=\scriptsize}, xmin=0.7, xmax=5.3"
F["fig_equity"] = r"""\begin{tikzpicture}
\begin{groupplot}[group style={group size=3 by 1, horizontal sep=13mm}, width=0.34\textwidth, height=4.8cm, ymajorgrids, """ + qt + r"""]
\nextgroupplot[title={(a) Onset rate}, ylabel={Population with an onset (\%)}, ymin=0, legend pos=north east]
""" + lines(onset, True) + r"""
\nextgroupplot[title={(b) Recall at 10\% alert budget}, ylabel={Share of affected people warned}, ymin=0, ymax=0.7]
""" + lines(recall) + r"""
\nextgroupplot[title={(c) Discrimination within group}, ylabel={AUC}, ymin=0.78, ymax=0.95]
""" + lines(auc) + "\n\\end{groupplot}\n\\end{tikzpicture}"

# ---------- F7 SHAP groups ----------
shap = {"State": [30.9,29.7,24.4], "Rainfall": [25.8,23.7,22.4], "Neighbourhood": [20.1,21.1,23.3], "Hydrological": [12.4,13.7,18.8], "Static": [10.9,11.8,11.0]}
sc = {"State": "okred", "Rainfall": "okblue", "Neighbourhood": "okorange", "Hydrological": "okgreen", "Static": "okgrey!60"}
F["fig_shap"] = r"""\begin{tikzpicture}
\begin{axis}[xbar stacked, width=0.8\textwidth, height=3.9cm, xmin=0, xmax=100, bar width=9pt, ytick={1,2,3}, yticklabels={2022,2024,2025},
  y dir=reverse, ymin=0.4, ymax=3.6, xlabel={Share of total mean $|$SHAP$|$ (\%)}, legend style={at={(0.5,1.03)}, anchor=south, legend columns=5}, xmajorgrids,
  nodes near coords={\pgfmathprintnumber[fixed, fixed zerofill, precision=1]{\pgfplotspointmeta}}, clip=false, nodes near coords style={font=\tiny, color=white}, point meta=explicit]
""" + "\n".join(rf"\addplot[fill={sc[k]}, draw=white, line width=0.4pt] coordinates {{({v[0]},1) [{v[0]}] ({v[1]},2) [{v[1]}] ({v[2]},3) [{v[2]}]}};\addlegendentry{{{k}}}" for k, v in shap.items()) + "\n\\end{axis}\n\\end{tikzpicture}"

# ---------- F8 robustness (thresholds and early warning) ----------
F["fig_robust"] = r"""\begin{tikzpicture}
\begin{groupplot}[group style={group size=2 by 1, horizontal sep=16mm}, width=0.46\textwidth, height=4.8cm, ymajorgrids]
\nextgroupplot[title={(a) Cut-off threshold}, xlabel={Threshold (min)}, ylabel={AUC (base model)}, xtick={30,60,90,120}, ymin=0.65, ymax=0.95, legend style={at={(0.5,-0.3)}, anchor=north, legend columns=4}]
\addplot[okred, mark=*, line width=0.9pt] coordinates {(30,0.866) (60,0.844) (90,0.833) (120,0.822)};\addlegendentry{2022}
\addplot[okorange, mark=square*, line width=0.9pt] coordinates {(30,0.903) (60,0.906) (90,0.906) (120,0.898)};\addlegendentry{2024}
\addplot[okblue, mark=triangle*, line width=0.9pt] coordinates {(30,0.856) (60,0.852) (90,0.852) (120,0.851)};\addlegendentry{2025}
\addplot[okgrey, dashed, mark=o, line width=0.7pt] coordinates {(30,0.710) (60,0.700) (90,0.697) (120,0.698)};\addlegendentry{Heuristic 2022}
\nextgroupplot[title={(b) Early warning at 10\% budget}, ybar, bar width=7pt, symbolic x coords={2022,2024,2025}, xtick=data, enlarge x limits=0.3,
  ylabel={Affected population warned}, ymin=0, ymax=0.8, area legend, legend style={at={(0.5,-0.18)}, anchor=north, legend columns=3}]
\addplot[fill=okblue, draw=none] coordinates {(2022,0.376) (2024,0.465) (2025,0.560)};\addlegendentry{1 window ahead}
\addplot[fill=oksky, draw=none] coordinates {(2022,0.193) (2024,0.290) (2025,0.242)};\addlegendentry{2 windows ahead}
\addplot[fill=okgreen, draw=none] coordinates {(2022,0.473) (2024,0.597) (2025,0.661)};\addlegendentry{Either}
\end{groupplot}
\end{tikzpicture}"""

caps = {
 "fig_pipeline": "Workflow of the study: open data (left), construction of the access labels (centre) and forecasting and evaluation (right).",
 "fig_timelines": "Flooded area mapped by GFM (top) and share of the nine-district population newly cut off from care (bottom) in each 6-day window of the three events. The dashed line uses the own Sentinel-1 labels instead of the main labels.",
 "fig_e1": "Leave-one-event-out performance at a lead of one window (0--6 days). Points are AUC on the held-out event; bars are 95\\% block-bootstrap intervals over test windows.",
 "fig_e2": "Strict test: AUC of the full model for each district when both the district and the event are held out of training.",
 "fig_e6": "Federated learning across the nine district clients: mean AUC over districts and three seeds, for districts inside the federation (left) and districts left out of it (right). GB: gradient boosting.",
 "fig_equity": "Equity audit of the full model by wealth quintile of the Relative Wealth Index: (a) onset rate, (b) share of affected people warned under a 10\\% alert budget, (c) AUC within each quintile.",
 "fig_shap": "Share of the total mean absolute SHAP value contributed by each feature group in the three leave-one-event-out models.",
 "fig_robust": "Robustness: (a) AUC of the base model for cut-off thresholds of 30--120 min; (b) share of the population facing an onset that is flagged one window ahead, two windows ahead or in either window under a 10\\% alert budget.",
}
os.makedirs("tex", exist_ok=True)
for k, v in F.items(): open(f"tex/{k}.tex", "w").write(v + "\n")
body = "\n".join(rf"""\begin{{figure}}[!htbp]\centering
\input{{tex/{k}.tex}}
\caption{{{caps[k]}}}\label{{{k}}}
\end{{figure}}
\clearpage""" for k in F)
open("figures_preview.tex", "w").write(r"""\documentclass[10pt]{article}
\usepackage[a4paper, margin=18mm]{geometry}
\usepackage[T1]{fontenc}\usepackage{lmodern}
\input{figstyle.tex}
\begin{document}
""" + body + "\n\\end{document}\n")
print("ok", list(F))
