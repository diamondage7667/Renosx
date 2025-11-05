# List Calls

> Lists calls sorted by start time in descending order for a specific agent. `agent_id` is required and if you want to include `transcript` in the response, add `expand=transcript` to the request. This endpoint is paginated.

## OpenAPI

````yaml latest.yml get /agents/calls
paths:
  path: /agents/calls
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
        agent_id:
          schema:
            - type: string
              required: true
              description: The ID of the agent.
        expand:
          schema:
            - type: string
              required: false
              description: >-
                The fields to expand in the response. Currently, the only
                supported value is `transcript`.
            - type: 'null'
              required: false
              description: >-
                The fields to expand in the response. Currently, the only
                supported value is `transcript`.
        starting_after:
          schema:
            - type: string
              required: false
              description: (Pagination option)The ID of the call to start after.
            - type: 'null'
              required: false
              description: (Pagination option)The ID of the call to start after.
        ending_before:
          schema:
            - type: string
              required: false
              description: (Pagination option) The ID of the call to end before.
            - type: 'null'
              required: false
              description: (Pagination option) The ID of the call to end before.
        limit:
          schema:
            - type: integer
              required: false
              description: >-
                (Pagination option) The number of calls to return per page,
                ranging between 1 and 100.
            - type: 'null'
              required: false
              description: >-
                (Pagination option) The number of calls to return per page,
                ranging between 1 and 100.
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
                      $ref: '#/components/schemas/AgentCall'
                    description: The list of agent calls.
              next_page:
                allOf:
                  - type: string
                    nullable: true
                    description: The cursor for the next page of results.
            title: GetCallsResponse
            refIdentifier: '#/components/schemas/GetCallsResponse'
            requiredProperties:
              - data
        examples:
          example:
            value:
              data:
                - id: <string>
                  agent_id: <string>
                  start_time: '2023-11-07T05:31:56Z'
                  end_time: '2023-11-07T05:31:56Z'
                  transcript:
                    - role: <string>
                      text: <string>
                      text_chunks:
                        - text: <string>
                          start_timestamp: 123
                      start_timestamp: 123
                      end_timestamp: 123
                      end_reason: <string>
                      tool_calls:
                        - id: <string>
                          name: <string>
                          arguments: {}
                      vad_buffer_ms: 123
                      tts_ttfb: 123
                      log_event:
                        event: <string>
                        metadata: {}
                        timestamp: 123
                      log_metric:
                        name: <string>
                        value: 123
                        timestamp: 123
                  telephony_params:
                    to: <string>
                    from: <string>
                  summary: <string>
                  status: active
                  error_message: <string>
                  deployment_id: <string>
              next_page: <string>
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    TextChunk:
      title: TextChunk
      type: object
      properties:
        text:
          type: string
          description: The text content of the chunk.
        start_timestamp:
          type: number
          format: double
          description: >-
            The starting timestamp of the text chunk in seconds relative to the
            start of the call.
      required:
        - text
        - start_timestamp
    TelephonyParams:
      title: TelephonyParams
      type: object
      description: >-
        The telephony parameters associated with the call when the call is made
        via a phone. More details can also be returned depending on the
        provider.
      properties:
        to:
          type: string
          description: The phone number of the caller.
        from:
          type: string
          description: The phone number of the agent.
      required:
        - to
        - from
    LogEvent:
      title: LogEvent
      type: object
      properties:
        event:
          type: string
          description: The event name.
        metadata:
          type: object
          additionalProperties:
            type: string
          description: Additional metadata associated with the event.
        timestamp:
          type: number
          format: double
          description: >-
            The timestamp when the event was received relative to the start of
            the call.
      required:
        - event
        - metadata
        - timestamp
    LogMetric:
      title: LogMetric
      type: object
      properties:
        name:
          type: string
          description: The name of the metric.
        value:
          type: number
          format: double
          description: The value of the metric.
        timestamp:
          type: number
          format: double
          description: >-
            The timestamp when the metric was received relative to the start of
            the call.
      required:
        - name
        - value
        - timestamp
    ToolCall:
      title: ToolCall
      type: object
      properties:
        id:
          type: string
          description: The unique identifier for the tool call.
        name:
          type: string
          description: The name of the tool that was called.
        arguments:
          type: object
          additionalProperties:
            type: string
          description: The arguments passed to the tool.
      required:
        - id
        - name
        - arguments
    AgentCallStatus:
      title: AgentCallStatus
      type: string
      enum:
        - active
        - completed
        - failed
        - cancelled
      description: The status of an agent call.
    AgentTranscript:
      title: AgentTranscript
      type: object
      properties:
        role:
          type: string
          description: >-
            The role of the participant in the conversation. Roles are `user`,
            `assistant`, or `system`. `assistant` is the agent. `system` is used
            to indicate logs during the conversation such as `log_event` or
            `log_metric`.
        text:
          type: string
          nullable: true
          description: >-
            The text content of the transcript. This is the text that was spoken
            by the user or the agent.
        text_chunks:
          type: array
          items:
            $ref: '#/components/schemas/TextChunk'
          nullable: true
          description: >-
            The chunks of text at a more granular level in the transcript with
            timestamps relative to the start of the call.
        start_timestamp:
          type: number
          format: float
          description: The start timestamp in seconds relative to the start of the call.
        end_timestamp:
          type: number
          format: float
          description: The end timestamp in seconds relative to the start of the call.
        end_reason:
          type: string
          nullable: true
          description: >-
            The reason for why the assistant turn ended. This could be
            `call_ended`, `interrupted`, or `tts_completed`.
        tool_calls:
          type: array
          items:
            $ref: '#/components/schemas/ToolCall'
          nullable: true
          description: The tool calls made during the turn.
        vad_buffer_ms:
          type: integer
          nullable: true
          description: The VAD buffer time in milliseconds.
        tts_ttfb:
          type: number
          format: float
          nullable: true
          description: The time to first byte in seconds from the agent for text-to-speech.
        log_event:
          $ref: '#/components/schemas/LogEvent'
          nullable: true
          description: The log event from user code.
        log_metric:
          $ref: '#/components/schemas/LogMetric'
          nullable: true
          description: The log metric from user code.
      required:
        - role
        - start_timestamp
        - end_timestamp
    AgentCall:
      title: AgentCall
      type: object
      properties:
        id:
          type: string
          description: The unique identifier for the agent call.
        agent_id:
          type: string
          description: The identifier of the agent associated with the call.
        start_time:
          type: string
          format: date-time
          nullable: true
          description: The start time of the agent call.
        end_time:
          type: string
          format: date-time
          nullable: true
          description: The end time of the agent call.
        transcript:
          type: array
          items:
            $ref: '#/components/schemas/AgentTranscript'
          nullable: true
          description: The transcript of the agent call.
        telephony_params:
          $ref: '#/components/schemas/TelephonyParams'
          nullable: true
          description: >-
            The telephony parameters associated with the call when the call is
            made via phone.
        summary:
          type: string
          nullable: true
          description: >-
            A summary of the agent call. This is a brief summary of the call
            that is generated by Cartesia.
        status:
          $ref: '#/components/schemas/AgentCallStatus'
          description: The status of the agent call.
        error_message:
          type: string
          nullable: true
          description: The error message, if any, associated with the call.
        deployment_id:
          type: string
          nullable: true
          description: The deployment identifier associated with the call.
      required:
        - id
        - agent_id
        - status

````