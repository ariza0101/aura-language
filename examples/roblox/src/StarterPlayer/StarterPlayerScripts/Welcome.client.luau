-- Client-only presentation example. Gameplay rewards remain server-authoritative.

local Players = game:GetService("Players")
local player = Players.LocalPlayer

print(("Welcome, %s!"):format(player.DisplayName))
