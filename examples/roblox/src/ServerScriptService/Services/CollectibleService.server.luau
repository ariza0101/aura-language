-- Server-authoritative collectible example.
-- Create Workspace/Collectibles and place BaseParts with a ProximityPrompt inside.

local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local GameConfig = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("GameConfig"))

local folder = Workspace:WaitForChild("Collectibles")
local lastTriggeredAt: {[Player]: number} = {}

local function connectCollectible(instance: Instance)
    if not instance:IsA("BasePart") then
        return
    end

    local prompt = instance:FindFirstChildOfClass("ProximityPrompt")
    if not prompt then
        warn(("Collectible %s has no ProximityPrompt"):format(instance:GetFullName()))
        return
    end

    prompt.Triggered:Connect(function(player: Player)
        local character = player.Character
        local root = character and character:FindFirstChild("HumanoidRootPart")
        if not root or not root:IsA("BasePart") then
            return
        end

        local distance = (root.Position - instance.Position).Magnitude
        if distance > GameConfig.CollectibleMaxDistance then
            return
        end

        local now = os.clock()
        local previous = lastTriggeredAt[player] or 0
        if now - previous < GameConfig.CollectibleCooldownSeconds then
            return
        end
        lastTriggeredAt[player] = now

        local leaderstats = player:FindFirstChild("leaderstats")
        local coins = leaderstats and leaderstats:FindFirstChild("Coins")
        if coins and coins:IsA("IntValue") then
            coins.Value += GameConfig.CollectibleReward
            instance:Destroy()
        end
    end)
end

for _, collectible in folder:GetChildren() do
    connectCollectible(collectible)
end

folder.ChildAdded:Connect(connectCollectible)

Players.PlayerRemoving:Connect(function(player)
    lastTriggeredAt[player] = nil
end)
