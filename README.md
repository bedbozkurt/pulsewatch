# pulsewatch

Self-hosted uptime monitor, built step by step to learn and demonstrate a complete DevOps pipeline.

## Current status: v0.2 (Python + FastAPI)

A FastAPI service checks a list of URLs every minute in the background and shows the latest results on a status page and through a JSON API.

| Endpoint | Purpose |
|---|---|
| `/` | Status page, refreshes every 10 seconds |
| `/api/status` | Latest results as JSON |
| `/health` | Health check of pulsewatch itself |
| `/docs` | Interactive API documentation |

A site is `UP` when it answers with a status code from 200 to 399. Any other code, or no answer, means `DOWN`.

## Quick start

Developed on Ubuntu 26.04 with Python 3.14.

```bash
git clone https://github.com/bedbozkurt/pulsewatch.git
cd pulsewatch
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app
```

Open http://127.0.0.1:8000. Edit `sites.txt` to change the monitored sites, one URL per line.

## Tests

```bash
python -m pytest
```

The tests replace real HTTP requests with fake ones, so they do not need internet access.

## Bash version (v0.1)

The first version, a Bash script with a systemd timer, is still in `scripts/` and `deploy/systemd/`.

## Known limitations

- Only the latest result is kept, in memory. It is lost on restart.
- Sites are checked one after another, so a long list takes longer.

## Roadmap

| Version | Scope | Status |
|---|---|---|
| v0.1 | Bash checker, file logging, systemd timer | ✅ |
| v0.2 | Python / FastAPI service with tests | ✅ |
| v0.3 | Docker Compose: API, worker, PostgreSQL, Redis | ⏳ |
| v0.4 | CI with GitHub Actions and Trivy image scanning | |
| v0.5 | Cloud server with Nginx, HTTPS and firewall | |
| v0.6 | Continuous deployment and rollback | |
| v0.7 | Terraform infrastructure on AWS | |
| v0.8 | Prometheus, Grafana and alerting | |
| v0.9 | Ansible playbook for on-prem installation | |
| v1.0 | Documentation and architecture diagram | |
| v2.0 | Kubernetes | |

## License

MIT
