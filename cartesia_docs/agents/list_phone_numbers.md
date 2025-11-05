# List Phone Numbers

> List the phone numbers associated with an agent. Currently, you can only have one phone number per agent and these are provisioned by Cartesia.

## OpenAPI

````yaml latest.yml get /agents/{agent_id}/phone-numbers
paths:
  path: /agents/{agent_id}/phone-numbers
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
        agent_id:
          schema:
            - type: string
              required: true
              description: The ID of the agent.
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
          - type: array
            items:
              allOf:
                - $ref: '#/components/schemas/PhoneNumber'
        examples:
          example:
            value:
              - agent_id: <string>
                number: <string>
                created_at: '2023-11-07T05:31:56Z'
                updated_at: '2023-11-07T05:31:56Z'
                is_cartesia_managed: true
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    PhoneNumber:
      title: PhoneNumber
      type: object
      description: A phone number that can be used to make calls to your agent.
      properties:
        agent_id:
          type: string
          description: The ID of the agent.
        number:
          type: string
          description: The phone number.
        created_at:
          type: string
          format: date-time
          description: The UTC timestamp when the phone number was created.
        updated_at:
          type: string
          format: date-time
          description: The UTC timestamp when the phone number was last updated.
        is_cartesia_managed:
          type: boolean
          description: >-
            Whether the phone number is managed by Cartesia. As of now, this is
            always true since Cartesia provisions phone numbers for you.
      required:
        - agent_id
        - number
        - created_at
        - updated_at
        - is_cartesia_managed

````