-- Shared, non-secret game configuration.
-- Values here replicate to clients; never put credentials or private server data here.

local GameConfig = {
    StartingCoins = 0,
    CollectibleReward = 1,
    CollectibleCooldownSeconds = 1,
    CollectibleMaxDistance = 18,
}

return table.freeze(GameConfig)
