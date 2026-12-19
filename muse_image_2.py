"""Meta Muse Image 2 via the WaveSpeed Python SDK. Set WAVESPEED_API_KEY before running."""

from typing import Any, Dict, List, Optional
import wavespeed

__version__ = "0.1.0"
MODELS = {
    "text_to_image": "meta/muse-image-2/text-to-image",
    "edit": "meta/muse-image-2/edit",
}
__all__ = ["MODELS", "upload", "text_to_image", "edit"]


def upload(file: Any) -> str:
    """Return a URL for a local file path or binary file object."""
    return wavespeed.upload(file)


def _run(
    name: str, params: Dict[str, Any], timeout: Optional[float], poll_interval: float
) -> List[str]:
    payload = {k: v for k, v in params.items() if v is not None}
    result = wavespeed.run(
        MODELS[name], payload, timeout=timeout, poll_interval=poll_interval
    )
    return list(result["outputs"])


def text_to_image(
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    output_format: Optional[str] = None,
    resolution: Optional[str] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Run meta/muse-image-2/text-to-image and return output URLs.

    Args:
        prompt: Describe the image to generate. Put words that should appear in the image in quotes.
        aspect_ratio: The aspect ratio of the generated image. Choices: 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9, 9:21, 4:1, 1:4.
        output_format: The format of the output image. Choices: jpeg, png, webp.
        resolution: Output size: 2k (default, about 4 megapixels, 2048x2048 at 1:1) or 1k (about 1 megapixel, 1024x1024 at 1:1). The price is the same. Choices: 1k, 2k.
        timeout: Maximum wait in seconds.
        poll_interval: Seconds between status checks.
    """
    return _run(
        "text_to_image",
        {
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "output_format": output_format,
            "resolution": resolution,
        },
        timeout,
        poll_interval,
    )


def edit(
    images: List[str],
    prompt: str,
    *,
    aspect_ratio: Optional[str] = None,
    output_format: Optional[str] = None,
    resolution: Optional[str] = None,
    timeout: Optional[float] = None,
    poll_interval: float = 1.0,
) -> List[str]:
    """Run meta/muse-image-2/edit and return output URLs.

    Args:
        images: Images to edit or combine, 1 to 10. Refer to them in the prompt as @Image1, @Image2 ... in the order given. Each image must be no more than 4,096 pixels wide and 4,096 pixels high.
        prompt: Describe the change, or how to combine the images. Put words that should appear in the image in quotes.
        aspect_ratio: The aspect ratio of the generated image. If not specified, the shape of the first image is used. Choices: 1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9, 9:21, 4:1, 1:4.
        output_format: The format of the output image. Choices: jpeg, png, webp.
        resolution: Output size: 2k (default, about 4 megapixels, 2048x2048 at 1:1) or 1k (about 1 megapixel, 1024x1024 at 1:1). The price is the same. Choices: 1k, 2k.
        timeout: Maximum wait in seconds.
        poll_interval: Seconds between status checks.
    """
    return _run(
        "edit",
        {
            "images": images,
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "output_format": output_format,
            "resolution": resolution,
        },
        timeout,
        poll_interval,
    )
