---
layout: page
title: Reaction-Wheel Self-Balancing Robot
description: LQR with an adaptive balance point, validated in MuJoCo, with ESP32 firmware.
img: assets/img/lqr_reaction_wheel/mujoco_scene.png
importance: 5
category: "Robotics"
---

_Sep 2022 – Dec 2022_

A reaction wheel keeps the robot upright: speeding the wheel up in one direction pushes the body in the other. I modeled the robot with Lagrangian mechanics and designed an **LQR** controller for it.

Plain LQR assumes the balance point is known. If a payload shifts the centre of gravity, the wheel keeps accelerating until it saturates and the robot falls. An adaptive correction (AEPGA, from a 2025 IEEE/ASME Transactions on Mechatronics paper) moves the target tilt to where the robot actually balances.

<div class="row">
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/lqr_reaction_wheel/payload_test.png" title="Payload test in MuJoCo" class="img-fluid rounded z-depth-1" zoomable=true %}
    </div>
</div>
<div class="caption">
    Payload test in MuJoCo: plain LQR saturates the wheel and falls, while LQR with the adaptive balance point stays up.
</div>

The ESP32 firmware reads the IMU and wheel encoder, drives the motor with field-oriented control, and runs the control loop at 200 Hz.
