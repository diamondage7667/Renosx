# Speech-to-Text (Batch)

> Transcribes audio files into text using Cartesia's Speech-to-Text API.

Upload an audio file and receive a complete transcription response. Supports arbitrarily long audio files with automatic intelligent chunking for longer audio.

**Supported audio formats:** flac, m4a, mp3, mp4, mpeg, mpga, oga, ogg, wav, webm

**Response format:** Returns JSON with transcribed text, duration, and language. Include `timestamp_granularities: ["word"]` to get word-level timestamps.
**Pricing:** Batch transcription is priced at **1 credit per 2 seconds** of audio processed.

<Note>
For migrating from the OpenAI SDK, see our [OpenAI Whisper to Cartesia Ink Migration Guide](/api-reference/stt/migrate-from-open-ai).
</Note>

## OpenAPI

````yaml latest.yml post /stt
paths:
  path: /stt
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
      query:
        encoding:
          schema:
            - type: enum<string>
              enum:
                - pcm_s16le
                - pcm_s32le
                - pcm_f16le
                - pcm_f32le
                - pcm_mulaw
                - pcm_alaw
              required: false
              title: STTEncoding
              description: >-
                The encoding format to process the audio as. If not specified,
                the audio file will be decoded automatically.


                **Supported formats:**

                - `pcm_s16le` - 16-bit signed integer PCM, little-endian
                (recommended for best performance)

                - `pcm_s32le` - 32-bit signed integer PCM, little-endian

                - `pcm_f16le` - 16-bit floating point PCM, little-endian

                - `pcm_f32le` - 32-bit floating point PCM, little-endian

                - `pcm_mulaw` - 8-bit μ-law encoded PCM

                - `pcm_alaw` - 8-bit A-law encoded PCM
        sample_rate:
          schema:
            - type: integer
              required: false
              description: 'The sample rate of the audio in Hz. '
            - type: 'null'
              required: false
              description: 'The sample rate of the audio in Hz. '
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
      multipart/form-data:
        schemaArray:
          - type: object
            properties:
              file:
                allOf:
                  - type: string
                    format: binary
              model:
                allOf:
                  - description: >-
                      ID of the model to use for transcription. Use
                      `ink-whisper` for the latest Cartesia Whisper model.
                    type: string
              language:
                allOf:
                  - description: >-
                      The language of the input audio in ISO-639-1 format.
                      Defaults to `en`.
                    enum:
                      - en
                      - zh
                      - de
                      - es
                      - ru
                      - ko
                      - fr
                      - ja
                      - pt
                      - tr
                      - pl
                      - ca
                      - nl
                      - ar
                      - sv
                      - it
                      - id
                      - hi
                      - fi
                      - vi
                      - he
                      - uk
                      - el
                      - ms
                      - cs
                      - ro
                      - da
                      - hu
                      - ta
                      - 'no'
                      - th
                      - ur
                      - hr
                      - bg
                      - lt
                      - la
                      - mi
                      - ml
                      - cy
                      - sk
                      - te
                      - fa
                      - lv
                      - bn
                      - sr
                      - az
                      - sl
                      - kn
                      - et
                      - mk
                      - br
                      - eu
                      - is
                      - hy
                      - ne
                      - mn
                      - bs
                      - kk
                      - sq
                      - sw
                      - gl
                      - mr
                      - pa
                      - si
                      - km
                      - sn
                      - yo
                      - so
                      - af
                      - oc
                      - ka
                      - be
                      - tg
                      - sd
                      - gu
                      - am
                      - yi
                      - lo
                      - uz
                      - fo
                      - ht
                      - ps
                      - tk
                      - nn
                      - mt
                      - sa
                      - lb
                      - my
                      - bo
                      - tl
                      - mg
                      - as
                      - tt
                      - haw
                      - ln
                      - ha
                      - ba
                      - jw
                      - su
                      - yue
                    type: string
                    nullable: true
              timestamp_granularities[]:
                allOf:
                  - description: >-
                      The timestamp granularities to populate for this
                      transcription. Currently only `word` level timestamps are
                      supported.
                    type: array
                    items:
                      $ref: '#/components/schemas/TimestampGranularity'
                    nullable: true
            required: true
        examples:
          example:
            value:
              model: <string>
              language: en
              timestamp_granularities[]:
                - word
  response:
    '200':
      application/json:
        schemaArray:
          - type: object
            properties:
              text:
                allOf:
                  - type: string
                    description: The transcribed text.
              language:
                allOf:
                  - type: string
                    nullable: true
                    description: The specified language of the input audio.
              duration:
                allOf:
                  - type: number
                    format: double
                    nullable: true
                    description: The duration of the input audio in seconds.
              words:
                allOf:
                  - type: array
                    items:
                      $ref: '#/components/schemas/TranscriptionWord'
                    nullable: true
                    description: >-
                      Word-level timestamps showing the start and end time of
                      each word. Only included when `[word]` is passed into
                      `timestamp_granularities[]`.
            title: TranscriptionResponse
            refIdentifier: '#/components/schemas/TranscriptionResponse'
            requiredProperties:
              - text
        examples:
          example:
            value:
              text: <string>
              language: <string>
              duration: 123
              words:
                - word: <string>
                  start: 123
                  end: 123
        description: ''
  deprecated: false
  type: path
components:
  schemas:
    TimestampGranularity:
      title: TimestampGranularity
      type: string
      enum:
        - word
      description: >-
        The granularity of timestamps to include in the response.


        Currently only `word` level timestamps are supported, providing start
        and end times for each word.
    TranscriptionWord:
      title: TranscriptionWord
      type: object
      properties:
        word:
          type: string
          description: The transcribed word.
        start:
          type: number
          format: double
          description: Start time of the word in seconds.
        end:
          type: number
          format: double
          description: End time of the word in seconds.
      required:
        - word
        - start
        - end

````

# Speech-to-Text (Streaming)

# Migrating From OpenAI Whisper to Cartesia Ink

> Use Cartesia's Batch Speech-to-Text API with OpenAI's client libraries

<Info>
  Batch Speech-to-Text: This documentation covers OpenAI SDK compatibility for Cartesia Ink's batched transcription endpoint.

  For real-time transcription, use our [Streaming STT endpoint](/api-reference/stt/stt).
</Info>

Cartesia's Batch Speech-to-Text API is compatible with OpenAI's client libraries, enabling seamless migration from OpenAI Whisper.

## Endpoints

**Cartesia Native:** `/stt` - Full feature support\
**OpenAI Compatible:** `/audio/transcriptions` - Drop-in replacement for Whisper on the OpenAI SDK

## Migration Guide for OpenAI SDK

Replace your OpenAI base URL with `https://api.cartesia.ai` to use the compatibility layer for Cartesia:

### Parameter Support

**Supported Parameters**:

* `file` - The audio file to transcribe
* `model` - Use `ink-whisper` for Cartesia's latest model
* `language` - Input audio language (ISO-639-1 format)
* `timestamp_granularities` - Include `["word"]` to get word-level timestamps

**Response Format**: Always returns JSON with transcribed text, duration, language, and optionally word timestamps.

For the complete parameter reference, see our [Batch STT API documentation](/api-reference/stt/transcribe).

### Python Example

```python  theme={null}
from openai import OpenAI

client = OpenAI(
    api_key="your-cartesia-api-key",
    base_url="https://api.cartesia.ai"
)

with open("audio.wav", "rb") as audio_file:
    transcript = client.audio.transcriptions.create(
        file=audio_file,
        model="ink-whisper",
        language="en",
        timestamp_granularities=["word"]
    )
    
print(transcript.text)
```

### Node.js Example

```typescript  theme={null}
import OpenAI from 'openai';
import fs from 'fs';

const client = new OpenAI({
  apiKey: 'your-cartesia-api-key',
  baseURL: 'https://api.cartesia.ai'
});

const transcription = await client.audio.transcriptions.create({
  file: fs.createReadStream('audio.wav'),
  model: 'ink-whisper',
  language: 'en',
  timestamp_granularities: ['word']
});

console.log(transcription.text);
```

## Direct API Usage

Both endpoints accept identical parameters and return the same JSON response format:

### Cartesia Native Endpoint

```bash  theme={null}
curl -X POST https://api.cartesia.ai/stt \
  -H "X-API-Key: your-cartesia-api-key" \
  -F "file=@audio.wav" \
  -F "model=ink-whisper" \
  -F "language=en" \
  -F "timestamp_granularities[]=word"
```

### OpenAI-Compatible Endpoint

```bash  theme={null}
curl -X POST https://api.cartesia.ai/audio/transcriptions \
  -H "X-API-Key: your-cartesia-api-key" \
  -F "file=@audio.wav" \
  -F "model=ink-whisper" \
  -F "language=en" \
  -F "timestamp_granularities[]=word"
```

## Migration from OpenAI

To migrate from OpenAI's Whisper API to Cartesia:

1. **Update the base URL**: Change from `https://api.openai.com/v1` to `https://api.cartesia.ai`
2. **Update authentication**: Replace your OpenAI API key with your Cartesia API key
3. **Update model names**: Use `ink-whisper` instead of OpenAI's model names
4. **Keep the same endpoint**: Continue using `/audio/transcriptions`
5. **Avoid unsupported parameters**: Remove `prompt`, `temperature`, and `response_format` parameters
6. **Use timestamp\_granularities (Optional)**: Add `timestamp_granularities: ["word"]` to get word-level timestamps

The core functionality remains the same, with JSON responses containing transcribed text and optional word timestamps.
