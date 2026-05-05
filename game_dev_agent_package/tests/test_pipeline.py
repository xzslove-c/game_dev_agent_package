from pathlib import Path

from mimo_game_dev_agent.orchestrator import run_pipeline


def test_mock_pipeline(tmp_path: Path):
    out = run_pipeline("做一款2D横版动作冒险游戏", out_dir=tmp_path / "demo", provider_name="mock")
    assert (out / "00_index.md").exists()
    assert (out / "UnityScripts" / "PlayerController2D.cs").exists()
    assert (out / "token_usage.csv").exists()