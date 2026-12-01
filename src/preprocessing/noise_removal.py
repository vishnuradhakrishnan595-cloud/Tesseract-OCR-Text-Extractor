
import cv2


def remove_noise(image, method="median", kernel_size=3):
    """
    Remove noise from an image.

    Args:
        image: Input image.
        method: median, gaussian, or bilateral.
        kernel_size: Kernel size for filtering.

    Returns:
        numpy.ndarray: Denoised image.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    if kernel_size < 1 or kernel_size % 2 == 0:
        raise ValueError("Kernel size must be a positive odd number.")

    if method == "median":
        return cv2.medianBlur(image, kernel_size)

    elif method == "gaussian":
        return cv2.GaussianBlur(
            image,
            (kernel_size, kernel_size),
            0
        )

    elif method == "bilateral":
        return cv2.bilateralFilter(
            image,
            9,
            75,
            75
        )

    else:
        raise ValueError(
            "Invalid method. Choose median, gaussian, or bilateral."
        )
