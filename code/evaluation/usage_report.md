# Token usage and cost

Provider: OpenAI. The run covers 500 requests, and 500 of them have model-written advice.

Costs are estimates from the published prices per million tokens: gpt-6-luna $0.10 input, $0.01 cached input, $0.50 output; gpt-6.2-sol $2.00 input, $0.10 cached input, $10.00 output. gpt-6-luna runs on the Flex tier at half price.

## Agent run that produced output.csv

| Model | Calls | Input tokens | of which cached | Output tokens | Total tokens | Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6-luna | 1,004 | 3,025,565 | 944,478 | 1,010,667 | 4,036,232 | 0.3614 |
| gpt-6.2-sol | 74 | 155,700 | 60,843 | 20,319 | 176,019 | 0.3990 |
| **Total** | 1,078 | 3,181,265 | 1,005,321 | 1,030,986 | 4,212,251 | 0.7604 |

Average per request over 500 requests: 2.16 calls, 8,425 tokens, $0.00152.

Answers are cached on disk. A repeated run reads them without paying again, and this table counts the tokens recorded when each answer was first made. Calls that returned no usable answer appear only in the last section.

## One-time preparation

Descriptions of the 88 images and videos, stored in `media_notes.json` and reused by every run.

| Model | Calls | Input tokens | of which cached | Output tokens | Total tokens | Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6-luna | 91 | 376,662 | 0 | 67,466 | 444,128 | 0.0357 |
| **Total** | 91 | 376,662 | 0 | 67,466 | 444,128 | 0.0357 |

Average per request over 500 requests: 0.18 calls, 888 tokens, $0.00007.

## Evaluator

| Model | Calls | Input tokens | of which cached | Output tokens | Total tokens | Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6-luna | 504 | 3,197,599 | 0 | 613,322 | 3,810,921 | 0.3132 |
| **Total** | 504 | 3,197,599 | 0 | 613,322 | 3,810,921 | 0.3132 |

Average per request over 500 requests: 1.01 calls, 7,622 tokens, $0.00063.

## Everything paid during development

$3.75 across 4,889 calls, including trials and earlier prompts.
