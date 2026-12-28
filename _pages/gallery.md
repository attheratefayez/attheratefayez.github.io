---
layout: page
title: gallery
permalink: /gallery/
description: Photos from my work, the lab and my workspace.
nav: true
nav_order: 6
# People first, then robots and workspace.
photos:
  - { path: assets/img/nao_tutor/nao_desk.jpg }
  - { path: assets/img/ur5e_path_tracking/drawing_circle.jpg }
  - { path: assets/img/ur5e_path_tracking/teach_pendant.jpg }
  - { path: assets/img/gallery/lab_robots.jpg }
  - { path: assets/img/gallery/lab_robots_portrait.jpg }
  - { path: assets/img/nao_tutor/workstation.jpg }
  - { path: assets/img/nao_tutor/labmates.jpg }
  - { path: assets/img/kernelbot/kernelbot_velodyne.jpg }
  - { path: assets/img/gallery/workspace_1.jpg }
  - { path: assets/img/gallery/workspace_2.jpg }
  - { path: assets/img/gallery/workspace_3.jpg }
---

<div class="gallery-grid">
  {% for photo in page.photos %}
    {% assign thumb = photo.path | replace: ".jpg", "-800.webp" %}
    <img src="{{ thumb | relative_url }}" data-zoom-src="{{ photo.path | relative_url }}" data-zoomable alt="Gallery photo" loading="lazy" class="gallery-thumb rounded z-depth-1">
  {% endfor %}
</div>
