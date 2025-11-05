# null

> Paginated list of datasets

## OpenAPI

````yaml latest.yml get /datasets/
paths:
  path: /datasets/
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
        limit:
          schema:
            - type: integer
              required: false
              description: >-
                The number of Datasets to return per page, ranging between 1 and
                100.
            - type: 'null'
              required: false
              description: >-
                The number of Datasets to return per page, ranging between 1 and
                100.
        starting_after:
          schema:
            - type: string
              required: false
              description: >-
                A cursor to use in pagination. `starting_after` is a Dataset ID
                that defines your

                place in the list. For example, if you make a /datasets request
                and receive 20

                objects, ending with `dataset_abc123`, your subsequent call can
                include

                `starting_after=dataset_abc123` to fetch the next page of the
                list.
            - type: 'null'
              required: false
              description: >-
                A cursor to use in pagination. `starting_after` is a Dataset ID
                that defines your

                place in the list. For example, if you make a /datasets request
                and receive 20

                objects, ending with `dataset_abc123`, your subsequent call can
                include

                `starting_after=dataset_abc123` to fetch the next page of the
                list.
        ending_before:
          schema:
            - type: string
              required: false
              description: >-
                A cursor to use in pagination. `ending_before` is a Dataset ID
                that defines your

                place in the list. For example, if you make a /datasets request
                and receive 20

                objects, starting with `dataset_abc123`, your subsequent call
                can include

                `ending_before=dataset_abc123` to fetch the previous page of the
                list.
            - type: 'null'
              required: false
              description: >-
                A cursor to use in pagination. `ending_before` is a Dataset ID
                that defines your

                place in the list. For example, if you make a /datasets request
                and receive 20

                objects, starting with `dataset_abc123`, your subsequent call
                can include

                `ending_before=dataset_abc123` to fetch the previous page of the
                list.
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
                      $ref: '#/components/schemas/Dataset'
                    description: List of dataset objects
              has_more:
                allOf:
                  - type: boolean
                    description: Whether there are more datasets available
            title: PaginatedDatasets
            description: Paginated list of datasets
            refIdentifier: '#/components/schemas/PaginatedDatasets'
            requiredProperties:
              - data
              - has_more
        examples:
          example:
            value:
              data:
                - id: <string>
                  name: <string>
                  created_at: <string>
                  description: <string>
              has_more: true
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    Dataset:
      title: Dataset
      type: object
      description: A collection of files used for fine-tuning models
      properties:
        id:
          type: string
          description: Unique identifier for the dataset
        name:
          type: string
          description: Name of the dataset
        created_at:
          type: string
          description: Timestamp when the dataset was created
        description:
          type: string
          description: Optional description of the dataset
      required:
        - id
        - name
        - created_at
        - description

````