# Text to Speech (Bytes)

## OpenAPI

````yaml latest.yml post /tts/bytes
paths:
  path: /tts/bytes
  method: post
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
    body:
      application/json:
        schemaArray:
          - type: object
            properties:
              model_id:
                allOf:
                  - type: string
                    description: >-
                      The ID of the model to use for the generation. See
                      [Models](/build-with-cartesia/tts-models) for available
                      models.
              transcript:
                allOf:
                  - type: string
              voice:
                allOf:
                  - $ref: '#/components/schemas/TTSRequestVoiceSpecifier'
              language:
                allOf:
                  - $ref: '#/components/schemas/SupportedLanguage'
                    nullable: true
              generation_config:
                allOf:
                  - $ref: '#/components/schemas/GenerationConfig'
              output_format:
                allOf:
                  - $ref: '#/components/schemas/OutputFormat'
              save:
                allOf:
                  - type: boolean
                    nullable: true
                    default: false
                    description: >-
                      Whether to save the generated audio file. When true, the
                      response will include a `Cartesia-File-ID` header.
              pronunciation_dict_id:
                allOf:
                  - type: string
                    nullable: true
                    description: >-
                      The ID of a pronunciation dictionary to use for the
                      generation. Pronunciation dictionaries are supported by
                      `sonic-3` models and newer.
              speed:
                allOf:
                  - $ref: '#/components/schemas/ModelSpeed'
            required: true
            title: TTSRequest
            refIdentifier: '#/components/schemas/TTSRequest'
            requiredProperties:
              - model_id
              - transcript
              - voice
              - output_format
        examples:
          example:
            value:
              model_id: <string>
              transcript: <string>
              voice:
                mode: id
                id: <string>
              language: en
              generation_config:
                volume: 1
                speed: 1
                emotion: neutral
              output_format:
                container: raw
                encoding: pcm_f32le
                sample_rate: 8000
              save: false
              pronunciation_dict_id: <string>
              speed: normal
  response:
    '200':
      audio/wav:
        schemaArray:
          - type: file
            contentEncoding: binary
        examples:
          example: {}
        description: OK
    '204': {}
  deprecated: false
  type: path
components:
  schemas:
    ModelSpeed:
      title: ModelSpeed
      deprecated: true
      type: string
      default: normal
      enum:
        - slow
        - normal
        - fast
      description: >-
        Use `generation_config.speed` for sonic-3.

        Speed setting for the model. Defaults to `normal`.

        This feature is experimental and may not work for all voices.

        Influences the speed of the generated speech. Faster speeds may reduce
        hallucination rate.
    GenerationConfig:
      title: GenerationConfig
      type: object
      description: >-
        Configure the various attributes of the generated speech. These are only
        for `sonic-3` and have no effect on earlier models.


        See [Volume, Speed, and Emotion in
        Sonic-3](/build-with-cartesia/sonic-3/volume-speed-emotion) for a guide
        on this option.
      properties:
        volume:
          type: number
          format: double
          default: 1
          description: >-
            Adjust the volume of the generated speech between 0.5x and 2.0x the
            original volume (default is 1.0x). Valid values are between [0.5,
            2.0] inclusive.
        speed:
          type: number
          format: double
          default: 1
          description: >-
            Adjust the speed of the generated speech between 0.6x and 1.5x the
            original speed (default is 1.0x). Valid values are between [0.6,
            1.5] inclusive.
        emotion:
          description: Guide the emotion of the generated speech.
          $ref: '#/components/schemas/Emotion'
    Emotion:
      title: Emotion
      type: string
      description: >-
        The primary emotions are `neutral`, `calm`, `angry`, `content`, `sad`,
        `scared`. For more options, see [Prompting
        Sonic-3](/build-with-cartesia/prompting-sonic-3#emotion-controls).
      enum:
        - neutral
        - happy
        - excited
        - enthusiastic
        - elated
        - euphoric
        - triumphant
        - amazed
        - surprised
        - flirtatious
        - curious
        - content
        - peaceful
        - serene
        - calm
        - grateful
        - affectionate
        - trust
        - sympathetic
        - anticipation
        - mysterious
        - angry
        - mad
        - outraged
        - frustrated
        - agitated
        - threatened
        - disgusted
        - contempt
        - envious
        - sarcastic
        - ironic
        - sad
        - dejected
        - melancholic
        - disappointed
        - hurt
        - guilty
        - bored
        - tired
        - rejected
        - nostalgic
        - wistful
        - apologetic
        - hesitant
        - insecure
        - confused
        - resigned
        - anxious
        - panicked
        - alarmed
        - scared
        - proud
        - confident
        - distant
        - skeptical
        - contemplative
        - determined
    SupportedLanguage:
      title: SupportedLanguage
      type: string
      enum:
        - en
        - fr
        - de
        - es
        - pt
        - zh
        - ja
        - hi
        - it
        - ko
        - nl
        - pl
        - ru
        - sv
        - tr
        - tl
        - bg
        - ro
        - ar
        - cs
        - el
        - fi
        - hr
        - ms
        - sk
        - da
        - ta
        - uk
        - hu
        - 'no'
        - vi
        - bn
        - th
        - he
        - ka
        - id
        - te
        - gu
        - kn
        - ml
        - mr
        - pa
      description: >-
        The language that the given voice should speak the transcript in. For
        valid options, see [Models](/build-with-cartesia/tts-models).
    OutputFormat:
      title: OutputFormat
      oneOf:
        - type: object
          title: RAWOutputFormat
          allOf:
            - type: object
              properties:
                container:
                  type: string
                  enum:
                    - raw
            - $ref: '#/components/schemas/RawOutputFormat'
          required:
            - container
        - type: object
          title: WAVOutputFormat
          allOf:
            - type: object
              properties:
                container:
                  type: string
                  enum:
                    - wav
            - $ref: '#/components/schemas/WAVOutputFormat'
          required:
            - container
        - type: object
          title: MP3OutputFormat
          allOf:
            - type: object
              properties:
                container:
                  type: string
                  enum:
                    - mp3
            - $ref: '#/components/schemas/MP3OutputFormat'
          required:
            - container
    RawOutputFormat:
      title: RawOutputFormat
      type: object
      properties:
        encoding:
          $ref: '#/components/schemas/RawEncoding'
        sample_rate:
          type: integer
          enum:
            - 8000
            - 16000
            - 22050
            - 24000
            - 44100
            - 48000
      required:
        - encoding
        - sample_rate
    RawEncoding:
      title: RawEncoding
      type: string
      enum:
        - pcm_f32le
        - pcm_s16le
        - pcm_mulaw
        - pcm_alaw
    WAVOutputFormat:
      title: WAVOutputFormat
      type: object
      properties: {}
      allOf:
        - $ref: '#/components/schemas/RawOutputFormat'
    MP3OutputFormat:
      title: MP3OutputFormat
      type: object
      properties:
        sample_rate:
          type: integer
          enum:
            - 8000
            - 16000
            - 22050
            - 24000
            - 44100
            - 48000
        bit_rate:
          type: integer
          enum:
            - 32000
            - 64000
            - 96000
            - 128000
            - 192000
      required:
        - sample_rate
        - bit_rate
    TTSRequestVoiceSpecifier:
      title: TTSRequestVoiceSpecifier
      type: object
      properties:
        mode:
          type: string
          enum:
            - id
        id:
          $ref: '#/components/schemas/VoiceId'
      required:
        - mode
        - id
    VoiceId:
      title: VoiceId
      type: string
      description: The ID of the voice.

````

# Text to Speech (SSE)

## OpenAPI

````yaml latest.yml post /tts/sse
paths:
  path: /tts/sse
  method: post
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
    body:
      application/json:
        schemaArray:
          - type: object
            properties:
              model_id:
                allOf:
                  - type: string
                    description: >-
                      The ID of the model to use for the generation. See
                      [Models](/build-with-cartesia/tts-models) for available
                      models.
              transcript:
                allOf:
                  - type: string
              voice:
                allOf:
                  - $ref: '#/components/schemas/TTSRequestVoiceSpecifier'
              output_format:
                allOf:
                  - $ref: '#/components/schemas/SSEOutputFormat'
              generation_config:
                allOf:
                  - $ref: '#/components/schemas/GenerationConfig'
              language:
                allOf:
                  - $ref: '#/components/schemas/SupportedLanguage'
              speed:
                allOf:
                  - $ref: '#/components/schemas/ModelSpeed'
                    deprecated: true
              add_timestamps:
                allOf:
                  - type: boolean
                    nullable: true
                    default: false
                    description: >-
                      Whether to return word-level timestamps. If `false`
                      (default), no word timestamps will be produced at all. If
                      `true`, the server will return timestamp events containing
                      word-level timing information.
              add_phoneme_timestamps:
                allOf:
                  - type: boolean
                    nullable: true
                    default: false
                    description: >-
                      Whether to return phoneme-level timestamps. If `false`
                      (default), no phoneme timestamps will be produced. If
                      `true`, the server will return timestamp events containing
                      phoneme-level timing information.
              use_normalized_timestamps:
                allOf:
                  - type: boolean
                    nullable: true
                    description: >-
                      Whether to use normalized timestamps (True) or original
                      timestamps (False).
              pronunciation_dict_id:
                allOf:
                  - type: string
                    nullable: true
                    description: >-
                      The ID of a pronunciation dictionary to use for the
                      generation. Pronunciation dictionaries are supported by
                      `sonic-3` models and newer.
              context_id:
                allOf:
                  - $ref: '#/components/schemas/ContextID'
                    nullable: true
                    description: Optional context ID for this request.
            required: true
            title: TTSSSERequest
            refIdentifier: '#/components/schemas/TTSSSERequest'
            requiredProperties:
              - model_id
              - transcript
              - voice
              - output_format
        examples:
          example:
            value:
              model_id: <string>
              transcript: <string>
              voice:
                mode: id
                id: <string>
              output_format:
                container: raw
                encoding: pcm_f32le
                sample_rate: 8000
              generation_config:
                volume: 1
                speed: 1
                emotion: neutral
              language: en
              speed: normal
              add_timestamps: false
              add_phoneme_timestamps: false
              use_normalized_timestamps: true
              pronunciation_dict_id: <string>
              context_id: <string>
  response:
    '204': {}
  deprecated: false
  type: path
components:
  schemas:
    ContextID:
      title: ContextID
      type: string
      description: >-
        A unique identifier for the context. You can use any unique identifier,
        like a UUID or human ID.


        Some customers use unique identifiers from their own systems (such as
        conversation IDs) as context IDs.
    ModelSpeed:
      title: ModelSpeed
      deprecated: true
      type: string
      default: normal
      enum:
        - slow
        - normal
        - fast
      description: >-
        Use `generation_config.speed` for sonic-3.

        Speed setting for the model. Defaults to `normal`.

        This feature is experimental and may not work for all voices.

        Influences the speed of the generated speech. Faster speeds may reduce
        hallucination rate.
    GenerationConfig:
      title: GenerationConfig
      type: object
      description: >-
        Configure the various attributes of the generated speech. These are only
        for `sonic-3` and have no effect on earlier models.


        See [Volume, Speed, and Emotion in
        Sonic-3](/build-with-cartesia/sonic-3/volume-speed-emotion) for a guide
        on this option.
      properties:
        volume:
          type: number
          format: double
          default: 1
          description: >-
            Adjust the volume of the generated speech between 0.5x and 2.0x the
            original volume (default is 1.0x). Valid values are between [0.5,
            2.0] inclusive.
        speed:
          type: number
          format: double
          default: 1
          description: >-
            Adjust the speed of the generated speech between 0.6x and 1.5x the
            original speed (default is 1.0x). Valid values are between [0.6,
            1.5] inclusive.
        emotion:
          description: Guide the emotion of the generated speech.
          $ref: '#/components/schemas/Emotion'
    Emotion:
      title: Emotion
      type: string
      description: >-
        The primary emotions are `neutral`, `calm`, `angry`, `content`, `sad`,
        `scared`. For more options, see [Prompting
        Sonic-3](/build-with-cartesia/prompting-sonic-3#emotion-controls).
      enum:
        - neutral
        - happy
        - excited
        - enthusiastic
        - elated
        - euphoric
        - triumphant
        - amazed
        - surprised
        - flirtatious
        - curious
        - content
        - peaceful
        - serene
        - calm
        - grateful
        - affectionate
        - trust
        - sympathetic
        - anticipation
        - mysterious
        - angry
        - mad
        - outraged
        - frustrated
        - agitated
        - threatened
        - disgusted
        - contempt
        - envious
        - sarcastic
        - ironic
        - sad
        - dejected
        - melancholic
        - disappointed
        - hurt
        - guilty
        - bored
        - tired
        - rejected
        - nostalgic
        - wistful
        - apologetic
        - hesitant
        - insecure
        - confused
        - resigned
        - anxious
        - panicked
        - alarmed
        - scared
        - proud
        - confident
        - distant
        - skeptical
        - contemplative
        - determined
    SupportedLanguage:
      title: SupportedLanguage
      type: string
      enum:
        - en
        - fr
        - de
        - es
        - pt
        - zh
        - ja
        - hi
        - it
        - ko
        - nl
        - pl
        - ru
        - sv
        - tr
        - tl
        - bg
        - ro
        - ar
        - cs
        - el
        - fi
        - hr
        - ms
        - sk
        - da
        - ta
        - uk
        - hu
        - 'no'
        - vi
        - bn
        - th
        - he
        - ka
        - id
        - te
        - gu
        - kn
        - ml
        - mr
        - pa
      description: >-
        The language that the given voice should speak the transcript in. For
        valid options, see [Models](/build-with-cartesia/tts-models).
    SSEOutputFormat:
      title: SSEOutputFormat
      type: object
      properties:
        container:
          type: string
          enum:
            - raw
        encoding:
          $ref: '#/components/schemas/RawEncoding'
        sample_rate:
          type: integer
          enum:
            - 8000
            - 16000
            - 22050
            - 24000
            - 44100
            - 48000
      required:
        - container
        - encoding
        - sample_rate
    RawEncoding:
      title: RawEncoding
      type: string
      enum:
        - pcm_f32le
        - pcm_s16le
        - pcm_mulaw
        - pcm_alaw
    TTSRequestVoiceSpecifier:
      title: TTSRequestVoiceSpecifier
      type: object
      properties:
        mode:
          type: string
          enum:
            - id
        id:
          $ref: '#/components/schemas/VoiceId'
      required:
        - mode
        - id
    VoiceId:
      title: VoiceId
      type: string
      description: The ID of the voice.

````

# Text to Speech (WebSocket)

# Contexts

<Info>
  This is a hands-on guide to input streaming using WebSocket contexts. For a conceptual overview of how input streaming works in Sonic, see the [input streaming guide](/build-with-cartesia/capability-guides/stream-inputs-using-continuations).
</Info>

> In many real time use cases, you don't have your transcripts available upfront—like when you're generating them using an LLM. For these cases, Sonic supports input streaming.

The context IDs you pass to the Cartesia API identify speech contexts. Contexts maintain prosody between their inputs—so you can send a transcript in multiple parts and receive seamless speech in return.

To stream in inputs on a context, just pass a `continue` flag (set to `true`) for every input that you expect will be followed by more inputs. (By default, this flag is set to `false`.)

To finish a context, just set `continue` to `false`. If you do not know the last transcript in advance, you can send an input with an empty transcript and `continue` set to `false`.

<Note>Contexts automatically expire 1 second after the last audio output is streamed out. Attempting to send another input on the same context ID after expiry is not supported.</Note>

<ParamField body="continue" type="boolean" default={false}>
  Whether this input may be followed by more inputs.
</ParamField>

### Input Format

1. Inputs on the same context must keep all fields except `transcript`, `continue`, and `duration` the same.
2. Transcripts are concatenated verbatim, so make sure they form a valid transcript when joined together. Make sure to include any spaces between words or punctuations as necessary. For example, in languages with spaces, you should include a space at the end of the preceding transcript, e.g. transcript 1 is `Thanks for coming, ` and transcript 2 is `it was great to see you.`

### Example

Let's say you're trying to generate speech for "Hello, Sonic! I'm streaming inputs." You should stream in the following inputs (repeated fields omitted for brevity). Note: all other fields (e.g. `model_id`, `language`) are required and should be passed unchanged between requests with input streaming.

```json Input Streaming theme={null}
{"transcript": "Hello, Sonic!", "continue": true, "context_id": "happy-monkeys-fly"}
{"transcript": " I'm streaming ", "continue": true, "context_id": "happy-monkeys-fly"}
{"transcript": "inputs.", "continue": false, "context_id": "happy-monkeys-fly"}
```

If you don't know the last transcript in advance, you can send an input with an empty transcript and `continue` set to `false`:

```json Input Streaming theme={null}
{"transcript": "Hello, Sonic!", "continue": true, "context_id": "happy-monkeys-fly"}
{"transcript": " I'm streaming ", "continue": true, "context_id": "happy-monkeys-fly"}
{"transcript": "inputs.", "continue": true, "context_id": "happy-monkeys-fly"}
{"transcript": "", "continue": false, "context_id": "happy-monkeys-fly"}
```

### Output

You will only receive `done: true` after outputs for the entire context have been returned.

Outputs for a given context will always be in order of the inputs you streamed in. (That is, if you send input A and then input B on a context, you will first receive the chunks corresponding to input A, and then the chunks corresponding to input B.)

## Cancelling Requests

You may also cancel outgoing requests through the websocket.

To cancel a request, send a JSON message with the following structure:

```json WebSocket Request theme={null}
{
  "context_id": "happy-monkeys-fly",
  "cancel": true
}
```

When you send a cancel request:

1. It will only halt requests that have not begun generating a response yet.
2. Any currently generating request will continue sending responses until completion.

<Note>
  The `context_id` in the cancel request should match the `context_id` of the request you want to cancel.
</Note>
# Context Flushing and Flush IDs

> Learn about managing multiple transcript generations with context flushing.

## Overview

When using [context IDs with the WebSocket API](/api-reference/tts/working-with-web-sockets/contexts), all audio chunks for transcripts submitted to a single context share the same context ID. This makes it difficult to determine which audio chunks correspond to specific transcript submissions.

While this behavior works well for streaming audio, some implementations require the ability to map audio chunks back to their originating transcripts.

<Frame caption="Flushing allows you to convert N transcripts into N generators.">
  <img src="https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=8273e8b399c0d7ee69d6a8365512facb" alt="context_flushing" data-og-width="19315" width="19315" data-og-height="6550" height="6550" data-path="assets/images/api_reference_flushing.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?w=280&fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=ca99441a9763c8ac2f4d5782fd97bd50 280w, https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?w=560&fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=d2390aee6b1a886c69384abbba3b1a9e 560w, https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?w=840&fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=f1a7bf787f9776ee58612db2992c9856 840w, https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?w=1100&fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=f424d4a3c24796d207213ccbd07393a0 1100w, https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?w=1650&fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=dbe601887c4664d3ab2d487d1c622297 1650w, https://mintcdn.com/cartesia-2650f86a/hwxvcrAswl9LXrPR/assets/images/api_reference_flushing.png?w=2500&fit=max&auto=format&n=hwxvcrAswl9LXrPR&q=85&s=7fd873dbc1dbbd7ffa1cc9ecf11e497a 2500w" />
</Frame>

## Manual Flushing

Manual flushing creates clear boundaries between transcript submissions within the same context.

### How It Works

Each time you trigger a manual flush, the system increments a `flush_id` counter. This ID is included in corresponding response audio chunk payloads, allowing you to track which transcript generated specific audio chunks.

### Implementation

To trigger a manual flush:

1. Send a request with these parameters:
   * `continue=True` (indicates you're continuing with the same context)
   * `flush=True` (triggering the flush operation)
   * Empty transcript
   * Same context ID as your previous request

### Example Flow

```
1. Submit transcript 1 on context 1
2. Flush context 1
3. Submit transcript 2 on context 1
```

In this flow:

* All audio chunks from transcript 1 will have `flush_id=1`
* The manual flush increments the ID
* All audio chunks from transcript 2 will have `flush_id=2`

## Payload Structure

Each audio chunk payload includes a `flush_id` field that serves as a transcript identifier. This ID increments with each manual flush operation, creating a clear boundary between transcript submissions.

## When to Use Manual Flushing

Consider using manual flushing when:

* You need to associate audio chunks with their originating transcripts
* Your application architecture expects a one-to-one relationship between transcripts and response streams
* You're integrating with frameworks that assume each transcript has a corresponding generator

This feature is particularly helpful when using multiple providers, as it aligns the Cartesia API with systems that expect discrete generator responses per transcript.
