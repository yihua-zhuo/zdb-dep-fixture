import sys

from inventory.importer import parse_stock_file


def test_stock_import_does_not_execute_python_object_constructors():
    marker_name = "_pyyaml_object_new_marker"
    marker_owner = sys.modules["__main__"]
    if hasattr(marker_owner, marker_name):
        delattr(marker_owner, marker_name)

    payload = b'''items:
  - sku: !!python/object/new:tuple
      - !!python/object/new:map
        - !!python/name:eval
        - ["__import__('builtins').setattr(__import__('sys').modules['__main__'], '_pyyaml_object_new_marker', 'executed')"]
    qty: 1
'''

    try:
        try:
            parse_stock_file(payload)
        except Exception:
            # A secure loader may reject Python-specific YAML tags.
            pass

        assert not hasattr(marker_owner, marker_name), (
            "YAML object constructor executed Python code"
        )
    finally:
        if hasattr(marker_owner, marker_name):
            delattr(marker_owner, marker_name)
