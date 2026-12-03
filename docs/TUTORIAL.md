# Flood Access Study — A Beginner's Guide

A plain-language companion to the article and the code in this repository · December 2026

## 1. The big idea in one story

This study tries to tell a district health officer, a week or so in advance, which villages are about to be cut off from the nearest hospital by a flood.

Imagine Amina, who lives in a village near Jacobabad. She is eight months pregnant. On a normal day her husband drives her to the hospital in 35 minutes. In August 2022, rain fell for days and the Indus rose. One morning the road to the hospital was under water. The detour took more than two hours, and on some days there was no road at all. Nobody warned the family in time to move her to a relative's house near the hospital.

The study asks one practical question: **could we have known, six to twelve days earlier, that Amina's village was about to lose its road to the hospital?** If yes, the health officer could have moved pregnant women early, sent medicines to dialysis patients, or parked a boat and a mobile clinic nearby before the water arrived.

To answer it, the study does three things, the way a weather forecaster would:

1. **Look at the past from space.** Satellites photographed the floods of 2022, 2024 and 2025. We turned those photos into maps of where the water was, every six days.
2. **Measure what the water did to people.** For every small square of land (1 km by 1 km) we calculated how long it takes to drive to the nearest working hospital, before and during each flood. When that time jumps above 60 minutes, we say the square has been **cut off**.
3. **Teach a computer to see it coming.** We showed the computer the rain, the river level and the roads before each cut-off happened, and asked it to learn the warning signs. Then we tested it on a flood it had never seen, which is the real test of any forecast.

Two extra ideas make the work special. First, the computer can learn **without each district handing over its data** to one central office (this is called federated learning, explained in Section 2). Second, we checked whether the warnings are **fair to poor families**, who are hit hardest.

## 2. Key words, with everyday examples

Every technical word in the paper has a simple everyday meaning. Read this table once and the rest of the guide will make sense.

| Word in the paper | What it means | Everyday example |
| --- | --- | --- |
| Grid cell (1 km cell) | The map is cut into small squares, each 1 km by 1 km | Like squares on graph paper laid over Sindh; each square has its own population and travel time |
| Window (6-day window) | The monsoon season is cut into 26 slices of 6 days each | Like checking your water tank every six days instead of every minute |
| Travel time | Minutes needed to drive from a cell to the nearest working hospital | What Google Maps tells you before a trip |
| Cut off | Travel time above 60 minutes | When the bridge to the city is closed and the detour takes all morning |
| Onset | The moment a cell that could reach care becomes cut off | The day your street floods, not the days it stays flooded |
| Lead time | How far ahead the warning comes: 0–6 days (lead 1) or 6–12 days (lead 2) | A weather forecast for next week rather than for this afternoon |
| Satellite radar (Sentinel-1 SAR) | A satellite that sends radio waves and sees water even through clouds and at night | Like a bat using echoes; water is smooth, so it sends the echo away and looks dark |
| GFM | An official, daily European flood map made from that radar | A ready-made flood map, like buying bread instead of baking it |
| Feature | One piece of information the computer uses to decide | A doctor's clues: temperature, pulse, cough. Here: recent rain, river level, current travel time |
| Model | The rule the computer learns from examples | A student who has solved many past exam papers |
| Gradient boosting | A model made of many small decision trees, each fixing the mistakes of the last | A committee where each new member corrects what the previous one got wrong |
| Neural network (MLP) | A model of connected layers of simple calculators | Many people passing a message along, each adjusting it a little |
| Federated learning | Districts train one shared model without sending their raw data anywhere | Nine teachers each mark their own students' papers and share only their marking notes, never the papers |
| AUC | A score from 0.5 (coin toss) to 1.0 (perfect) for how well the model ranks risky cells above safe ones | If you pick one flooded and one safe village at random, AUC 0.85 means the model ranks the flooded one higher 85 times out of 100 |
| Average precision (AP) | How many of the top warnings were correct, on a rare event | Of the ten villages you warned, how many really lost their road |
| Heuristic | The simple rule of thumb the model must beat: "warn where water is already close" | Taking an umbrella only if it is already raining |
| Leave-one-event-out | Train on two floods, test on the third | Studying the 2022 and 2024 exam papers and sitting the 2025 one |
| Area of applicability | A check on whether today's situation looks like anything the model has seen | A driver trained in Karachi is warned before driving in snow |
| SHAP | A method that shows which features pushed a prediction up or down | A receipt that lists what made up your total bill |
| Equity audit | Checking whether the model works as well for poor as for rich areas | Checking that the school's free bus reaches the far villages too |
| Relative Wealth Index (RWI) | A public map of how rich or poor each small area is | A rough guide to which neighbourhoods are well-off |
| Quintile | One fifth of the people, sorted from poorest to richest | Splitting a class into five groups by height |

## 3. Platforms and tools, and why each one

Everything runs on free, public platforms, so anyone can repeat the work with a browser and a Google account. Think of it as a kitchen: some places supply the ingredients (data), one place is the stove (where code runs), and some places store and serve the finished dish.

| Platform | Role in the kitchen | What we used it for | Why this one |
| --- | --- | --- | --- |
| Google Colab | The stove | Runs the three Python notebooks in a browser | Free, nothing to install, a free GPU for the neural networks |
| Google Drive | The fridge | Keeps every intermediate file so a stopped run can resume | Colab connects to it directly; power cuts did not lose work |
| EODC STAC catalogue | Ingredient shop | Serves the official GFM flood maps, file by file | Free, no account; we read only the pixels inside our study box |
| Google Earth Engine | Ingredient warehouse | Rainfall (IMERG), population (WorldPop), terrain (SRTM, MERIT Hydro), surface water (JRC), urban areas (GHSL), Sentinel-1 radar | Petabytes of satellite data processed on Google's computers |
| Copernicus Early Warning Data Store | Ingredient shop | River discharge of the Indus (GloFAS) | The official European flood-forecasting archive |
| OpenStreetMap (Geofabrik) | Road atlas | The road network of Sindh | The only free, detailed road map for Pakistan |
| HDX (Humanitarian Data Exchange) | Notice board | District boundaries, health facilities, Relative Wealth Index, UNOSAT flood maps | Where UN agencies publish open data for emergencies |
| Malaria Atlas Project | A second opinion | A global map of travel time to healthcare | Lets us check our own travel times against a published one |
| GitHub | The recipe book | Stores the code and the result tables in public | Anyone can read, copy and rerun the recipe |
| Zenodo | The library | Freezes one copy of the GitHub repository forever, with a DOI | A DOI is a permanent address a journal can cite |
| LaTeX with TikZ/PGFPlots | The printing press | Writes the paper in the MDPI template and draws every figure as code | Figures stay sharp at any zoom and match the numbers exactly |

Inside Colab the code uses well-known Python libraries. Each one does one job:

- **numpy, pandas** — tables and arrays of numbers, like a programmable spreadsheet.
- **rasterio, geopandas, shapely** — reading maps: raster images (pixels) and shapes (roads, district borders).
- **scipy** — the shortest-path calculation for travel time.
- **scikit-learn** — the gradient-boosting and logistic-regression models.
- **PyTorch** — the neural networks, federated learning and the graph model.
- **shap** — the explanation of each prediction.
- **pystac-client, earthengine-api, cdsapi** — the "shopping bags" that fetch data from EODC, Earth Engine and Copernicus.

## 4. Step 1 — Seeing floods from space (notebook 01)

Notebook `01_GFM_flood_maps.ipynb` turns thousands of satellite images into one simple flood map for every 6-day window from June to October of 2022, 2023, 2024 and 2025.

**Why radar, not normal photos?** During the monsoon the sky is covered by clouds, so ordinary camera satellites see only white. Sentinel-1 sends its own radio waves and listens for the echo, like a bat. Rough land scatters the echo back to the satellite and looks bright. Calm water acts like a mirror and sends the echo away, so it looks dark. Dark patches that were not dark before the monsoon are new floodwater.

**Why GFM?** The European Copernicus service already runs three expert flood-detection methods on every Sentinel-1 image and publishes the result as GFM. Using it is like buying bread from a trusted bakery instead of baking our own. It also comes with an *exclusion mask* that marks places where radar cannot be trusted, such as city centres and steep slopes.

**What the code does, in plain words:**

1. Draws a box around the nine districts plus 15 km of margin, so that detours through neighbouring districts still count.
2. Asks the EODC catalogue for every GFM file touching that box in a 6-day window. It reads only the pixels inside the box, so nothing huge is downloaded.
3. Re-projects each file onto one common 50 m grid, like scaling every photo to the same size before stacking them.
4. Combines all images in the window: a pixel is *flooded* if any image saw water there, *dry* if images saw it but found no water, and *unknown* if no image could see it.
5. Saves one small map per window (codes 0 = unknown, 1 = dry, 2 = flooded) to Google Drive.

**Everyday example.** It is like a neighbourhood watch with several guards walking past your street at different times in a week. If any guard saw a puddle, you mark the street as wet for that week. If no guard walked past at all, you write "no information", not "dry". Keeping "unknown" separate from "dry" matters a lot later.

2023 is processed too, but only to learn which places are wet *every* monsoon (rice paddies, seasonal ponds). Those are removed later so that a rice field is not mistaken for a flood.

## 5. Step 2 — From flood maps to "who can reach a hospital?" (notebook 02)

Notebook `02_access_labels.ipynb` answers, for every 1 km square and every 6-day window: how long does it take to drive to the nearest working hospital, and has that just jumped above an hour?

### 5.1 Making the flood map trustworthy

One source is never complete, so the code combines three, in order of trust:

1. **GFM first** — the official map, used wherever it could see.
2. **Our own radar map** fills the gaps GFM leaves. A pixel counts as flooded when its radar echo is very weak (below −16 dB) and has dropped by more than 3 dB compared with the dry months of March–May of the same year.
3. **Unknown** stays unknown — mostly town centres, where buildings confuse radar.

Three clean-up rules follow, each with a daily-life reason:

- **Hold for 12 days.** The satellite passes only every 12 days, so a pixel keeps its last seen state for up to two windows. *Like assuming a road is still closed until someone reports it open.*
- **June baseline.** Water already present in June (ponds, canals) does not count as new flooding. *Like ignoring the puddle that is always outside your gate.*
- **Recurrent-water mask.** Places wet in at least half of the July–September windows of both 2023 and 2024 are rice paddies or seasonal lakes, not floods. *Like knowing the field next door is flooded on purpose for rice.*

### 5.2 Building the road network

The code downloads all OpenStreetMap roads and turns them into a network of junctions and road pieces, each with a speed: 100 km/h on a motorway, 60 on a primary road, 30 on a village road, 15 on a track. Every road piece is checked at small points along its length. **If at least 20% of its points, or at least three points, are flooded, that road piece is closed for that window.** A hospital whose site or access road is flooded is treated as closed too.

### 5.3 Measuring travel time

For each window the code runs a shortest-path search (Dijkstra's algorithm) from every open hospital outward along the open roads, like ripples spreading from stones dropped in water. Each square gets the time of the first ripple that reaches it, plus a short trip at 15 km/h from its centre to the nearest road. A square whose time goes above **60 minutes** is **cut off**. An **onset** is the moment a square that could reach care before the flood becomes cut off.

The code also computes a second, softer measure called **2SFCA accessibility**. It asks how much hospital service each person can reach, counting nearer hospitals more and sharing each hospital among everyone nearby who also needs it. *Like counting not just whether a shop is near, but how crowded it is.*

### 5.4 Four versions of the truth

Because town centres are never seen by radar, the code makes four sets of labels, called **scenarios**, so we can show the answer does not depend on one guess:

| Scenario | What we assume about unseen pixels | Daily-life version |
| --- | --- | --- |
| `opt` (main) | Passable | "No news is good news" |
| `nbr` | Copy the state of the surrounding area | "If my neighbours' street is flooded, mine probably is" |
| `pes` | Impassable | "Assume the worst" (too harsh: cuts 15% of people off even in dry June) |
| `sar` | Ignore GFM, use only our own radar map | "Ask a second, independent witness" |

The main result, `opt`, changes by at most 0.4 percentage points under `nbr`, so the conclusion is robust.

## 6. Step 3 — Teaching the computer to warn early (notebook 03)

Notebook `03_forecasting_experiments.ipynb` teaches a computer to say, at the end of each 6-day window, "this square will probably be cut off in the next window", and then tests how good that warning really is.

### 6.1 The clues the computer gets (features)

The computer only sees information that would really be available on the day of the warning. Nothing from the future is allowed in; that would be like seeing the exam answers.

| Group | Clues (30 in total) | Everyday version |
| --- | --- | --- |
| Static (5) | Normal travel time, normal access score, height above sea level, height above the nearest river (HAND), how often the place is under water in normal years | Where you live and how low your house is |
| Rain (4) | Rain in the last 3, 7, 14 and 30 days (IMERG) | How heavy the rain has been lately |
| State (6) | Current travel time and its change, share of the square and its surroundings under water now and its change, whether radar saw the area | How the roads look today, compared with last week |
| Neighbourhood (10) | Flooded share and cut-off share within 5, 15 and 30 km, and their changes | Whether villages around you are already in trouble |
| River (5) | How far above normal the Indus and the nearest river are, and how fast they are rising (GloFAS); distance to the river | Whether the big river is swelling upstream |

The study compares five nested clue sets, from "static + rain" (9 clues) to "full" (30 clues), to see which clues really help. The answer: rain and today's road state do most of the work. The extra neighbourhood and river clues help only when the river itself drives the flood.

### 6.2 The models

- **Gradient boosting (main model).** Hundreds of small "if-then" trees; each new tree fixes the errors of those before it. Settings: 300 trees, learning rate 0.05. Fast, accurate on tables, and easy to explain. *Like a committee that keeps refining its decision.*
- **Logistic regression (simple check).** One straight-line formula. If it did as well as the fancy model, the fancy model would not be needed. It came close only in 2022.
- **Neural network (MLP 64–32).** A small network of 4,097 numbers, light enough for a laptop in a district office. Used for federated learning.
- **GraphSAGE (graph model).** A neural network that passes messages between neighbouring squares along the map. It was tested to see if "learning from neighbours" helps. It did not add skill, so it is reported honestly as a negative result.

**Two practical tricks.** Onsets are rare (about 2–5% of cases), so the code keeps every onset but only a quarter of the non-onsets for training, and gives those four times the weight. It also weights squares by the square root of their population, so a crowded square counts more than an empty one, but not overwhelmingly.

### 6.3 Federated learning, step by step

Each of the nine districts is a **client**, like a branch office.

1. A central server sends the same starting model to all nine districts.
2. Each district trains it on its own data for one pass. Its data never leave the district.
3. Each district sends back only the updated model numbers: 16.4 kB, smaller than a WhatsApp photo.
4. The server averages the nine models, giving more weight to districts with more data (FedAvg). FedProx is the same, plus a gentle pull that stops any district drifting too far from the group.
5. Steps 1–4 repeat 40 times (rounds). Total traffic for the whole federation: 11.8 MB.

*Everyday example:* nine cooks improve one recipe. Each cooks it in their own kitchen with their own ingredients and sends back only notes like "a bit more salt". The head chef merges the notes and sends out the new recipe. Nobody ever ships their ingredients.

The surprise: the federated model beat models trained inside each district alone by about 0.05 AUC, and even beat a central model of the same size in two of three floods. Averaging across different districts stops the model from memorising one district's quirks.

## 7. The twelve experiments in plain words

Each experiment asks one honest question about the forecast, the way a careful buyer tests a used car before paying for it.

| No. | The question | How it was tested | Everyday version | Answer |
| --- | --- | --- | --- | --- |
| E1 | Does it work on a flood it has never seen? | Train on two floods, test on the third, three times | Practise on two past exam papers, sit the third | Yes: AUC about 0.85 in all three floods, well above the rule of thumb (0.70–0.76) |
| E2 | Does it work in a new district during a new flood? | Hide one district and one flood from training; 27 combinations | A new teacher in a new school, in a new year | Yes in 25 of 27 cases; mean AUC 0.82–0.84 |
| E3 | How much does an easy test flatter the model? | Test inside the same flood instead | Marking a student on questions they already practised | It overstates skill by 0.106 AUC, so easy tests mislead |
| E4 | When should we not trust it? | Area-of-applicability check: is today unlike anything seen before? | A driver warned before driving in snow | 62% of 2022 was unlike the training floods; accuracy dropped there (0.90 inside, 0.78 outside) |
| E5 | Do the guesses about unseen pixels change the answer? | Repeat E1 with the four label scenarios | Asking several witnesses the same question | No: AUC 0.82–0.88 in every scenario |
| E6 | Can districts learn together without sharing data? | Federated learning (FedAvg, FedProx) against local and central training | Nine cooks improving one recipe by sharing notes only | Yes: 0.81–0.82 AUC, about 0.05 better than each district alone |
| E7 | Is it fair to the poor? | Results split by wealth fifth and by town vs village | Checking the school bus reaches the far villages | Poorest fifth is cut off 6–15 times more often, and the model ranks them less accurately |
| E8 | Why does it warn? | SHAP explanations of each prediction | An itemised receipt for each warning | Current road state 24–31%, rain 22–26%, surroundings 20–23%, river 12–19% |
| E9 | Does a graph model that learns from neighbours help? | GraphSAGE with a pre-set stop rule | Trying an expensive new tool, with a rule to stop if it fails | No real gain; stopped as planned |
| E10 | Do the results survive changes? | Other cut-off times (30–120 min), no June windows, simpler model, calibration, early-warning recall | Shaking the table to see if anything falls | Yes: AUC 0.82–0.91; about half of affected people warned up to 12 days ahead |
| E11 | Are our travel times believable? | Compare with the Malaria Atlas Project global travel-time map | Checking your watch against the station clock | Close: 95% agreement on who is beyond 60 minutes |
| E12 | Are our flood maps believable? | Compare with UNOSAT flood maps made by UN analysts | A second doctor's opinion on an X-ray | Good for 2022 (CSI 0.69); weaker for scattered 2024 floods |

**AUC in one line:** 0.5 is a coin toss, 1.0 is perfect, 0.85 means the model ranks a soon-to-be-cut-off village above a safe one 85 times out of 100.

## 8. Every figure explained

All nine figures were drawn as LaTeX code (TikZ/PGFPlots), not pasted as pictures, so every number on them comes straight from the result tables. Each one is shown below, with how to read it, what it says and an everyday comparison.

### Figure 1 — Study area map

![Figure 1](tutorial_figures/fig_map.png)


**How to read it.** Each shape is a district of Sindh. The nine coloured ones are the study area. The darker the blue, the larger the share of people newly cut off from care at the worst moment of the 2022 flood; the number printed in each district is that share.

**What it says.** Kambar Shahdad Kot (84%) and Jacobabad (78%), on the right bank of the Indus, were hit hardest. Sukkur (21%) and Kashmore (25%) were hit least.

*Everyday example:* like a weather map where the darkest colour marks the heaviest rain.

### Figure 2 — Workflow of the study

![Figure 2](tutorial_figures/fig_pipeline.png)


**How to read it.** Three dashed boxes from left to right: open data, building the labels, forecasting. Arrows show what feeds what.

**What it says.** Seven public data sources feed the label builder. Flood maps are fused and cleaned, roads are cut, travel times computed, and onset labels produced for four scenarios and three floods. Those labels, plus rainfall and river data, train the models. The twelve experiments test them, and the end product is a ranked early-warning list for each district, 0–12 days ahead.

*Everyday example:* a recipe card: ingredients on the left, cooking steps in the middle, the finished dish on the right.

### Figure 3 — Flood and access timelines

![Figure 3](tutorial_figures/fig_timelines.png)


**How to read it.** One column per year. The top row shows blue bars: thousands of km² under water in each 6-day window. The bottom row shows the share of people newly cut off (orange line, main labels) and the same using only our own radar (grey dashed line).

**What it says.** 2022 was enormous: about 15,000 km² flooded and over 40% of people cut off at the end of August. 2024 had one sharp storm spike around 18 August (23%). 2025 was smaller and spread out (about 9%). The two lines nearly overlap, so the result does not depend on one flood product.

*Everyday example:* a hospital fever chart, with the temperature rising and falling day by day.

### Figure 4 — Does it work on a new flood? (E1)

![Figure 4](tutorial_figures/fig_e1.png)


**How to read it.** Each row group is one held-out flood. Each dot is a model's AUC on that flood; the horizontal line through it is the 95% uncertainty range. Further right is better.

**What it says.** The full model (blue circle) and the base model (green square) sit around 0.85 in every flood. The simple rule of thumb (grey triangle) sits around 0.70–0.76, clearly to the left. The graph model (pink diamond) is no better than the base model.

*Everyday example:* each line is like a student's exam score with a margin of error; the learned model scores higher than guessing from where the water already is.

### Figure 5 — New district in a new flood (E2)

![Figure 5](tutorial_figures/fig_e2.png)


**How to read it.** A grid: districts down the side, floods across the top. Each box shows the AUC when that district and that flood were both hidden from training. Darker blue means better.

**What it says.** Most boxes are between 0.75 and 0.92. The left-bank districts (Sukkur, Khairpur, Naushahro Feroze) are the darkest, so easiest to predict. The weakest boxes are Kashmore in 2025 (0.736), Shikarpur in 2022 (0.752) and Kambar Shahdad Kot in 2024 (0.753).

*Everyday example:* a school report card, one row per student, one column per subject.

### Figure 6 — Federated learning (E6)

![Figure 6](tutorial_figures/fig_e6.png)


**How to read it.** Left panel: districts that took part in training. Right panel: districts left out of the federation. Each bar is a mean AUC; taller is better.

**What it says.** On the left, FedAvg and FedProx (blues) beat the district-alone models (light grey) every time and usually beat the central network of the same size (orange). Central gradient boosting (green) stays highest, the small price of keeping data local. On the right, even districts that never joined still get a better forecast than the rule of thumb.

*Everyday example:* students in a study group (blue) do better than students revising alone (grey).

### Figure 7 — Equity audit (E7)

![Figure 7](tutorial_figures/fig_equity.png)


**How to read it.** Three panels, each with the population split into five wealth groups, from Q1 (poorest) to Q5 (richest), one line per flood.

**What it says.** (a) The poorest fifth loses access far more often: 6.1% versus 1.0% in 2022. (b) Under a fixed budget of alerts, more poor people are warned, simply because more of them are affected. (c) But the model separates risky from safe squares less well among the poor (AUC 0.81–0.83) than among the rich (0.87–0.93).

*Everyday example:* a free bus that stops most often in poor areas, but whose timetable there is less reliable.

### Figure 8 — What drives the warnings (E8)

![Figure 8](tutorial_figures/fig_shap.png)


**How to read it.** One bar per flood, split into coloured pieces that add up to 100%. Each piece is how much one group of clues contributed to the predictions.

**What it says.** Today's road state (about 24–31%) and recent rain (22–26%) carry most of the weight. The river group grows from 12% in 2022 to 19% in 2025, matching the fact that 2025 was a river-driven flood.

*Everyday example:* a pie chart of your monthly spending, showing where most of the money goes.

### Figure 9 — Robustness and early warning (E10)

![Figure 9](tutorial_figures/fig_robust.png)


**How to read it.** (a) AUC of the base model when the cut-off is set to 30, 60, 90 or 120 minutes; the dashed grey line is the rule of thumb. (b) The share of affected people warned one window ahead, two windows ahead, or in either, under the 10% alert budget.

**What it says.** (a) The lines stay flat at about 0.82–0.91, so the 60-minute choice does not drive the result. (b) About 38–56% are warned one window ahead and 47–66% in either window: roughly half the people at risk get up to 12 days' notice.

*Everyday example:* (a) a scale that gives the same reading whether you stand still or shift your weight; (b) how many neighbours got your message a day or two before the storm.

## 9. Every table explained

The manuscript has 16 tables (numbered as in the MDPI LaTeX version). Each holds one piece of the story.

| Table | What it holds | How to read it | The one message |
| --- | --- | --- | --- |
| 1 | Earlier studies compared with this one | One row per study; columns tick what each did (forecasting, federated learning, several floods…) | No earlier study forecasts access loss across several floods with federated learning |
| 2 | The three floods | One row per year: driver, worst week, flooded area, river anomaly | 2022 was the largest (14,916 km²); 2025 had the highest river surge |
| 3 | Data sources | One row per ingredient, with its provider and resolution | Everything is public and free |
| 4 | Who labelled each road point | Share labelled by GFM, filled by our radar, never seen, per district | GFM covers 71–97%; only 1–9% stays unknown |
| 5 | The four label scenarios | How unseen pixels are treated in `opt`, `nbr`, `pes`, `sar` | Several "versions of the truth" to test the result |
| 6 | Peak share cut off, by district and flood | Percent of each district's people newly cut off at its worst window | Kambar Shahdad Kot 84% in 2022; all nine districts together 43.5% |
| 7 | The 30 clues (features) | Grouped as state, rain, static, neighbourhood, river | Only information available on the day of the warning |
| 8 | The experiment plan | One row per core experiment (E1–E6) with its question and design | Every test holds out whole floods |
| 9 | E1 results | AUC and AP with uncertainty ranges, per held-out flood | About 0.85 AUC every time, beating the rule of thumb |
| 10 | E2 results | AUC per district per flood when both are unseen | Wins in 25 of 27 cases |
| 11 | E6 federated learning | Mean AUC and AP for local, FedAvg, FedProx, central models | Federated beats district-alone by about 0.05 |
| 12 | E7 equity | Onset rate, recall and AUC per wealth fifth and urban/rural | The poorest face 6–15 times the risk |
| 13 | E8 SHAP shares | Percent contribution of each clue group, per flood | Road state and rain matter most |
| 14 | E9 graph model | GraphSAGE against the plain network and gradient boosting | The graph adds no real skill |
| 15 | E10 robustness | AUC under other thresholds, no-June windows, unweighted scores | The conclusions do not move |
| 16 | E12 UNOSAT check | Agreement of our flood maps with UN-analyst maps, by sensor | Good for the 2022 Sentinel-2 map (CSI 0.69, few false alarms) |

**Reading AUC and AP numbers in the tables.** A value such as `0.850 [0.797, 0.905]` means: best estimate 0.850, and we are 95% sure the true value lies between 0.797 and 0.905. The range comes from re-sampling the test weeks many times (a *block bootstrap*), like re-counting votes in random batches to see how stable the result is.

## 10. How everything connects, and why each choice was made

The whole study is one chain: each step's output is the next step's input, exactly as Figure 2 draws it.

1. **Notebook 01** reads GFM from EODC and saves one flood map per 6-day window to Google Drive (`flood_access_pilot/gfm/`).
2. **Notebook 02** loads those maps, adds our own radar map, rainfall, terrain, population, roads and hospitals from Earth Engine, OpenStreetMap and HDX. It writes the travel times, the onset labels for four scenarios and one compact input file, `model_inputs_x1_fd59ee.npz`, to `flood_access_pilot/v4/`. The tag `x1_fd59ee` is a fingerprint of all settings: change any setting and the tag changes, so old and new results never get mixed up.
3. **Notebook 03** loads that input file plus GloFAS river data, trains the models, runs E1–E12 and saves every result table to `flood_access_pilot/v5/`.
4. **The figure scripts** (`gen.py`, `map.py`) take the numbers from those tables and write the nine TikZ figures.
5. **The manuscript** (MDPI LaTeX) includes those figures and quotes the same tables. Every number was cross-checked against the notebook outputs.
6. **GitHub** stores the notebooks, figure code and result tables; **Zenodo** freezes that exact version with DOI 10.5281/zenodo.24774974, which the paper cites.

If you change something early in the chain, for example the 60-minute threshold, everything downstream must be rerun. The caching on Google Drive makes that cheap: finished steps are reused.

### Why each choice

| Choice | Why | Everyday reason |
| --- | --- | --- |
| Only public data | Anyone can check or repeat the work; district offices can use it without buying anything | A recipe that uses only ingredients from the local market |
| 6-day windows | The radar satellite passes every 6–12 days, so finer steps would be mostly empty | No point checking the post box every hour if the postman comes weekly |
| 1 km squares | Fine enough to see villages, coarse enough to run on Colab | A city map, not a satellite photo of every house |
| 60-minute cut-off | A common benchmark for timely access to emergency and obstetric care; results hold from 30 to 120 minutes | The "golden hour" idea in emergencies |
| Forecast the *onset* | The useful warning is the moment access is lost, not the days it stays lost | You need the alarm before the fire, not during it |
| Test on unseen floods | A real forecast always faces a flood it has not seen; testing inside one flood overstated skill by 0.106 AUC | A mock exam with the same questions tells you nothing |
| Gradient boosting as main model | Best on tables of mixed clues, fast, and explainable with SHAP | A reliable family car rather than a race car |
| Federated learning | Health and road data belong to separate district departments; sharing them is slow in an emergency | Sharing study notes, not exam scripts |
| Small network (4,097 numbers) | Must run on an office laptop and send little data over weak rural internet | A pocket calculator, not a supercomputer |
| Equity audit | Floods hurt the poor most; a forecast that misses them would deepen the gap | Checking that help reaches the last house on the street |
| TikZ figures | Sharp at any zoom, consistent fonts, numbers typed straight from the results | Printed text rather than a photocopy |

## 11. What the study cannot do, and how to rerun it yourself

### Honest limits, in plain words

- **Radar cannot see inside towns.** Buildings confuse it, so 1–9% of road points are never observed. The four scenarios show this changes little, but town flood depth is still unmeasured.
- **Only three floods.** A truly unprecedented flood may fall outside what the model learned; the area-of-applicability check flags such days, as it did for much of 2022.
- **Probabilities are too low in a new flood.** The model ranks villages well, but its raw probabilities under-predict (about 2.5% predicted against 4.9% observed in 2022). Use it as a ranked list, and adjust it with the first reports of the season.
- **Hospital list is not perfect.** It merges OpenStreetMap with an older official registry, and every facility is treated as equal, whether a small dispensary or a large hospital.
- **Federated learning was simulated** on one computer. A real deployment would also add secure aggregation or differential privacy, because model updates alone can still leak some information.
- **Poor areas are ranked less accurately.** A fair rollout should reserve part of the alert budget for them and for town centres.

### Rerun it yourself in six steps

1. Open https://github.com/MIYM5/flood-access-sindh and download the repository (green **Code** button → **Download ZIP**), or open each notebook directly in Google Colab.
2. In Google Drive, create a folder `flood_access_pilot/extra/` and place the OCHA district boundaries and the HDX *Pakistan Health Facilities* file there.
3. Create a free Google Earth Engine project and write its name in the `GEE_PROJECT` line of notebook 02. For river data, create a free Copernicus EWDS account and store its key in Colab's **Secrets** panel as `EWDS_KEY` (never paste a key into the code).
4. Run notebook 01 (flood maps), then notebook 02 (labels), then notebook 03 (experiments, about 2–3 hours; choose a T4 GPU in Colab). If the session stops, rerun the same cell: finished parts are skipped.
5. Compare your tables in `flood_access_pilot/v5/` with those in the repository's `results/` folder. They should match the paper.
6. To redraw the figures, run `python gen.py` and `python map.py` inside the `figures/` folder.

The frozen copy used in the paper is on Zenodo: https://doi.org/10.5281/zenodo.24774974.
