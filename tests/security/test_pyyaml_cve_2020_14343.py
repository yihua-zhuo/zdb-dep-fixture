"""Regression coverage for unsafe Python-tagged YAML at the stock import API."""
from http.client import HTTPConnection, HTTPException
from http.server import ThreadingHTTPServer
from threading import Thread

from app import Handler


def test_stock_import_rejects_python_object_new_yaml():
    payload = b"""items:
  - sku: !!python/object/new:tuple
    - !!python/object/new:map
      - !!python/name:eval
      - [\"'PYAML_CVE_MARKER'\"]
    qty: 1
"""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    status = None

    try:
        connection = HTTPConnection(*server.server_address, timeout=2)
        try:
            connection.request("POST", "/stock/import", body=payload)
            response = connection.getresponse()
            status = response.status
            response.read()
        except (HTTPException, OSError):
            # A secure loader may reject the YAML before the handler responds.
            pass
        finally:
            connection.close()
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=2)

    assert status != 200, "untrusted Python-tagged YAML was accepted with HTTP 200"
