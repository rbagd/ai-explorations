# Vector Configuration for Kubernetes Logs

This directory contains a robust, production-ready configuration for [Vector](https://vector.dev/) to ingest Kubernetes logs from Filebeat and store them in Elasticsearch.

## Overview

The pipeline is designed as follows:
`Filebeat (K8s) -> Vector (Aggregator) -> Elasticsearch`

This setup prioritizes data durability and robustness against component failures.

## Configuration Files

*   `vector.yaml`: The main configuration file for the Vector instance.
*   `es_index_template.json`: The Elasticsearch index template definition.

## Key Features & Design Decisions

### 1. Robustness & Data Safety
*   **Disk Buffers**: The Elasticsearch sink is configured with a disk buffer (`5GB`). If Elasticsearch becomes unavailable or slows down, Vector will spool logs to disk instead of dropping them or blocking immediately (until the buffer is full).
*   **End-to-End Acknowledgements**: Both the source and sink have acknowledgements enabled. Vector will only confirm receipt of a batch to Filebeat once it has been successfully indexed in Elasticsearch (or safely buffered). This minimizes the risk of data loss during transit.
*   **Backpressure**: When the disk buffer fills up, Vector will stop accepting new data (`when_full: block_newest`). This signals Filebeat to slow down reading logs, propagating backpressure to the source.

### 2. Performance
*   **Batching**: Batching settings (`max_bytes: 10MB`, `timeout_secs: 1s`) are tuned for moderate throughput, balancing latency and indexing efficiency.
*   **Compression**: Gzip compression is enabled for the Elasticsearch sink to reduce network bandwidth.

### 3. Elasticsearch Optimization
*   **Index Template**: A custom index template is provided to ensure correct field mappings.
*   **Keyword by Default**: String fields are mapped as `keyword` by default (via dynamic templates) to save storage and improve aggregation performance. Only the `message` field is explicitly mapped as `text` for full-text search.

## Deployment Instructions

### 1. Apply Elasticsearch Index Template

Before starting Vector, apply the index template to your Elasticsearch cluster:

```bash
curl -X PUT "http://elasticsearch:9200/_index_template/kubernetes-logs" \
     -H 'Content-Type: application/json' \
     -d @es_index_template.json
```

*Note: The template references an ILM policy `kubernetes-logs-policy`. You should create this policy in Elasticsearch to manage index retention (e.g., delete after 30 days).*

### 2. Configure Vector

Edit `vector.yaml` to match your environment:
*   Update `sinks.elasticsearch_sink.endpoints` with your actual Elasticsearch URL(s).
*   Ensure `data_dir` (`/var/lib/vector`) exists and is writable by the Vector process.

### 3. Run Vector

Run Vector pointing to the configuration file:

```bash
vector --config vector.yaml
```

### 4. Configure Filebeat

Configure your Filebeat instances to output to this Vector instance:

```yaml
output.logstash:
  hosts: ["<VECTOR_HOST_IP>:5044"]
```

*Note: We use `output.logstash` in Filebeat because Vector's `beats` source implements the Lumiere protocol used by the Logstash output.*
