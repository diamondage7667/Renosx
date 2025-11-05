# Export Metric Results

> Export metric results to a CSV file. This endpoint is paginated with a default of 10 results per page and maximum of 100 results per page. Information on pagination can be found in the headers `x-has-more`, `x-limit`, and `x-next-page`.

## OpenAPI

````yaml latest.yml get /agents/metrics/results/export
paths:
  path: /agents/metrics/results/export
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
      path: {}
      query:
        agent_id:
          schema:
            - type: string
              required: false
              description: The ID of the agent.
            - type: 'null'
              required: false
              description: The ID of the agent.
        deployment_id:
          schema:
            - type: string
              required: false
              description: The ID of the deployment.
            - type: 'null'
              required: false
              description: The ID of the deployment.
        metric_id:
          schema:
            - type: string
              required: false
              description: The ID of the metric.
            - type: 'null'
              required: false
              description: The ID of the metric.
        call_id:
          schema:
            - type: string
              required: false
              description: The ID of the call.
            - type: 'null'
              required: false
              description: The ID of the call.
        starting_after:
          schema:
            - type: string
              required: false
              description: >-
                A cursor to use in pagination. `starting_after` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                ending with `metric_result_abc123`, your subsequent call can
                include `starting_after=metric_result_abc123` to fetch the next
                page of the list.
            - type: 'null'
              required: false
              description: >-
                A cursor to use in pagination. `starting_after` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                ending with `metric_result_abc123`, your subsequent call can
                include `starting_after=metric_result_abc123` to fetch the next
                page of the list.
        ending_before:
          schema:
            - type: string
              required: false
              description: >-
                A cursor to use in pagination. `ending_before` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                starting with `metric_result_abc123`, your subsequent call can
                include `ending_before=metric_result_abc123` to fetch the
                previous page of the list.
            - type: 'null'
              required: false
              description: >-
                A cursor to use in pagination. `ending_before` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                starting with `metric_result_abc123`, your subsequent call can
                include `ending_before=metric_result_abc123` to fetch the
                previous page of the list.
        limit:
          schema:
            - type: integer
              required: false
              description: >-
                The number of metric results to return per page, ranging between
                1 and 100.
            - type: 'null'
              required: false
              description: >-
                The number of metric results to return per page, ranging between
                1 and 100.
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