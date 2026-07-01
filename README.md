# Observability Lab

A local observability platform built with:

- Grafana
- VictoriaMetrics
- OpenTelemetry Collector

This project demonstrates the foundations of modern observability by collecting, processing, storing, and visualizing telemetry data.

---

# Table of Contents

1. Overview
2. Architecture
3. Components
4. Data Flow
5. Prerequisites
6. Installation
7. Project Structure
8. OpenTelemetry Collector Configuration
9. VictoriaMetrics Configuration
10. Grafana Configuration
11. Validation and Testing
12. Useful Commands
13. Future Improvements

---

# Overview

Observability is the ability to understand the internal state of a system through the data it produces.

Modern observability relies on three pillars:

- Metrics
- Logs
- Traces

This project currently implements the metrics pipeline and serves as the foundation for a complete observability stack.

Current flow:

```text
Host Metrics
      ↓
OpenTelemetry Collector
      ↓
VictoriaMetrics
      ↓
Grafana
```

The stack runs entirely inside Docker containers.

---

# Architecture

```text
┌───────────────────┐
│ Host Metrics      │
│ CPU / Memory      │
│ Disk / Network    │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ OpenTelemetry     │
│ Collector         │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ VictoriaMetrics   │
│ Time Series DB    │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│ Grafana           │
│ Visualization     │
└───────────────────┘
```

---

# Components

## OpenTelemetry Collector

The OpenTelemetry Collector acts as the central telemetry pipeline.

Responsibilities:

- Receive telemetry data
- Process telemetry data
- Export telemetry data
- Centralize observability pipelines

Main concepts:

### Receivers

Receive telemetry data from applications and systems.

Example:

```yaml
receivers:
  otlp:
```

### Processors

Transform or optimize telemetry before export.

Example:

```yaml
processors:
  batch:
```

### Exporters

Send telemetry to backend systems.

Example:

```yaml
exporters:
  prometheusremotewrite:
```

### Pipelines

Connect receivers, processors and exporters.

Example:

```yaml
service:
  pipelines:
```

---

## VictoriaMetrics

VictoriaMetrics is a high-performance time-series database.

Responsibilities:

- Store metrics
- Index metrics
- Execute queries
- Retain historical telemetry

Advantages:

- Lightweight
- Fast
- Prometheus compatible
- Easy deployment

Port:

```text
8428
```

---

## Grafana

Grafana is the visualization layer.

Responsibilities:

- Query metrics
- Create dashboards
- Build charts
- Explore telemetry data

Port:

```text
3001
```

Default credentials:

```text
Username: admin
Password: admin
```

---

# Data Flow

## Step 1

The Collector gathers host metrics:

```text
CPU
Memory
Filesystem
Network
```

using:

```yaml
hostmetrics:
```

---

## Step 2

Metrics pass through the batch processor.

```text
Metrics
    ↓
Batch Processor
```

The processor groups telemetry to improve performance.

---

## Step 3

The Collector exports metrics to VictoriaMetrics.

```text
Collector
    ↓
VictoriaMetrics
```

using Prometheus Remote Write.

---

## Step 4

Grafana queries VictoriaMetrics.

```text
Grafana
    ↓
VictoriaMetrics
```

and displays the results in dashboards.

---

# Prerequisites

Required software:

- Ubuntu 24.04 LTS
- Docker
- Docker Compose
- Git

Verify installation:

```bash
docker --version
docker compose version
git --version
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
cd observability-lab
```

Start the stack:

```bash
docker compose up -d
```

Verify running containers:

```bash
docker ps
```

Expected containers:

```text
victoriametrics
grafana
otel-collector
```

---

# Project Structure

```text
observability-lab/
│
├── docker-compose.yml
│
├── README.md
│
└── otel-collector/
    └── config.yaml
```

---

# Docker Compose

The stack is deployed using Docker Compose.

Services:

- VictoriaMetrics
- Grafana
- OpenTelemetry Collector

Start:

```bash
docker compose up -d
```

Stop:

```bash
docker compose down
```

Restart:

```bash
docker compose restart
```

---

# OpenTelemetry Collector Configuration

Current configuration:

```yaml
receivers:
  otlp:
    protocols:
      grpc:
      http:

  hostmetrics:
    collection_interval: 10s
    scrapers:
      cpu:
      memory:
      filesystem:
      network:

processors:
  batch:

exporters:
  prometheusremotewrite:
    endpoint: "http://victoriametrics:8428/api/v1/write"

  debug:

service:
  pipelines:
    metrics:
      receivers: [otlp, hostmetrics]
      processors: [batch]
      exporters: [prometheusremotewrite, debug]
```

---

# VictoriaMetrics Configuration

VictoriaMetrics receives metrics through:

```text
/api/v1/write
```

and stores them as time-series data.

Example metrics:

```text
system.cpu.time
system.memory.usage
system.network.io
```

---

# Grafana Configuration

Datasource:

```text
Type: Prometheus
```

URL:

```text
http://victoriametrics:8428
```

Connection test:

```text
Datasource is working
```

---

# Validation

Verify metrics are being collected.

List available metrics:

```bash
curl "http://localhost:8428/api/v1/label/__name__/values"
```

Expected output:

```json
{
  "status": "success",
  "data": [...]
}
```

---

# Useful Commands

## Show containers

```bash
docker ps
```

## Show logs

```bash
docker logs <container>
```

## Follow collector logs

```bash
docker compose logs -f otel-collector
```

## Restart collector

```bash
docker compose restart otel-collector
```

## Stop stack

```bash
docker compose down
```

## Start stack

```bash
docker compose up -d
```

---

# Future Improvements

This project currently focuses on metrics.

Planned extensions:

## Logging

```text
Application Logs
        ↓
OTel Collector
        ↓
VictoriaLogs
        ↓
Grafana
```

## Distributed Tracing

```text
Application Traces
        ↓
OTel Collector
        ↓
Tempo
        ↓
Grafana
```

## Alerting

```text
VictoriaMetrics
        ↓
vmalert
        ↓
Alertmanager
        ↓
Email / Teams
```

## Authentication

```text
Keycloak
        ↓
Grafana SSO
```

---

# Learning Objectives

Through this project, the following concepts are explored:

- Docker
- Docker Compose
- OpenTelemetry
- Metrics Collection
- Time-Series Databases
- VictoriaMetrics
- Grafana
- Observability Architecture
- Telemetry Pipelines
- Monitoring Best Practices

---

# Author

Moemen Meddeb

Software Engineer | AI & Observability Enthusiast

Built as part of an observability learning and experimentation environment.
