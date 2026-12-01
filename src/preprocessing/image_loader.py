
import cv2
import os


def load_image(image_path):
    """
    Load an image from the given path.

    Args:
        image_path (str): Path of the image.

    Returns:
        numpy.ndarray: Loaded image.
    """

    if not os.path.exists(image_path):
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(
            "Unable to load image. Unsupported or corrupted file."
        )

    return image
