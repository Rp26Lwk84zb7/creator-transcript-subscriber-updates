"""Process a creator's transcript and decide whether subscribers get an update."""

import os
import time
from dataclasses import dataclass

@dataclass(frozen=True)
class CreatorUpdate:
    title: str
    summary: str
    publish: bool


def should_publish(transcript: str, minimum_words: int = 40) -> bool:
    """Only publish a useful update when the transcript has enough substance."""
    return len(transcript.split()) >= minimum_words


def process_transcript(transcript: str, client=None) -> CreatorUpdate:
    if not transcript.strip():
        raise ValueError("transcript must contain text")

    if client is None:
        from openai import OpenAI

        ai = OpenAI(
            base_url="https://api.infrai.cc/v1",
            api_key=os.environ["INFRAI_API_KEY"],
        )
    else:
        ai = client
    prompt = (
        "Turn this creator audio transcript into a short subscriber update. "
        "Return exactly two lines: title, then summary.\n\n" + transcript
    )
    for attempt in range(3):
        try:
            response = ai.chat.completions.create(
                model="auto",
                messages=[{"role": "user", "content": prompt}],
            )
            break
        except Exception as error:
            from openai import RateLimitError

            if not isinstance(error, RateLimitError):
                raise
            if attempt == 2:
                raise
            time.sleep(2**attempt)
    else:
        raise RuntimeError("content processing did not return")

    lines = [line.strip() for line in response.choices[0].message.content.splitlines() if line.strip()]
    if len(lines) < 2:
        raise ValueError("the model response needs a title and summary")
    return CreatorUpdate(lines[0], lines[1], should_publish(transcript))


def main() -> None:
    transcript = os.environ.get("CREATOR_TRANSCRIPT", "").strip()
    update = process_transcript(transcript)
    state = "publish subscriber update" if update.publish else "keep processing"
    print(f"{state}: {update.title} - {update.summary}")


if __name__ == "__main__":
    main()
