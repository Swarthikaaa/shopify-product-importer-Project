def build_merge_payload(existing_obj: dict, incoming_obj: dict):
    """
    Merge logic:
    - Only overwrite fields present in incoming_obj
    - Ignore None values
    """
    payload = {}

    for key, value in incoming_obj.items():
        if value is None:
            continue

        # Nested dict (e.g., options)
        if isinstance(value, dict) and isinstance(existing_obj.get(key), dict):
            nested = build_merge_payload(existing_obj.get(key, {}), value)
            if nested:
                payload[key] = nested
        else:
            payload[key] = value

    return payload
