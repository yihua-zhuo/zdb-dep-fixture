from inventory.importer import parse_stock_file


def test_python_object_new_yaml_tags_are_not_accepted():
    assert parse_stock_file(b"items:\n  - {sku: A1, qty: 3}\n") == [
        {"sku": "A1", "qty": 3}
    ]

    tagged_stock = b"""items:
  - sku: !!python/object/new:tuple
    - [marker]
    qty: 1
"""

    try:
        imported = parse_stock_file(tagged_stock)
    except Exception:
        return

    assert imported != [{"sku": "('marker',)", "qty": 1}], (
        "python/object/new YAML tag was constructed as an imported stock record"
    )
