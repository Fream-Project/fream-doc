"""
Where the docs tools find the code they document

The code lives in its own repositories, by default cloned next to this one
fream-backend with server and plugin API, fream-client, fream-doc
FREAM_BACKEND and FREAM_CLIENT point to other places
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
WORKSPACE = os.path.dirname(ROOT)
BACKEND = os.path.abspath(os.environ.get('FREAM_BACKEND') or os.path.join(WORKSPACE, 'fream-backend'))
CLIENT = os.path.abspath(os.environ.get('FREAM_CLIENT') or os.path.join(WORKSPACE, 'fream-client'))
