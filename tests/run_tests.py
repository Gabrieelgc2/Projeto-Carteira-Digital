import sys
from pathlib import Path

# Garantir que a raiz do projeto esteja no PYTHONPATH
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

try:
    r = client.get('/')
    print('HEALTH_STATUS', r.status_code, r.json())
except Exception as e:
    print('HEALTH_ERR', e)

try:
    r2 = client.get('/openapi.json')
    data = r2.json()
    print('OPENAPI_STATUS', r2.status_code, 'paths_count=', len(data.get('paths', {})))
except Exception as e:
    print('OPENAPI_ERR', e)

try:
    r3 = client.get('/docs')
    print('DOCS_STATUS', r3.status_code, 'content_len=', len(r3.content))
except Exception as e:
    print('DOCS_ERR', e)
