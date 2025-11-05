# Get Deployment

> Get a deployment by its ID.

## OpenAPI

````yaml latest.yml get /agents/deployments/{deployment_id}
paths:
  path: /agents/deployments/{deployment_id}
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
        deployment_id:
          schema:
            - type: string
              required: true
              description: The ID of the deployment.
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
                    description: The unique identifier for the deployment.
              agent_id:
                allOf:
                  - type: string
                    description: The ID of the agent associated with this deployment.
              status:
                allOf:
                  - type: string
                    description: >-
                      The current status of the deployment. It can be `queued`,
                      `inactive`, `deploy_error`, `skipped`, `build_error`,
                      `building`, or `deployed`.
              is_pinned:
                allOf:
                  - type: boolean
                    description: >-
                      Marks that this deployment is the active deployment for
                      its associated `agent_id`. Only one deployment per agent
                      can be pinned at a time. Deployments can be pinned even if
                      they are not live or failed.
              is_live:
                allOf:
                  - type: boolean
                    description: >-
                      True if this deployment is the live production deployment
                      for its associated `agent_id`. Only one deployment per
                      agent can be live at a time.
              env_var_collection_id:
                allOf:
                  - type: string
                    description: >-
                      The ID of the environment variable collection associated
                      with this deployment.
              source_code_file_id:
                allOf:
                  - type: string
                    description: >-
                      The ID of the source code file associated with this
                      deployment.
              git_commit_hash:
                allOf:
                  - type: string
                    description: The commit hash of the Git repository for this deployment.
              created_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The UTC timestamp when the deployment was created.
              updated_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The UTC timestamp when the deployment was last updated.
              build_completed_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The UTC timestamp when the build was completed.
              build_error:
                allOf:
                  - type: string
                    nullable: true
                    description: Any error that occurred during the build process.
              build_logs:
                allOf:
                  - type: string
                    description: Logs generated during the build process of the deployment.
              build_started_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The UTC timestamp when the build process started.
              deployment_started_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The UTC timestamp when the deployment process started.
              deployment_completed_at:
                allOf:
                  - type: string
                    format: date-time
                    description: >-
                      The UTC timestamp when the deployment process was
                      completed.
              deployment_error:
                allOf:
                  - type: string
                    nullable: true
                    description: Any error that occurred during the deployment process.
            title: Deployment
            refIdentifier: '#/components/schemas/Deployment'
            requiredProperties:
              - id
              - agent_id
              - status
              - is_pinned
              - is_live
              - env_var_collection_id
              - source_code_file_id
              - git_commit_hash
              - created_at
              - updated_at
              - build_completed_at
              - build_logs
              - build_started_at
              - deployment_started_at
              - deployment_completed_at
        examples:
          example:
            value:
              id: <string>
              agent_id: <string>
              status: <string>
              is_pinned: true
              is_live: true
              env_var_collection_id: <string>
              source_code_file_id: <string>
              git_commit_hash: <string>
              created_at: '2023-11-07T05:31:56Z'
              updated_at: '2023-11-07T05:31:56Z'
              build_completed_at: '2023-11-07T05:31:56Z'
              build_error: <string>
              build_logs: <string>
              build_started_at: '2023-11-07T05:31:56Z'
              deployment_started_at: '2023-11-07T05:31:56Z'
              deployment_completed_at: '2023-11-07T05:31:56Z'
              deployment_error: <string>
        description: ''
  deprecated: false
  type: path
components:
  schemas: {}

````