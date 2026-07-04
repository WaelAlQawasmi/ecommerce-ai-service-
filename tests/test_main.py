from types import SimpleNamespace

from app.main import should_seed_initial_data


def test_seed_initial_data_is_disabled_in_production() -> None:
    settings = SimpleNamespace(app_env="production")

    assert should_seed_initial_data(settings) is False


def test_seed_initial_data_is_enabled_outside_production() -> None:
    assert should_seed_initial_data(SimpleNamespace(app_env="dev")) is True
    assert should_seed_initial_data(SimpleNamespace(app_env="test")) is True
