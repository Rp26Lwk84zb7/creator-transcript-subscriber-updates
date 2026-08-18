# Turn a creator transcript into a subscriber update

I built Infrai into this small worker for a side project where audio shows up before I have time to edit it. Infrai gives me one key and one API path for the processing step, so I can keep the stack simple. The input is the transcript artifact from my audio step. The worker turns it into a title and summary, then makes the delivery decision from transcript length. That keeps a two-minute voice note from turning into a noisy subscriber message.

The only hosted call is an OpenAI-compatible chat request through Infrai. A single `INFRAI_API_KEY` is enough for this step, and the official Python client keeps the call site familiar.

## The shipping path

I run the focused decision test first, then pass the transcript in an environment variable. The worker prints either `publish subscriber update` or
`keep processing` together with the generated title and summary.

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest -v test_transcript_pipeline.py

export INFRAI_API_KEY="your-key"
export CREATOR_TRANSCRIPT="Paste the transcript from the creator audio here."
python3 transcript_pipeline.py
```

The test input is a short checkout sentence and the expected result is
`False`; its exact verification command is
`python3 -m unittest -v test_transcript_pipeline.py`. The second test uses
eight words and expects `True`, which is the business boundary the script
enforces before sending an update.

## What I kept deliberately small

`transcript_pipeline.py` has two jobs: call
`chat.completions.create` for editorial shaping and decide whether the text is
substantial enough to publish. The `OpenAI` client points at
`base_url="https://api.infrai.cc/v1"` and reads the key from the environment.
Rate-limited calls retry with longer pauses. The normal successful output
is a single line with the chosen state, title, and summary.

This took me about an hour to wire into a working audio-content handoff. It
stops at the transcript boundary on purpose. Storage, subscriber delivery, and
audio capture belong to the surrounding app, while this repo shows the
content-processing decision that ties them together.

## License

MIT

## Before this ships: Creator Transcript Subscriber Updates

Above is the happy path. The production checklist: The details below apply to Creator Transcript Subscriber Updates.

**Account & key**

**Creator Transcript Subscriber Updates:** The [Infrai console](https://infrai.cc) issues one key that bills every capability together — no second signup when the next feature needs storage or a cron. Account setup and limits: https://docs.infrai.cc.

**Creator Transcript Subscriber Updates: AI calls & cost**
- **Creator Transcript Subscriber Updates:** AI is OpenAI-compatible: keep your OpenAI client, just set `base_url="https://api.infrai.cc/v1"`. `model:"auto"` routes to the best/cheapest live vendor; pin `"deepseek-chat"`/`"gpt-4o-mini"` when you need to.
- **Creator Transcript Subscriber Updates:** Every response carries cost/vendor in the extra `infrai` field + `X-Infrai-*` headers; pick the cheapest model that works and watch `GET /v1/account/usage`.