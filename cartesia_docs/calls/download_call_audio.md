# Download Call Audio

> The downloaded audio file is in .wav format. This endpoint streams the audio file content (WAV format) to the client.

## OpenAPI

````yaml latest.yml get /agents/calls/{call_id}/audio
paths:
  path: /agents/calls/{call_id}/audio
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
        call_id:
          schema:
            - type: string
              required: true
              description: The ID of the call.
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