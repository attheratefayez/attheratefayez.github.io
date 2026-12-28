---
layout: page
title: "KernelBot: Autonomous Mobile Robot"
description: A 4-wheel mecanum AMR that navigates an office on its own, from motor firmware to navigation.
importance: 2
img: assets/img/kernelbot/kernelbot_velodyne.jpg
category: "Robotics"
---

_Mar 2024 – Aug 2025, at Unipolar Automation Technologies Ltd. The code belongs to the company and is not public._

KernelBot is a 4-wheel mecanum robot that navigates the office autonomously and avoids dynamic obstacles. I led its development on **ROS 2**, including the move from Humble to Jazzy.

<div class="row justify-content-center">
    <div class="col-sm-6 mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/kernelbot/kernelbot_velodyne.jpg" title="KernelBot with a Velodyne VLP-16" class="img-fluid rounded z-depth-1" zoomable=true %}
    </div>
</div>
<div class="caption">
    KernelBot with the Velodyne VLP-16, with its point cloud on the laptop behind it.
</div>

- **Simulation:** robot model from CAD (URDF/xacro) and a Gazebo Harmonic digital twin with IMU, LiDAR and RGB-D camera, where I also trained a PPO navigation policy.
- **Firmware:** ESP32 motor controller in C++ with per-wheel PID speed control, hardware PWM and encoder counting, connected to ROS 2 over Micro-ROS.
- **Control:** custom ros2_control hardware interface in C++ for the four wheels. Moving to a mecanum drive controller reduced odometry drift.
- **Mapping and localization:** slam_toolbox and AMCL with a 2D LiDAR, then an upgrade to a Velodyne VLP-16 with 3D maps built in MOLA.
- **Navigation:** Nav2 with the NavFn planner, MPPI controller and voxel-layer costmaps that combine 3D LiDAR and filtered depth-camera point clouds.
- **Deployment:** Docker Compose for the development environment and the full robot system.
