from inventory.importer import parse_stock_file


def test_stock_import_rejects_python_object_new_tags():
    assert parse_stock_file(b"items:\n  - {sku: A1, qty: 3}\n") == [
        {"sku": "A1", "qty": 3}
    ]

    tagged_stock = b"""items:
  - sku: !!python/object/new:tuple
      - !!python/object/new:map
        - !!python/name:eval
        - ["'marker'"]
    qty: 1
"""
    rejected = False
    try:
        parse_stock_file(tagged_stock)
    except Exception:
        rejected = True

    assert rejected, "stock import accepted a Python object/new YAML tag"
