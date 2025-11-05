# null

> Create a new dataset

## OpenAPI

````yaml latest.yml post /datasets/
paths:
  path: /datasets/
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
              name:
                allOf:
                  - type: string
                    description: Name for the new dataset
              description:
                allOf:
                  - type: string
                    description: Optional description for the dataset
            required: true
            title: CreateDatasetRequest
            description: Request to create a new dataset
            refIdentifier: '#/components/schemas/CreateDatasetRequest'
            requiredProperties:
              - name
              - description
        examples:
          example:
            value:
              name: <string>
              description: <string>
  response:
    '200':
      application/json:
        schemaArray:
          - type: object
            properties:
              id:
                allOf:
                  - type: string
                    description: Unique identifier for the dataset
              name:
                allOf:
                  - type: string
                    description: Name of the dataset
              created_at:
                allOf:
                  - type: string
                    description: Timestamp when the dataset was created
              description:
                allOf:
                  - type: string
                    description: Optional description of the dataset
            title: Dataset
            description: A collection of files used for fine-tuning models
            refIdentifier: '#/components/schemas/Dataset'
            requiredProperties:
              - id
              - name
              - created_at
              - description
        examples:
          example:
            value:
              id: <string>
              name: <string>
              created_at: <string>
              description: <string>
        description: ''
  deprecated: false
  type: path
components:
  schemas: {}

````