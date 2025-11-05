# List Metric Results

> Paginated list of metric results. Filter results using the query parameters,

## OpenAPI

````yaml latest.yml get /agents/metrics/results
paths:
  path: /agents/metrics/results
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
              required: false
              description: The ID of the agent.
            - type: 'null'
              required: false
              description: The ID of the agent.
        deployment_id:
          schema:
            - type: string
              required: false
              description: The ID of the deployment.
            - type: 'null'
              required: false
              description: The ID of the deployment.
        metric_id:
          schema:
            - type: string
              required: false
              description: The ID of the metric.
            - type: 'null'
              required: false
              description: The ID of the metric.
        call_id:
          schema:
            - type: string
              required: false
              description: The ID of the call.
            - type: 'null'
              required: false
              description: The ID of the call.
        starting_after:
          schema:
            - type: string
              required: false
              description: >-
                A cursor to use in pagination. `starting_after` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                ending with `metric_result_abc123`, your subsequent call can
                include `starting_after=metric_result_abc123` to fetch the next
                page of the list.
            - type: 'null'
              required: false
              description: >-
                A cursor to use in pagination. `starting_after` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                ending with `metric_result_abc123`, your subsequent call can
                include `starting_after=metric_result_abc123` to fetch the next
                page of the list.
        ending_before:
          schema:
            - type: string
              required: false
              description: >-
                A cursor to use in pagination. `ending_before` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                starting with `metric_result_abc123`, your subsequent call can
                include `ending_before=metric_result_abc123` to fetch the
                previous page of the list.
            - type: 'null'
              required: false
              description: >-
                A cursor to use in pagination. `ending_before` is a metric
                result ID that defines your place in the list. For example, if
                you make a /metrics/results request and receive 100 objects,
                starting with `metric_result_abc123`, your subsequent call can
                include `ending_before=metric_result_abc123` to fetch the
                previous page of the list.
        limit:
          schema:
            - type: integer
              required: false
              description: >-
                The number of metric results to return per page, ranging between
                1 and 100.
            - type: 'null'
              required: false
              description: >-
                The number of metric results to return per page, ranging between
                1 and 100.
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
                      $ref: '#/components/schemas/MetricResult'
                    description: List of metric results.
              has_more:
                allOf:
                  - type: boolean
                    description: >-
                      Whether there are more metric results to fetch (using
                      `starting_after=id`, where id is the ID of the last
                      MetricResult in the current response).
              next_page:
                allOf:
                  - type: string
                    nullable: true
                    description: The cursor for the next page of results.
            title: ListMetricResultsResponse
            refIdentifier: '#/components/schemas/ListMetricResultsResponse'
            requiredProperties:
              - data
              - has_more
        examples:
          example:
            value:
              data:
                - id: <string>
                  metricId: <string>
                  metricName: <string>
                  summary: <string>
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
                  agentId: <string>
                  callId: <string>
                  deploymentId: <string>
                  result: <string>
                  jsonResult: {}
                  value: <any>
                  status: completed
                  runId: <string>
                  createdAt: '2023-11-07T05:31:56Z'
              has_more: true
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
    AgentMetricResultStatus:
      title: AgentMetricResultStatus
      type: string
      enum:
        - completed
        - failed
      description: >-
        The status of an agent metric result. `failed` indicates that the metric
        result was not computed or parsed properly.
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
    MetricResult:
      title: MetricResult
      type: object
      properties:
        id:
          type: string
          description: The unique identifier for the metric result.
        metricId:
          type: string
          description: The identifier of the metric being measured.
        metricName:
          type: string
          description: The name of the metric being measured.
        summary:
          type: string
          description: A summary of the transcript of the call.
        transcript:
          type: array
          items:
            $ref: '#/components/schemas/AgentTranscript'
          nullable: true
          description: The transcript of the call.
        agentId:
          type: string
          description: The identifier of the agent associated with the metric result.
        callId:
          type: string
          description: The identifier of the call associated with the metric result.
        deploymentId:
          type: string
          description: The identifier of the deployment associated with the metric result.
        result:
          type: string
          description: The raw result of the metric in a string format.
        jsonResult:
          type: object
          additionalProperties: true
          nullable: true
          description: The structured JSON result of the metric.
        value:
          nullable: true
          description: The value of the metric result.
        status:
          $ref: '#/components/schemas/AgentMetricResultStatus'
          description: The status of the metric result.
        runId:
          type: string
          nullable: true
          description: >-
            The identifier of the run associated with the metric result, if
            applicable.
        createdAt:
          type: string
          format: date-time
          description: The UTC timestamp when the metric result was created.
      required:
        - id
        - metricId
        - metricName
        - summary
        - agentId
        - callId
        - deploymentId
        - result
        - status
        - createdAt

````