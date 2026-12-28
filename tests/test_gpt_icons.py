"""GPT판 플러그인 아이콘이 plugin.json이 가리키는 자리에 있는지."""
import json
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def test_gpt_plugin_icons_exist():
    # 경로가 틀리면 오류 없이 ChatGPT 기본 아이콘이 보인다
    gpt = os.path.join(ROOT, "gpt")
    with open(os.path.join(gpt, ".codex-plugin", "plugin.json"), encoding="utf-8") as f:
        interface = json.load(f)["interface"]
    for key in ("logo", "composerIcon"):
        assert interface[key].startswith("./"), key
        with open(os.path.join(gpt, interface[key]), "rb") as f:
            assert f.read(8) == b"\x89PNG\r\n\x1a\n", key
