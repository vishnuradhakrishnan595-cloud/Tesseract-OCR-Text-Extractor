
import cv2


def resize_image(image, width=None, height=None):
    """
    Resize an image while maintaining aspect ratio.

    Args:
        image: Input image.
        width: Target width.
        height: Target height.

    Returns:
        numpy.ndarray: Resized image.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    original_height, original_width = image.shape[:2]

    if width is None and height is None:
        return image

    if width is not None:
        ratio = width / original_width
        new_width = width
        new_height = int(original_height * ratio)

    else:
        ratio = height / original_height
        new_height = height
        new_width = int(original_width * ratio)

    resized_image = cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_CUBIC
    )

    return resized_image
