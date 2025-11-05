# Get Metric

> Get a metric by its ID.

## OpenAPI

````yaml latest.yml get /agents/metrics/{metric_id}
paths:
  path: /agents/metrics/{metric_id}
  method: get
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
    '200':
      application/json:
        schemaArray:
          - type: object
            properties:
              id:
                allOf:
                  - type: string
                    description: The unique identifier for the metric.
              name:
                allOf:
                  - type: string
                    description: >-
                      The name of the metric. This is a unique name that you can
                      use to identify the metric in the CLI.
              display_name:
                allOf:
                  - type: string
                    nullable: true
                    description: >-
                      The display name of the metric, if available. This is the
                      name that is displayed in the Playground.
              prompt:
                allOf:
                  - type: string
                    description: >-
                      The prompt associated with the metric, detailing the task
                      and evaluation criteria.
              created_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The timestamp when the metric was created.
            title: Metric
            refIdentifier: '#/components/schemas/Metric'
            requiredProperties:
              - id
              - name
              - prompt
              - created_at
        examples:
          example:
            value:
              id: <string>
              name: <string>
              display_name: <string>
              prompt: <string>
              created_at: '2023-11-07T05:31:56Z'
        description: ''
  deprecated: false
  type: path
components:
  schemas: {}

````