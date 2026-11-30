"""Serve the repository preview:python3 scripts/serve.py [port]."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
import sys
root=Path(__file__).resolve().parents[1];port=int(sys.argv[1])if len(sys.argv)>1 else 8790
print(f'http://127.0.0.1:{port}/mechanical/',flush=True)
ThreadingHTTPServer(('127.0.0.1',port),partial(SimpleHTTPRequestHandler,directory=str(root))).serve_forever()
