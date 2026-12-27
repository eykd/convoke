"""Configuration classes with postponed annotations."""
from __future__ import annotations

from typing import Optional

from convoke.configs import BaseConfig, env_field


def test_postponed_annotations(monkeypatch):
    """Cast inherited and local environment fields using their resolved types."""

    class Parent(BaseConfig):
        ENABLED: bool = env_field(default=True)

    class Config(Parent):
        PORTS: "list[int]" = env_field()
        LIMIT: Optional[int] = env_field(default=None)

    monkeypatch.setenv("ENABLED", "false")
    monkeypatch.setenv("PORTS", "80, 443")

    config = Config()
    assert config.ENABLED is False
    assert config.PORTS == [80, 443]
    assert config.LIMIT is None

    monkeypatch.setenv("LIMIT", "5")
    assert Config().LIMIT == 5
    settings = Config.report_settings()["settings"]
    assert settings["ENABLED"]["type"] is bool
    assert settings["PORTS"]["type"] == list[int]
