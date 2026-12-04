from pathlib import Path

from loopsbench.dataset.dataset import Dataset


def test_default_discovery_skips_hidden_and_template_directories(tmp_path: Path) -> None:
    for name in ("task_example", ".cache", "_template"):
        (tmp_path / name).mkdir()
    (tmp_path / "notes.txt").touch()

    dataset = Dataset(path=tmp_path)

    assert dataset.task_ids == ["task_example"]


def test_explicit_hidden_task_can_still_be_selected(tmp_path: Path) -> None:
    (tmp_path / ".hidden_task").mkdir()

    dataset = Dataset(path=tmp_path, task_ids=[".hidden_task"])

    assert dataset.task_ids == [".hidden_task"]
