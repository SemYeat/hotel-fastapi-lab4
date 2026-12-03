"""Проверка API на изолированной временной копии учебной базы."""
import tempfile
from pathlib import Path
from shutil import copyfile

from fastapi.testclient import TestClient
from sqlmodel import Session, create_engine
from main import app, get_session

with tempfile.TemporaryDirectory() as folder:
    copy = Path(folder) / "test.db"
    copyfile(Path(__file__).with_name("hotel.db"), copy)
    test_engine = create_engine(f"sqlite:///{copy.as_posix()}", connect_args={"check_same_thread": False})

    def override_session():
        with Session(test_engine) as session:
            yield session

    app.dependency_overrides[get_session] = override_session
    with TestClient(app) as client:
        result = client.get('/rooms/available', params={'arrival': '2026-12-11', 'departure': '2026-12-12'})
        assert result.status_code == 200 and [x['room']['room_number'] for x in result.json()] == ['201']
        result = client.get('/rooms/available', params={'arrival': '2026-12-13', 'departure': '2026-12-14'})
        assert [x['room']['room_number'] for x in result.json()] == ['101', '201']
        assert client.get('/rooms/available', params={'arrival': '2026-12-12', 'departure': '2026-12-11'}).status_code == 400
        assert client.get('/rooms/available', params={'arrival': 'ошибка', 'departure': '2026-12-11'}).status_code == 422
        assert len(client.get('/guests/1/bookings').json()) == 1
        assert len(client.get('/stays/current').json()) == 1
        assert len(client.get('/stays/1/services').json()) == 1
        assert len(client.get('/bookings/1/payments').json()) == 2
        for path in ['/guests/999/bookings', '/stays/999/services', '/bookings/999/payments']:
            assert client.get(path).status_code == 404
    test_engine.dispose()
    app.dependency_overrides.clear()
print('Все проверки API пройдены')
