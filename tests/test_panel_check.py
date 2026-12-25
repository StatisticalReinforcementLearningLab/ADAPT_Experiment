"""The simulator stops when the panel does not belong to the parameters."""
import json
import shutil
from pathlib import Path

import pandas as pd
import pytest

import experiment as ex
from vani_env import PANEL_FINGERPRINT_NAME, PANEL_NAME, check_panel, write_panel_fingerprint

ROOT = Path(__file__).resolve().parents[1]
PARAMS = ROOT / "env_para_ste0.5"


@pytest.fixture()
def params_copy(tmp_path):
    if not (PARAMS / PANEL_NAME).is_file():
        pytest.skip("fitting panel not available")
    dst = tmp_path / "env_para_ste0.5"
    dst.mkdir()
    for f in PARAMS.iterdir():
        if f.is_file() and not f.name.startswith("df_stale"):
            shutil.copy2(f, dst / f.name)
    return dst


def test_current_folders_pass():
    for name in ("env_para_vanilla", "env_para_ste0.2", "env_para_ste0.5"):
        d = ROOT / name
        if not (d / PANEL_NAME).is_file():
            pytest.skip("fitting panel not available")
        assert (d / PANEL_FINGERPRINT_NAME).is_file()
        check_panel(d, participant_id=13)


def test_wrong_panel_is_refused(params_copy):
    panel = params_copy / PANEL_NAME
    df = pd.read_csv(panel)
    df[df["ParticipantIdentifier"] != df["ParticipantIdentifier"].iloc[-1]].to_csv(panel, index=False)
    with pytest.raises(RuntimeError, match="does not match"):
        check_panel(params_copy, participant_id=13)
    with pytest.raises(RuntimeError, match="does not match"):
        ex._make_online_env(13, seed=1, params_dir=params_copy)


def test_missing_participant_is_refused(params_copy):
    panel = params_copy / PANEL_NAME
    df = pd.read_csv(panel)
    df[df["ParticipantIdentifier"] != 13].to_csv(panel, index=False)
    write_panel_fingerprint(params_copy)          # fingerprint now matches
    check_panel(params_copy, participant_id=18)
    with pytest.raises(RuntimeError, match="no rows"):
        check_panel(params_copy, participant_id=13)
    with pytest.raises(RuntimeError, match="no rows"):
        ex._make_online_env(13, seed=1, params_dir=params_copy)


def test_missing_panel_is_refused(params_copy):
    (params_copy / PANEL_NAME).unlink()
    with pytest.raises(FileNotFoundError, match="copy it from the cluster"):
        check_panel(params_copy, participant_id=13)


def test_skip_switch(params_copy, monkeypatch):
    panel = params_copy / PANEL_NAME
    df = pd.read_csv(panel)
    df[df["ParticipantIdentifier"] != 13].to_csv(panel, index=False)
    monkeypatch.setenv("ADAPR_SKIP_PANEL_CHECK", "1")
    check_panel(params_copy, participant_id=13)


def test_fingerprint_contents(params_copy):
    fp = json.loads(write_panel_fingerprint(params_copy).read_text())
    assert set(fp) == {"file", "sha256", "n_rows", "n_users"}
    assert fp["file"] == PANEL_NAME and len(fp["sha256"]) == 64
