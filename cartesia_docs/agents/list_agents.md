# List Agents

> Lists all agents associated with your account.

## OpenAPI

````yaml latest.yml get /agents
paths:
  path: /agents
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
              summaries:
                allOf:
                  - type: array
                    items:
                      $ref: '#/components/schemas/AgentSummary'
                    description: The summaries of the agents.
            title: GetAgentsResponse
            refIdentifier: '#/components/schemas/GetAgentsResponse'
            requiredProperties:
              - summaries
        examples:
          example:
            value:
              summaries:
                - id: <string>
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
    AgentSummary:
      title: AgentSummary
      type: object
      description: A summary of essential information about an agent.
      properties:
        id:
          type: string
          description: The ID of the agent.
        name:
          type: string
          description: >-
            The unique name of the agent, which can be used to identify the
            agent in the CLI.
        description:
          type: string
          nullable: true
          description: A brief description of the agent.
        created_at:
          type: string
          format: date-time
          description: The date and time when the agent was created.
        updated_at:
          type: string
          format: date-time
          description: The date and time when the agent was last updated.
        tts_voice:
          $ref: '#/components/schemas/VoiceId'
          description: The text-to-speech voice used by the agent.
        tts_language:
          type: string
          description: The language used for text-to-speech by the agent.
        webhook_id:
          type: string
          nullable: true
          description: >-
            The identifier for the webhook associated with the agent. Add or
            customize a webhook to your agent to receive events when calls are
            made to your agent via the Playground.
        deleted_at:
          type: string
          format: date-time
          nullable: true
          description: The date and time when the agent was deleted, if applicable.
        git_repository:
          $ref: '#/components/schemas/GitRepository'
          nullable: true
          description: The Git repository associated with the agent.
        git_deploy_branch:
          type: string
          nullable: true
          description: The branch of the Git repository used for deployment.
        phone_numbers:
          type: array
          items:
            $ref: '#/components/schemas/PhoneNumberSummary'
          nullable: true
          description: >-
            The phone numbers associated with the agent. Currently, you can only
            have one phone number per agent.
        has_text_to_agent_run:
          type: boolean
          description: Whether the agent has a text-to-agent run.
        deployment_count:
          type: integer
          description: The number of deployments associated with the agent.
      required:
        - id
        - name
        - created_at
        - updated_at
        - tts_voice
        - tts_language
        - has_text_to_agent_run
        - deployment_count
    VoiceId:
      title: VoiceId
      type: string
      description: The ID of the voice.

````