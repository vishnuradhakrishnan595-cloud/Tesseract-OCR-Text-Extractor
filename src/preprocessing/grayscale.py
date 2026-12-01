
import cv2


def convert_to_grayscale(image):
    """
    Convert a color image into grayscale.

    Args:
        image (numpy.ndarray): Input image.

    Returns:
        numpy.ndarray: Grayscale image.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    if len(image.shape) == 2:
        return image

    grayscale_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    return grayscale_image

