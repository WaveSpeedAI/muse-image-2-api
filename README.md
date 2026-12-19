# Meta Muse Image 2 API

Meta Muse Image 2 API on WaveSpeedAI for text-to-image, edit. Each typed function uses the official WaveSpeed SDK, waits for completion and returns a list of output URLs.

[Try it in the browser](https://wavespeed.ai/models/meta/muse-image-2/text-to-image?utm_source=github&utm_medium=readme&utm_campaign=muse-image-2-api) · [Get an API key](https://wavespeed.ai/accesskey) · [Prompt guide](https://github.com/WaveSpeedAI/awesome-muse-image-api)

## Quick start

```bash
python -m pip install "git+https://github.com/WaveSpeedAI/muse-image-2-api.git"
export WAVESPEED_API_KEY="your-key"
```

```python
import muse_image_2 as api

outputs = api.text_to_image('A square espresso label with a red heron and the words "LOW TIDE" in cream block letters.', timeout=600)
for url in outputs:
    print(url)
```

Generation uses your WaveSpeed balance. See each model page for pricing. To use local media, pass the URL returned by `api.upload("input.jpg")` to the corresponding function.

## Choosing an endpoint

For a composite, pass up to 10 images in order. Use `@Image1` for the product and `@Image2` for the setting. Choose `output_format="png"` for graphics or `"webp"` for the web.

| Python function | Model and pricing | Example |
|---|---|---|
| `text_to_image` | [meta/muse-image-2/text-to-image](https://wavespeed.ai/models/meta/muse-image-2/text-to-image?utm_source=github&utm_medium=readme&utm_campaign=muse-image-2-api) | [Python](examples/text_to_image.py) |
| `edit` | [meta/muse-image-2/edit](https://wavespeed.ai/models/meta/muse-image-2/edit?utm_source=github&utm_medium=readme&utm_campaign=muse-image-2-api) | [Python](examples/edit.py) |

Examples accept public media URLs as positional arguments. Run a media example with `--help` to see the argument order. Omitted options use server defaults. All functions accept `timeout` and `poll_interval` in seconds. A local timeout does not cancel a submitted job.

## Development

From a checkout, run `python -m pip install -e .` and `python -m unittest discover -s tests`. Tests make no paid requests.

[MIT](LICENSE)
