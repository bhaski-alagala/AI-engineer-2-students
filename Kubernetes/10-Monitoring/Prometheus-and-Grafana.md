# Prometheus and Grafana

Prometheus collects time-series metrics. Grafana visualises metrics and other observability data.

A common Kubernetes stack includes:
- Prometheus: scrapes and stores metrics.
- Grafana: dashboards and exploration.
- Alertmanager: routes alerts.
- kube-state-metrics: Kubernetes object-state metrics.
- Node Exporter: Linux host metrics.

Install a maintained, version-pinned chart/operator in a dedicated monitoring namespace. Review resource requests, persistent storage, retention and access control.

## Student exercise
1. Deploy a monitoring stack in a lab namespace.
2. Import or create a node dashboard.
3. Observe CPU and memory while deploying a workload.
4. Create an alert for a test condition.
5. Explain metrics vs logs vs traces.

Docs: https://prometheus.io/docs/ and https://grafana.com/docs/
