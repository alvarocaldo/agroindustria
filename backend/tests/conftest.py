import os
import sys
from datetime import timedelta
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

# Ensure backend root is importable when running pytest from different working dirs.
BACKEND_ROOT = os.path.dirname(os.path.dirname(__file__))
if BACKEND_ROOT not in sys.path:
    sys.path.insert(0, BACKEND_ROOT)

# Ensure a deterministic secret for tests before importing app modules that read settings.
os.environ.setdefault("SECRET_KEY", "test-secret-key-agroindustrial-ods2-2026")
os.environ.setdefault("ALGORITHM", "HS256")
os.environ.setdefault("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
os.environ.setdefault("DATABASE_URL", "postgresql://test:test@localhost:5432/testdb")

from app.api.deps import get_db  # noqa: E402
from app.core.security import create_access_token  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture
def db_mock():
    return MagicMock(name="db_session")


@pytest.fixture
def client(db_mock):
    def override_get_db():
        yield db_mock

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def make_token(*, user_id: int = 1, rol: str = "ADMIN", nombre_completo: str = "Usuario Test", expired: bool = False) -> str:
    expires = timedelta(minutes=-1) if expired else timedelta(minutes=30)
    return create_access_token(
        data={"ID_Usuario": user_id, "rol": rol, "nombre_completo": nombre_completo},
        expires_delta=expires,
    )


def auth_headers(*, user_id: int = 1, rol: str = "ADMIN", nombre_completo: str = "Usuario Test", expired: bool = False) -> dict[str, str]:
    token = make_token(user_id=user_id, rol=rol, nombre_completo=nombre_completo, expired=expired)
    return {"Authorization": f"Bearer {token}"}
