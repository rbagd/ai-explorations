# Notes for Vector Configuration Task

## Research & Decisions

### Source Configuration
- Investigated how to receive logs from Filebeat.
- Vector provides a `beats` source which implements the Lumiere protocol used by Beats (like Filebeat).
- Configuration requires listening on a port (standard 5044).
- End-to-end acknowledgements are supported and should be enabled to prevent data loss.

### Sink Configuration
- Target sink is `elasticsearch`.
- Robustness is a key requirement.
- Selected `disk` buffer to handle sink downtime/backpressure without data loss (up to buffer limit).
- Configured blocking behavior when buffer is full to propagate backpressure to Filebeat, ensuring no data is dropped at the Vector level.
- Enabled acknowledgements in the sink to close the loop with the source.

### Elasticsearch Index Template
- Created a JSON definition for the index template.
- Use dynamic templates to map strings to `keyword` by default (better for aggregation/storage), with `message` explicitly as `text`.
- Included placeholder for Index Lifecycle Management (ILM) policy `kubernetes-logs-policy`.

### Artifacts
- `vector.yaml`: The main config.
- `es_index_template.json`: The template.
- `README.md`: Instructions.
