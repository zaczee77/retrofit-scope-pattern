"""Retrofit scope check reference demo.

Plain Python, no external packages, no network calls.
Every property below is invented for illustration.
This plans no retrofit and books no work.
"""

KNOWN_PROPERTY_TYPES = {"warehouse", "hotel", "institution"}

SAMPLE_PROPERTIES = [
    {"id": "property 1", "property_type": "warehouse", "context": "Large roof and daytime loading schedule", "wants_solar": True, "wants_efficiency": True},
    {"id": "property 2", "property_type": "hotel", "context": "Guest rooms occupied through the night", "wants_solar": True, "wants_efficiency": False},
    {"id": "property 3", "property_type": "institution", "context": "Classrooms used on weekdays only", "wants_solar": False, "wants_efficiency": True},
    {"id": "property 4", "property_type": "warehouse", "context": "Cold storage running at all hours", "wants_solar": True, "wants_efficiency": True},
    {"id": "property 5", "property_type": "hotel", "context": "Seasonal occupancy with winter peaks", "wants_solar": False, "wants_efficiency": False},
    {"id": "property 6", "property_type": "institution", "context": "Library open seven days a week", "wants_solar": True, "wants_efficiency": False},
    {"id": "property 6", "property_type": "institution", "context": "Repeated property entry", "wants_solar": True, "wants_efficiency": True},
    {"id": "", "property_type": "hotel", "context": "A property with no identifier", "wants_solar": True, "wants_efficiency": False},
    {"id": "property 7", "property_type": "office", "context": "Property type outside the served set", "wants_solar": True, "wants_efficiency": True},
    {"id": "property 8", "property_type": "warehouse", "context": "", "wants_solar": False, "wants_efficiency": True},
]


def check_properties(properties):
    accepted = []
    rejections = []
    seen_ids = set()
    full_scope = []
    partial_scope = []
    no_scope = []

    for item in properties:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        if item.get("property_type", "") not in KNOWN_PROPERTY_TYPES:
            rejections.append("unknown property type")
            continue
        if not item.get("context", ""):
            rejections.append("missing context")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        if item.get("wants_solar") and item.get("wants_efficiency"):
            full_scope.append(item_id)
        elif item.get("wants_solar") or item.get("wants_efficiency"):
            partial_scope.append(item_id)
        else:
            no_scope.append(item_id)

    return {
        "received": len(properties),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "full_scope": full_scope,
        "partial_scope": partial_scope,
        "no_scope": no_scope,
        "work_booked": 0,
    }


def main():
    result = check_properties(SAMPLE_PROPERTIES)

    print("Retrofit scope check reference demo")
    print("All sample properties are invented.")
    print(f"Properties received: {result['received']}")
    print(f"Properties accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Full scope: {', '.join(result['full_scope'])}")
    print(f"Partial scope: {', '.join(result['partial_scope'])}")
    print(f"No scope yet: {', '.join(result['no_scope'])}")
    print(f"Work booked: {result['work_booked']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing context",
        "missing identifier",
        "unknown property type",
    ]
    assert result["full_scope"] == ["property 1", "property 4"]
    assert result["partial_scope"] == ["property 2", "property 3", "property 6"]
    assert result["no_scope"] == ["property 5"]
    assert result["work_booked"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
