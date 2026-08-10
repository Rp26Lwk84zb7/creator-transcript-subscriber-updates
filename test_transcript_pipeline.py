import unittest

from transcript_pipeline import should_publish


class PublishDecisionTest(unittest.TestCase):
    def test_short_transcript_stays_out_of_subscriber_delivery(self):
        short_audio = "I shipped the new checkout flow today."
        self.assertFalse(should_publish(short_audio, minimum_words=8))

    def test_substantial_transcript_is_ready_for_delivery(self):
        transcript = " " .join(["shipping"] * 8)
        self.assertTrue(should_publish(transcript, minimum_words=8))


if __name__ == "__main__":
    unittest.main()
