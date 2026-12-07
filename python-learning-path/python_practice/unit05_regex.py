"""05 · Regex validation, extraction and substitution."""

import re

PRODUCT_CODE = re.compile(r"[A-Z]{2}-[0-9]{3}")


def valid_product_code(text):
    return PRODUCT_CODE.fullmatch(text) is not None


def extract_codes(text):
    # Lookarounds prevent accepting a valid-looking fragment of a longer code.
    return re.findall(r"(?<!\w)[A-Z]{2}-[0-9]{3}(?!\w)", text)


def normalise_spaces(text):
    return re.sub(r"\s+", " ", text).strip()


def main():
    text = "Received AB-123 and CD-456; rejected XX-1234."
    print("Valid:", valid_product_code("AB-123"))
    print("Invalid:", valid_product_code("prefix AB-123"))
    print("Extracted codes:", extract_codes(text))
    print("Whitespace:", normalise_spaces("  Data\t analysis\n with Python  "))


if __name__ == "__main__":
    main()
