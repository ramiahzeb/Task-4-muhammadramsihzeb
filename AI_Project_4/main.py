"""
Basic OCR Text Recognition Project
"""

from pathlib import Path
import argparse
import sys

import cv2
import pytesseract
from pytesseract import Output

# FIXED: Tesseract OCR path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read text from an image using OpenCV and pytesseract."
    )

    parser.add_argument(
        "image_path",
        nargs="?",
        help="Path to image file"
    )

    parser.add_argument(
        "--threshold",
        choices=["otsu", "adaptive"],
        default="otsu"
    )

    parser.add_argument(
        "--scale",
        type=float,
        default=2.0
    )

    parser.add_argument(
        "--psm",
        type=int,
        default=6
    )

    return parser.parse_args()


def get_image_path(image_path_argument: str | None) -> Path:
    if image_path_argument:
        cleaned_path = (
            image_path_argument
            .replace("&", "")
            .replace("'", "")
            .replace('"', "")
            .strip()
        )

        return Path(cleaned_path)

    user_input = input("Enter the path to an image file: ")

    cleaned_input = (
        user_input
        .replace("&", "")
        .replace("'", "")
        .replace('"', "")
        .strip()
    )

    return Path(cleaned_input)


def validate_image_path(image_path: Path) -> None:
    if not image_path.exists():
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    if not image_path.is_file():
        raise ValueError(
            f"The path is not a file: {image_path}"
        )


def preprocess_image(
    image,
    threshold_method: str = "otsu",
    scale: float = 2.0,
):
    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    if scale <= 0:
        raise ValueError(
            "Scale must be greater than 0."
        )

    if scale != 1.0:
        gray_image = cv2.resize(
            gray_image,
            None,
            fx=scale,
            fy=scale,
            interpolation=cv2.INTER_CUBIC,
        )

    blurred_image = cv2.GaussianBlur(
        gray_image,
        (5, 5),
        0,
    )

    if threshold_method == "adaptive":
        thresholded_image = cv2.adaptiveThreshold(
            blurred_image,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            11,
        )
    else:
        _, thresholded_image = cv2.threshold(
            blurred_image,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU,
        )

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (2, 2),
    )

    processed_image = cv2.morphologyEx(
        thresholded_image,
        cv2.MORPH_OPEN,
        kernel,
        iterations=1,
    )

    return processed_image


def extract_text(
    processed_image,
    psm: int
):
    config = f"--oem 3 --psm {psm}"

    text = pytesseract.image_to_string(
        processed_image,
        config=config
    ).strip()

    data = pytesseract.image_to_data(
        processed_image,
        config=config,
        output_type=Output.DICT,
    )

    confidence_values = []

    for confidence in data["conf"]:
        try:
            numeric_confidence = float(confidence)
        except ValueError:
            continue

        if numeric_confidence >= 0:
            confidence_values.append(
                numeric_confidence
            )

    average_confidence = (
        sum(confidence_values)
        / len(confidence_values)
        if confidence_values
        else None
    )

    return text, average_confidence


def display_results(
    text: str,
    confidence: float | None
):
    print("-" * 32)
    print("Recognized Text:")
    print(text if text else "[No text recognized]")
    print("-" * 32)

    if confidence is not None:
        print(
            f"Average OCR confidence: "
            f"{confidence:.2f}%"
        )


def main() -> int:
    try:
        args = parse_arguments()

        image_path = get_image_path(
            args.image_path
        )

        validate_image_path(image_path)

        image = cv2.imread(str(image_path))

        if image is None:
            raise ValueError(
                "OpenCV could not read the image."
            )

        processed_image = preprocess_image(
            image=image,
            threshold_method=args.threshold,
            scale=args.scale,
        )

        text, confidence = extract_text(
            processed_image,
            psm=args.psm,
        )

        display_results(
            text,
            confidence
        )

        cv2.imshow(
            "Processed Image",
            processed_image
        )

        print(
            "Press any key in image window to close."
        )

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        return 0

    except FileNotFoundError as error:
        print(f"Error: {error}")
        return 1

    except pytesseract.pytesseract.TesseractNotFoundError:
        print(
            "Error: Tesseract OCR not found."
        )
        return 1

    except ValueError as error:
        print(f"Error: {error}")
        return 1

    except Exception as error:
        print(f"Unexpected error: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())