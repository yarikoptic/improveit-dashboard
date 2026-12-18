"""Unit tests for the incremental search window in run_discovery."""

from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch

import pytest

from improveit_dashboard.controllers.discovery import SEARCH_OVERLAP, run_discovery
from improveit_dashboard.controllers.persistence import load_model, save_model
from improveit_dashboard.models.config import Configuration
from improveit_dashboard.models.discovery_run import DiscoveryRun

PREV_START = datetime(2026, 12, 18, 3, 20, 52, tzinfo=UTC)
OLD_CUTOFF = datetime(2026, 12, 10, 12, 0, 0, tzinfo=UTC)


def _config(tmp_path: Path) -> Configuration:
    return Configuration(
        tracked_users=["someone"],
        github_token="fake-token",
        data_file=tmp_path / "repositories.json",
    )


def _run(config: Configuration, search_side_effect: object) -> tuple[DiscoveryRun, list]:
    calls: list = []

    def fake_search(*, username: str, updated_since: datetime | None, keywords: list[str]):
        calls.append(updated_since)
        if isinstance(search_side_effect, Exception):
            raise search_side_effect
        return []

    with patch(
        "improveit_dashboard.controllers.discovery.GitHubClient.search_user_prs",
        side_effect=fake_search,
    ):
        run = run_discovery(config, incremental=True)
    return run, calls


@pytest.mark.ai_generated
def test_incremental_search_overlaps_previous_cutoff(tmp_path: Path) -> None:
    """A second run on the same day must still search that day."""
    config = _config(tmp_path)
    save_model(config.data_file, {}, DiscoveryRun(started_at=PREV_START))

    run, calls = _run(config, [])

    assert calls == [PREV_START - SEARCH_OVERLAP]
    assert run.search_cutoff == run.started_at
    _, last = load_model(config.data_file)
    assert last is not None and last.search_cutoff == run.started_at


@pytest.mark.ai_generated
def test_failed_search_keeps_previous_cutoff(tmp_path: Path) -> None:
    """A run whose search fails must not advance the cutoff."""
    config = _config(tmp_path)
    save_model(config.data_file, {}, DiscoveryRun(started_at=PREV_START, search_cutoff=OLD_CUTOFF))

    run, calls = _run(config, RuntimeError("401 Unauthorized"))

    assert calls == [OLD_CUTOFF - SEARCH_OVERLAP]
    assert run.search_cutoff == OLD_CUTOFF
    _, last = load_model(config.data_file)
    assert last is not None and last.search_cutoff == OLD_CUTOFF
