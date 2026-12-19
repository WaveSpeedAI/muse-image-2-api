import argparse
import muse_image_2 as api

parser = argparse.ArgumentParser()
parser.add_argument("image", help="Public image URL")
args = parser.parse_args()
print(
    api.edit(
        images=[args.image],
        prompt="Place the product from @Image1 on pale limestone. Keep its label unchanged.",
    )
)
