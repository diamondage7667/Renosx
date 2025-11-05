# Update Agent

## OpenAPI

````yaml latest.yml patch /agents/{agent_id}
paths:
  path: /agents/{agent_id}
  method: patch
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
    body:
      application/json:
        schemaArray:
          - type: object
            properties:
              name:
                allOf:
                  - type: string
                    nullable: true
                    description: The name of the agent.
              description:
                allOf:
                  - type: string
                    nullable: true
                    description: The description of the agent.
              tts_voice:
                allOf:
                  - $ref: '#/components/schemas/VoiceId'
                    nullable: true
                    description: The voice to use for text-to-speech.
              tts_language:
                allOf:
                  - type: string
                    nullable: true
                    description: The language to use for text-to-speech.
            required: true
            title: UpdateAgentRequest
            refIdentifier: '#/components/schemas/UpdateAgentRequest'
        examples:
          example:
            value:
              name: <string>
              description: <string>
              tts_voice: <string>
              tts_language: <string>
  response:
    '200':
      application/json:
        schemaArray:
          - type: object
            properties:
              id:
                allOf:
                  - type: string
                    description: The ID of the agent.
              name:
                allOf:
                  - type: string
                    description: >-
                      The unique name of the agent, which can be used to
                      identify the agent in the CLI.
              description:
                allOf:
                  - type: string
                    nullable: true
                    description: A brief description of the agent.
              created_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The date and time when the agent was created.
              updated_at:
                allOf:
                  - type: string
                    format: date-time
                    description: The date and time when the agent was last updated.
              tts_voice:
                allOf:
                  - $ref: '#/components/schemas/VoiceId'
                    description: The text-to-speech voice used by the agent.
              tts_language:
                allOf:
                  - type: string
                    description: The language used for text-to-speech by the agent.
              webhook_id:
                allOf:
                  - type: string
                    nullable: true
                    description: >-
                      The identifier for the webhook associated with the agent.
                      Add or customize a webhook to your agent to receive events
                      when calls are made to your agent via the Playground.
              deleted_at:
                allOf:
                  - type: string
                    format: date-time
                    nullable: true
                    description: >-
                      The date and time when the agent was deleted, if
                      applicable.
              git_repository:
                allOf:
                  - $ref: '#/components/schemas/GitRepository'
                    nullable: true
                    description: The Git repository associated with the agent.
              git_deploy_branch:
                allOf:
                  - type: string
                    nullable: true
                    description: The branch of the Git repository used for deployment.
              phone_numbers:
                allOf:
                  - type: array
                    items:
                      $ref: '#/components/schemas/PhoneNumberSummary'
                    nullable: true
                    description: >-
                      The phone numbers associated with the agent. Currently,
                      you can only have one phone number per agent.
              has_text_to_agent_run:
                allOf:
                  - type: boolean
                    description: Whether the agent has a text-to-agent run.
              deployment_count:
                allOf:
                  - type: integer
                    description: The number of deployments associated with the agent.
            title: AgentSummary
            description: A summary of essential information about an agent.
            refIdentifier: '#/components/schemas/AgentSummary'
            requiredProperties:
              - id
              - name
              - created_at
              - updated_at
              - tts_voice
              - tts_language
              - has_text_to_agent_run
              - deployment_count
        examples:
          example:
            value:
              id: <string>
              name: <string>
              description: <string>
              created_at: '2023-11-07T05:31:56Z'
              updated_at: '2023-11-07T05:31:56Z'
              tts_voice: <string>
              tts_language: <string>
              webhook_id: <string>
              deleted_at: '2023-11-07T05:31:56Z'
              git_repository:
                provider: <string>
                account: <string>
                name: <string>
              git_deploy_branch: <string>
              phone_numbers:
                - id: <string>
                  number: <string>
              has_text_to_agent_run: true
              deployment_count: 123
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    PhoneNumberSummary:
      title: PhoneNumberSummary
      type: object
      properties:
        id:
          type: string
          description: The ID of the phone number.
        number:
          type: string
          description: The phone number with country code included.
      required:
        - id
        - number
    GitRepository:
      title: GitRepository
      type: object
      properties:
        provider:
          type: string
          description: The provider of the Git repository, e.g., GitHub.
        account:
          type: string
          description: The account name associated with the Git repository.
        name:
          type: string
          description: The name of the Git repository.
      required:
        - provider
        - account
        - name
    VoiceId:
      title: VoiceId
      type: string
      description: The ID of the voice.

````