# Generate a New Access Token

> Generates a new Access Token for the client. These tokens are short-lived and should be used to make requests to the API from authenticated clients.

## OpenAPI

````yaml latest.yml post /access-token
paths:
  path: /access-token
  method: post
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
    body:
      application/json:
        schemaArray:
          - type: object
            properties:
              grants:
                allOf:
                  - $ref: '#/components/schemas/TokenGrant'
                    nullable: true
                    description: >-
                      The permissions to be granted via the token. Both TTS and
                      STT grants are optional - specify only the capabilities
                      you need.
              expires_in:
                allOf:
                  - type: integer
                    nullable: true
                    description: >-
                      The number of seconds the token will be valid for since
                      the time of generation. The maximum is 1 hour (3600
                      seconds).
            required: true
            title: TokenRequest
            refIdentifier: '#/components/schemas/TokenRequest'
        examples:
          example:
            value:
              grants:
                tts: true
                stt: true
              expires_in: 123
  response:
    '200':
      application/json:
        schemaArray:
          - type: object
            properties:
              token:
                allOf:
                  - type: string
                    description: The generated Access Token.
            title: TokenResponse
            refIdentifier: '#/components/schemas/TokenResponse'
            requiredProperties:
              - token
        examples:
          example:
            value:
              token: <string>
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    TokenGrant:
      title: TokenGrant
      type: object
      properties:
        tts:
          type: boolean
          nullable: true
          description: >-
            The `tts` grant allows the token to be used to access any TTS
            endpoint.
        stt:
          type: boolean
          nullable: true
          description: >-
            The `stt` grant allows the token to be used to access any STT
            endpoint.

````