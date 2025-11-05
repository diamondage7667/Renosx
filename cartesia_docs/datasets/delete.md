# null

> Delete a dataset

## OpenAPI

````yaml latest.yml delete /datasets/{id}
paths:
  path: /datasets/{id}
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
        id:
          schema:
            - type: string
              required: true
              description: ID of the dataset to delete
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