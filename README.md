# DevOps Portfolio Demo: Containerized Web App with Monitoring and CI/CD

This project demonstrates a production‑style DevOps setup including:

- Containerized Python web application (Flask)
- Docker & Docker Compose orchestration
- Nginx reverse proxy
- Healthcheck integrated at container level
- Monitoring with Prometheus + Grafana
- Auto‑provisioned Grafana dashboard and datasource
- CI/CD via GitHub Actions (linting, tests, Docker build)

## Architecture

### Components

- **app** – Flask application exposing:
  - `/` – welcome JSON
  - `/health` – healthcheck endpoint
  - `/metrics` – Prometheus metrics
- **nginx** – reverse proxy
- **prometheus** – scrapes metrics from `/metrics`
- **grafana** – automatically loads:
  - Prometheus datasource
  - Demo dashboard from provisioning folder

### Healthcheck

The `app` service includes a Docker-level healthcheck:

```yaml
healthcheck:
  test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')"]
  interval: 30s
  timeout: 5s
  retries: 3
  start_period: 10s
```

### Grafana Auto‑Provisioning

Grafana auto-loads:

- Prometheus datasource  
- Dashboard located in  
  `monitoring/grafana/provisioning/dashboards/devops-demo-dashboard.json`

This is enabled by the provider file:

```yaml
providers:
  - name: "devops-demo-dashboard"
    type: file
    options:
      path: /etc/grafana/provisioning/dashboards
```

## Run

```bash
docker-compose up --build
```

Services:

- App: http://localhost:5000
- Reverse proxy: http://localhost
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
