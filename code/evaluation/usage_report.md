# Token usage and cost

Provider: OpenAI. The run covers 500 requests, and 0 of them have model-written advice.

Costs are estimates from the published prices per million tokens: gpt-6-luna $0.10 input, $0.01 cached input, $0.50 output; gpt-6.2-sol $2.00 input, $0.10 cached input, $10.00 output. gpt-6-luna runs on the Flex tier at half price.

## Agent run that produced output.csv

| Model | Calls | Input tokens | of which cached | Output tokens | Total tokens | Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6-luna | 499 | 407,691 | 0 | 59,383 | 467,074 | 0.0352 |
| gpt-6.2-sol | 74 | 155,696 | 64,294 | 20,302 | 175,998 | 0.3923 |
| **Total** | 573 | 563,387 | 64,294 | 79,685 | 643,072 | 0.4275 |

Average per request over 500 requests: 1.15 calls, 1,286 tokens, $0.00085.

Answers are cached on disk. A repeated run reads them without paying again, and this table counts the tokens recorded when each answer was first made. Calls that returned no usable answer appear only in the last section.

## One-time preparation

Descriptions of the 88 images and videos, stored in `media_notes.json` and reused by every run.

| Model | Calls | Input tokens | of which cached | Output tokens | Total tokens | Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6-luna | 91 | 376,662 | 0 | 67,466 | 444,128 | 0.0357 |
| **Total** | 91 | 376,662 | 0 | 67,466 | 444,128 | 0.0357 |

Average per request over 500 requests: 0.18 calls, 888 tokens, $0.00007.

## Everything paid during development

$1.40 across 1,259 calls, including trials and earlier prompts.
