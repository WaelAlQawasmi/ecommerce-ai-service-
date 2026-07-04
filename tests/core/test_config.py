from app.core.config import Settings


def test_settings_support_separate_db_fields(monkeypatch):
    monkeypatch.setenv("DB_HOST", "db.example.com")
    monkeypatch.setenv("DB_NAME", "shop")
    monkeypatch.setenv("DB_USERNAME", "shop_user")
    monkeypatch.setenv("DB_PASSWORD", "secret")

    settings = Settings(_env_file=None)

    assert settings.db_host == "db.example.com"
    assert settings.db_name == "shop"
    assert settings.db_username == "shop_user"
    assert settings.db_password == "secret"
