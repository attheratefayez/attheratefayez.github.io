---
layout: page
title: Path Sync
description: A C++20/Qt6 tool to run, visualize and benchmark 17 single-agent, multi-agent and multi-objective path planners.
img: assets/img/path_sync/multi_agent.png
importance: 1
category: "C++"
---

_Feb 2025 – Present_ · [Code on GitHub](https://github.com/attheratefayez/path_sync)

Path Sync runs path planners on grid maps, draws the results and compares their performance. It is about 10k lines of **C++20** and **Qt6**, with 161 GoogleTest tests. Every solver is a plugin loaded at runtime, so a new planner can be added without touching the application.

<div class="row">
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/path_sync/multi_agent.png" title="Multi-agent mode" class="img-fluid rounded z-depth-1" zoomable=true %}
    </div>
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/path_sync/multi_objective.png" title="Multi-objective mode" class="img-fluid rounded z-depth-1" zoomable=true %}
    </div>
</div>
<div class="caption">
    Left: five agents planned together. Right: browsing the Pareto front of a three-objective search.
</div>

The 17 planners include:

- **Single-agent:** A\*, JPS, D\* Lite, EPEA\*, Theta\*, HPA\*
- **Multi-agent:** CBS, ICBS, CBSH, M\*, joint-state A\*
- **Multi-objective:** MOA\*, NSGA-II, Pareto-RRT\*

It builds on my B.Sc. thesis, _Optimization of Conflict-Based Search for Multi-Objective Multi-Agent Path Finding_.
