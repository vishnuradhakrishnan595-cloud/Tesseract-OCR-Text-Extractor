
import cv2


def apply_threshold(image, method="otsu", threshold_value=127):
    """
    Apply thresholding to an image.

    Args:
        image: Grayscale input image.
        method: binary, otsu, or adaptive.
        threshold_value: Threshold value for binary method.

    Returns:
        numpy.ndarray: Thresholded image.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    if len(image.shape) != 2:
        raise ValueError("Input must be a grayscale image.")

    if method == "binary":
        _, result = cv2.threshold(
            image,
            threshold_value,
            255,
            cv2.THRESH_BINARY
        )

    elif method == "otsu":
        _, result = cv2.threshold(
            image,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

    elif method == "adaptive":
        result = cv2.adaptiveThreshold(
            image,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11,
            2
        )

    else:
        raise ValueError(
            "Invalid method. Choose binary, otsu, or adaptive."
        )

    return result
