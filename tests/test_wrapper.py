import unittest
from unittest.mock import patch
import muse_image_2 as api


class WrapperTests(unittest.TestCase):
    def test_routes(self):
        cases = [
            ("text_to_image", "meta/muse-image-2/text-to-image", {"prompt": "sample"}),
            (
                "edit",
                "meta/muse-image-2/edit",
                {"images": ["https://example.org/a.jpg"], "prompt": "sample"},
            ),
        ]
        self.assertEqual(set(api.MODELS), {item[0] for item in cases})
        for name, model, inputs in cases:
            with (
                self.subTest(name=name),
                patch.object(
                    api.wavespeed,
                    "run",
                    autospec=True,
                    return_value={"outputs": ["one", "two"]},
                ) as run,
            ):
                self.assertEqual(
                    getattr(api, name)(**inputs, timeout=60, poll_interval=2),
                    ["one", "two"],
                )
                run.assert_called_once_with(model, inputs, timeout=60, poll_interval=2)

    def test_failure(self):
        with patch.object(api.wavespeed, "run", side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):
                api.text_to_image("test")

    def test_options(self):
        with patch.object(api.wavespeed, "run", return_value={"outputs": []}) as run:
            api.text_to_image("test", aspect_ratio=None, output_format="png")
            self.assertEqual(
                run.call_args.args[1], {"prompt": "test", "output_format": "png"}
            )
