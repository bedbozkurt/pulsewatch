# pulsewatch

Self-hosted uptime monitor, built step by step to learn and demonstrate a complete DevOps pipeline.

## Current status: v0.1 — Bash + systemd

A Bash script checks a list of URLs, records the HTTP status code and response time, and appends the result to a log file. A systemd timer runs it every minute.

```
2026-12-21 17:53:01 UP 200 0.496117s https://github.com
2026-12-21 17:53:02 DOWN 500 0.449309s https://httpbin.org/status/500
```

## Quick start (Linux with systemd)

```bash
git clone git@github.com:bedbozkurt/pulsewatch.git ~/projects/pulsewatch
cd ~/projects/pulsewatch
nano sites.txt          # one URL per line
./scripts/check.sh      # run once

mkdir -p ~/.config/systemd/user
cp deploy/systemd/pulsewatch.* ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now pulsewatch.timer
tail -f logs/pulsewatch.log
```

## Known limitations

- The systemd service expects the repository at `~/projects/pulsewatch`.
- Log file grows without rotation.

Both will be addressed in later versions.

## Roadmap

| Version | Scope | Status |
|---|---|---|
| v0.1 | Bash checker, file logging, systemd timer | ✅ |
| v0.2 | Python / FastAPI service with tests | ⏳ |
| v0.3 | Docker Compose: API, worker, PostgreSQL, Redis | |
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
