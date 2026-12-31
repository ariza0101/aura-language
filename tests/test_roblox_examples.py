"""Static checks for the optional Roblox/Luau starter project."""
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROBLOX = ROOT / "examples" / "roblox"


def test_rojo_project_file_is_valid_and_maps_expected_services():
    project = json.loads((ROBLOX / "default.project.json").read_text(encoding="utf-8"))
    tree = project["tree"]
    assert tree["$className"] == "DataModel"
    assert tree["ReplicatedStorage"]["Shared"]["$path"] == "src/ReplicatedStorage/Shared"
    assert tree["ServerScriptService"]["Services"]["$path"] == "src/ServerScriptService/Services"
    assert tree["StarterPlayer"]["StarterPlayerScripts"]["$path"] == "src/StarterPlayer/StarterPlayerScripts"
    for relative in (
        "src/ReplicatedStorage/Shared/GameConfig.luau",
        "src/ServerScriptService/Services/Leaderstats.server.luau",
        "src/ServerScriptService/Services/CollectibleService.server.luau",
        "src/StarterPlayer/StarterPlayerScripts/Welcome.client.luau",
    ):
        assert (ROBLOX / relative).is_file()


def test_roblox_collectible_is_server_authoritative_and_checks_distance():
    source = (ROBLOX / "src/ServerScriptService/Services/CollectibleService.server.luau").read_text(encoding="utf-8")
    assert "prompt.Triggered:Connect(function(player: Player)" in source
    assert "GameConfig.CollectibleMaxDistance" in source
    assert "GameConfig.CollectibleCooldownSeconds" in source
    assert "coins.Value += GameConfig.CollectibleReward" in source
    assert "OnServerEvent" not in source


def test_roblox_examples_keep_client_presentation_separate():
    client = (ROBLOX / "src/StarterPlayer/StarterPlayerScripts/Welcome.client.luau").read_text(encoding="utf-8")
    server = (ROBLOX / "src/ServerScriptService/Services/Leaderstats.server.luau").read_text(encoding="utf-8")
    assert "Players.LocalPlayer" in client
    assert "Players.PlayerAdded" in server
    assert "Instance.new(\"IntValue\")" in server
    assert "DataStoreService" not in server
