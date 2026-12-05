"""Validated runtime configuration for the automation framework."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT_DIR / "config" / "config.yaml"


class ConfigurationError(ValueError):
    """Raised when framework configuration is missing or invalid."""


@dataclass(frozen=True)
class Settings:
    """Immutable settings consumed by framework components."""

    environment: str
    ui_base_url: str
    api_base_url: str
    default_timeout_seconds: int
    navigation_timeout_seconds: int
    browser_name: str
    headless: bool
    llm_api_key: str | None
    llm_model: str | None


def _load_yaml(path: Path = CONFIG_FILE) -> dict[str, Any]:
    """Load the YAML configuration file and validate its top-level shape."""
    if not path.is_file():
        raise ConfigurationError(f"Configuration file not found: {path}")

    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        raise ConfigurationError(f"Invalid YAML configuration: {exc}") from exc

    if not isinstance(data, dict):
        raise ConfigurationError("Configuration root must be a YAML mapping.")
    return data


def _positive_int(value: Any, setting_name: str) -> int:
    """Convert a value to a positive integer or raise a clear error."""
    try:
        result = int(value)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError(f"{setting_name} must be an integer.") from exc
    if result <= 0:
        raise ConfigurationError(f"{setting_name} must be greater than zero.")
    return result


def get_settings() -> Settings:
    """Load settings, applying environment-variable overrides."""
    load_dotenv(ROOT_DIR / ".env")
    config = _load_yaml()

    timeouts = config.get("timeouts", {})
    browser = config.get("browser", {})
    services = config.get("services", {})

    if not all(isinstance(section, dict) for section in (timeouts, browser, services)):
        raise ConfigurationError("'timeouts', 'browser', and 'services' must be mappings.")

    environment = os.getenv("APP_ENV", str(config.get("environment", "local"))).strip()
    ui_url = os.getenv("UI_BASE_URL", str(services.get("ui_base_url", ""))).strip()
    api_url = os.getenv("API_BASE_URL", str(services.get("api_base_url", ""))).strip()
    browser_name = str(browser.get("name", "chromium")).strip().lower()

    if not environment:
        raise ConfigurationError("APP_ENV cannot be empty.")
    if not ui_url.startswith(("http://", "https://")):
        raise ConfigurationError("UI_BASE_URL must be an absolute HTTP(S) URL.")
    if not api_url.startswith(("http://", "https://")):
        raise ConfigurationError("API_BASE_URL must be an absolute HTTP(S) URL.")
    if browser_name not in {"chromium", "firefox", "webkit"}:
        raise ConfigurationError("browser.name must be chromium, firefox, or webkit.")

    return Settings(
        environment=environment,
        ui_base_url=ui_url.rstrip("/"),
        api_base_url=api_url.rstrip("/"),
        default_timeout_seconds=_positive_int(
            timeouts.get("default_seconds", 10), "timeouts.default_seconds"
        ),
        navigation_timeout_seconds=_positive_int(
            timeouts.get("navigation_seconds", 30), "timeouts.navigation_seconds"
        ),
        browser_name=browser_name,
        headless=os.getenv("HEADLESS", str(browser.get("headless", True))).lower()
        in {"1", "true", "yes", "on"},
        llm_api_key=os.getenv("LLM_API_KEY") or None,
        llm_model=os.getenv("LLM_MODEL") or None,
    )
