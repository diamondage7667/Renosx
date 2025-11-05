# Remove Metric from Agent

> Remove a metric from an agent. Once the metric is removed, it will no longer be run on all calls made to the agent automatically from that point onwards. Existing metric results will remain.

## OpenAPI

````yaml latest.yml delete /agents/{agent_id}/metrics/{metric_id}
paths:
  path: /agents/{agent_id}/metrics/{metric_id}
  method: delete
  servers:
    - url: https://api.cartesia.ai
      description: Production
  request:
    security:
      - title: APIKeyAuth
        parameters:
          query: {}
          header:
            Authorization:
              type: http
              scheme: bearer
              description: Cartesia API key
          cookie: {}
    parameters:
      path:
        agent_id:
          schema:
            - type: string
              required: true
        metric_id:
          schema:
            - type: string
              required: true
              description: The ID of the metric.
      query: {}
      header:
        Cartesia-Version:
          schema:
            - type: enum<string>
              enum:
                - '2024-06-10'
                - '2024-11-13'
                - '2025-04-16'
              required: true
              description: >-
                API version header. Must be set to the API version, e.g.
                '2024-06-10'.
              example: '2025-04-16'
      cookie: {}
    body: {}
  response:
    '204': {}
  deprecated: false
  type: path
components:
  schemas: {}

````