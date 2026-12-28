---
layout: page
title: "Escape from Phobos: Space Autonomy Competition"
description: Guidance and control that flies a shuttle through a moving debris field with MPC and EKF tracking.
importance: 4
img: assets/img/escape_from_phobos/phobos.jpg
category: "Robotics"
---

_Nov 2026 – Dec 2026, Team NullSpace. Competition results are pending._

I built the full guidance and control stack that flies a simulated shuttle through a moving debris field to its target, trading off arrival time, fuel and collisions.

- **Guidance:** receding-horizon MPC (CVXPY with Clarabel, 20-step horizon) with thrust, speed and debris-avoidance constraints, plus an online disturbance estimate.
- **Debris tracking:** one extended Kalman filter per rock from noisy radar, with chi-square gating, matching of readings to rocks without IDs, and compensation for radar clock lag.
- **Attitude control:** keeps the strongest thrust axis on the target.
- **Tooling:** a live camera and radar dashboard in a separate process, so plotting never stalls control, and a flight recorder for every run.

I also drafted a conference paper on how EKF debris tracking affects MPC performance.

_Thumbnail: Phobos imaged by the Mars Reconnaissance Orbiter (NASA/JPL-Caltech/University of Arizona, public domain)._
