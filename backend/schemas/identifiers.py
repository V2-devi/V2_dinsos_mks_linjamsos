def normalize_numeric_identifier(value):
    if value is None:
        return None

    if isinstance(value, bool):
        raise ValueError("NIP/NIK hanya boleh berisi angka.")

    if isinstance(value, int) and not isinstance(value, bool):
        normalized = str(value)
    elif isinstance(value, float) and value.is_integer():
        normalized = str(int(value))
    elif isinstance(value, str):
        normalized = value.strip()
        if not normalized:
            return None
    else:
        raise ValueError("NIP/NIK hanya boleh berisi angka.")

    if not normalized.isascii() or not normalized.isdigit():
        raise ValueError("NIP/NIK hanya boleh berisi angka.")

    return normalized
