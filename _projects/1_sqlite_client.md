---
layout: page
title: SQLite Client
description: A PyQt6 database client with ER diagrams, Docker volume support and an AI chat assistant.
img: assets/img/sqlite_client/app.png
importance: 1
category: "Tools"
---

_May 2026 – Jun 2026_ · [Code on GitHub](https://github.com/attheratefayez/sqlite_client)

A desktop client for SQLite databases, built with Python and **PyQt6**. It opens local files as well as databases inside **Docker volumes**.

<div class="row">
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/sqlite_client/app.png" title="SQLite Client" class="img-fluid rounded z-depth-1" zoomable=true %}
    </div>
</div>

- **Browse and edit:** paginated tables with search, inline editing and export to CSV, JSON or SQL.
- **Query:** a multi-tab SQL editor with syntax highlighting.
- **Visualize:** automatically laid out ER diagrams, exported as PNG.
- **Ask:** a chat assistant that answers questions about the data and writes reports.

Database reads, writes and chat calls run on worker threads, so the interface stays responsive.
