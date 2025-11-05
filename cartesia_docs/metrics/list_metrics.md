# List Metrics

> List of all LLM-as-a-Judge metrics owned by your account.

## OpenAPI

````yaml latest.yml get /agents/metrics
paths:
  path: /agents/metrics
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
        starting_after:
          schema:
            - type: string
              required: false
              description: >-
                (Pagination option) The ID of the last Metric in the current
                response as a cursor for the next page of results.
            - type: 'null'
              required: false
              description: >-
                (Pagination option) The ID of the last Metric in the current
                response as a cursor for the next page of results.
        limit:
          schema:
            - type: integer
              required: false
              description: >-
                (Pagination option) The number of metrics to return per page,
                ranging between 1 and 100. The default page limit is 10.
            - type: 'null'
              required: false
              description: >-
                (Pagination option) The number of metrics to return per page,
                ranging between 1 and 100. The default page limit is 10.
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
              data:
                allOf:
                  - type: array
                    items:
                      $ref: '#/components/schemas/Metric'
                    description: List of metrics.
              has_more:
                allOf:
                  - type: boolean
                    description: >-
                      Whether there are more metrics to fetch (using
                      `starting_after=id`, where id is the ID of the last Metric
                      in the current response).
              next_page:
                allOf:
                  - type: string
                    nullable: true
                    description: >-
                      The ID of the last Metric in the current response as a
                      cursor for the next page of results.
            title: ListMetricsResponse
            refIdentifier: '#/components/schemas/ListMetricsResponse'
            requiredProperties:
              - data
              - has_more
        examples:
          example:
            value:
              data:
                - id: <string>
                  name: <string>
                  display_name: <string>
                  prompt: <string>
                  created_at: '2023-11-07T05:31:56Z'
              has_more: true
              next_page: <string>
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    Metric:
      title: Metric
      type: object
      properties:
        id:
          type: string
          description: The unique identifier for the metric.
        name:
          type: string
          description: >-
            The name of the metric. This is a unique name that you can use to
            identify the metric in the CLI.
        display_name:
          type: string
          nullable: true
          description: >-
            The display name of the metric, if available. This is the name that
            is displayed in the Playground.
        prompt:
          type: string
          description: >-
            The prompt associated with the metric, detailing the task and
            evaluation criteria.
        created_at:
          type: string
          format: date-time
          description: The timestamp when the metric was created.
      required:
        - id
        - name
        - prompt
        - created_at

````