from unittest.mock import Mock

import mysql.connector
import pytest

import app


@pytest.fixture
def client():
    app.app.config.update(TESTING=True)
    with app.app.test_client() as test_client:
        yield test_client


def test_homepage_renders_dashboard(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Everything is running smoothly." in response.data


def test_db_check_returns_success_when_database_is_connected(client, monkeypatch):
    cursor = Mock()
    connection = Mock()
    connection.cursor.return_value = cursor
    monkeypatch.setattr(app, "database_connection", lambda: connection)

    response = client.get("/db-check")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "ok",
        "message": "Connected to MySQL",
    }
    cursor.execute.assert_called_once_with("SELECT 1")
    cursor.fetchone.assert_called_once_with()
    cursor.close.assert_called_once_with()
    connection.close.assert_called_once_with()


def test_db_check_returns_unavailable_when_connection_is_disconnected(
    client, monkeypatch
):
    connection = Mock()
    connection.is_connected.return_value = False
    monkeypatch.setattr(app, "database_connection", lambda: connection)

    response = client.get("/db-check")

    assert response.status_code == 503
    assert response.get_json() == {
        "status": "error",
        "message": "MySQL connection failed",
    }


def test_db_check_returns_unavailable_when_connector_raises(client, monkeypatch):
    monkeypatch.setattr(
        app,
        "database_connection",
        Mock(side_effect=mysql.connector.Error("connection refused")),
    )

    response = client.get("/db-check")

    assert response.status_code == 503
    assert response.get_json() == {
        "status": "error",
        "message": "Unable to connect to MySQL",
    }
