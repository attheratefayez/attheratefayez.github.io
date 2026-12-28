---
layout: page
title: Real-Time Signal Analysis
description: A desktop app to generate, record, filter and denoise signals, with live FFT and spectrogram views.
img: assets/img/signal_analysis/app.png
importance: 2
category: "Signal Processing"
---

_Jun 2026_ · [Code on GitHub](https://github.com/attheratefayez/clean_noise)

A Python desktop app for working with signals from start to finish: generate one, record it from a microphone or load a WAV file, then process it and compare the results.

<div class="row">
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid loading="eager" path="assets/img/signal_analysis/app.png" title="Real-Time Signal Analysis" class="img-fluid rounded z-depth-1" zoomable=true %}
    </div>
</div>
<div class="caption">
    Two microphone recordings overlaid in the time and frequency domains.
</div>

- **Processing:** FFT and STFT, low-pass, high-pass, band-pass and notch filters, windowing, convolution and correlation.
- **Noise reduction:** spectral gating that learns a noise profile from a recording, for saved signals and live streams.
- **Pipelines:** operations can be chained and reordered, with presets such as a hum remover and a voice filter.
- **Live view:** rolling waveform, FFT and waterfall spectrogram.
