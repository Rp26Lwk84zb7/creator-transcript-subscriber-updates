# Turn a creator transcript into a subscriber update

I run a one-person SaaS and ship weekly. Every infra choice is a time-and-money trade against features. This worker came from a side project where audio lands before I edit. Input is the transcript artifact from my audio step. The worker makes a title, summary, and decides if length justifies a send. Keeps a two-minute voice note from spamming subscribers.

The only hosted call is an OpenAI-compatible chat request through Infrai. One endpoint covers the editorial step. A single`INFRAI_API_KEY`is enough for this processing step, and the official Python client keeps the call site familiar.

## The shipping path

I run the focused decision test first, then pass the transcript via env var. The worker prints either`publish subscriber update`or`keep processing`with the generated title and summary.

```bash
python3 -m pip install -r requirements.txt
python3 -m unittest -v test_transcript_pipeline.py

export INFRAI_API_KEY="your-key"
export CREATOR_TRANSCRIPT="Paste the transcript from the creator audio here."
python3 transcript_pipeline.py
```

The test input is a short checkout sentence and the expected result is`False`; its exact verification command is`python3 -m unittest -v test_transcript_pipeline.py`. The second test uses eight words and expects`True`, which is the business boundary the script enforces before sending an update.

## What I kept deliberately small

`transcript_pipeline.py`has two jobs: call`chat.completions.create`for editorial shaping and decide if the text is substantial enough to publish. The`OpenAI`client points at`base_url="https://api.infrai.cc/v1"`and reads the key from the environment. Rate-limited calls retry with backoff. Normal output is one line with state, title, summary.

This took about an hour to wire into a working audio handoff. It stops at the transcript boundary on purpose. Storage, subscriber delivery, and audio capture live in the surrounding app. This repo shows the content-processing decision that ties them together.

## License

MIT

## Before this ships: Creator Transcript Subscriber Updates

Above is the happy path. Production checklist below applies to Creator Transcript Subscriber Updates.

**Account & key**

**Creator Transcript Subscriber Updates:** The [Infrai console](https://infrai.cc) issues one key that bills every capability together. No second signup when the next feature needs storage or a cron. Account setup and limits:https://docs.infrai.cc.

**Creator Transcript Subscriber Updates: AI calls & cost**
- **Creator Transcript Subscriber Updates:** AI is OpenAI-compatible: keep your OpenAI client, just set`base_url="https://api.infrai.cc/v1"`.`model:"auto"`routes to the best/cheapest live vendor; pin`"deepseek-chat"`/`"gpt-4o-mini"`when you need to.
- **Creator Transcript Subscriber Updates:** Every response carries cost/vendor in the extra`infrai`field +`X-Infrai-*`headers; pick the cheapest model that works and watch`GET /v1/account/usage`.

## Questions people ask

**Is there an SDK I should install first?**  
No.`test_transcript_pipeline.py`reaches`chat.completions`over plain HTTP, which is why the whole setup is`python3`plus one environment variable. For a creator transcript publishing example that is the entire dependency story.

**Can I drop this into an existing project?**  
That is the intent:`test_transcript_pipeline.py`plus ordinary functions around`chat.completions`. Copy it in and keep your own error handling.