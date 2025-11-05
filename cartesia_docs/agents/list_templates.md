# List Templates

> List of public, Cartesia-provided agent templates to help you get started.

## OpenAPI

````yaml latest.yml get /agents/templates
paths:
  path: /agents/templates
  method: get
  servers:
    - url: https://api.cartesia.ai
      description: Production
  request:
    security:
      - title: TokenAuth
        parameters:
          query: {}
          header:
            Authorization:
              type: http
              scheme: bearer
              description: An Access Token
          cookie: {}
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
    body: {}
  response:
    '200':
      application/json:
        schemaArray:
          - type: object
            properties:
              templates:
                allOf:
                  - type: array
                    items:
                      $ref: '#/components/schemas/AgentTemplate'
                    description: List of agent templates.
            title: GetTemplatesResponse
            refIdentifier: '#/components/schemas/GetTemplatesResponse'
            requiredProperties:
              - templates
        examples:
          example:
            value:
              templates:
                - id: <string>
                  name: <string>
                  description: <string>
                  repo_url: <string>
                  root_dir: <string>
                  required_env_vars:
                    - <string>
                  dependencies:
                    - <string>
                  owner_id: <string>
                  created_at: '2023-11-07T05:31:56Z'
                  updated_at: '2023-11-07T05:31:56Z'
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    AgentTemplate:
      title: AgentTemplate
      type: object
      properties:
        id:
          type: string
          description: The ID of the agent template.
        name:
          type: string
          description: The name of the agent template.
        description:
          type: string
          nullable: true
          description: The description of the agent template.
        repo_url:
          type: string
          description: The URL of the Git repository associated with the agent template.
        root_dir:
          type: string
          description: The root directory of the agent template.
        required_env_vars:
          type: array
          items:
            type: string
          nullable: true
          description: The required environment variables for the agent template.
        dependencies:
          type: array
          items:
            type: string
          nullable: true
          description: The dependencies of the agent template.
        owner_id:
          type: string
          description: The ID of the owner of the agent template.
        created_at:
          type: string
          format: date-time
          description: The UTC timestamp when the agent template was created.
        updated_at:
          type: string
          format: date-time
          description: The UTC timestamp when the agent template was last updated.
      required:
        - id
        - name
        - repo_url
        - root_dir
        - owner_id
        - created_at
        - updated_at

````