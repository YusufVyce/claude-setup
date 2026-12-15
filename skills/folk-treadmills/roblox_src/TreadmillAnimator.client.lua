--!strict
-- TreadmillAnimator (LocalScript, StarterPlayerScripts). Animates every model tagged "Treadmill": scrolls the belt, spins the roller and
-- moves the parts listed in TreadmillData (put that ModuleScript in ReplicatedStorage). Runs on the client only, skips far models.
-- Per model attributes: Running (bool), RunSpeed (1 = normal; 2 = twice as fast). Speed changes ease in and out.
local CollectionService = game:GetService("CollectionService")
local RunService = game:GetService("RunService")
local Data = require(game:GetService("ReplicatedStorage"):WaitForChild("TreadmillData"))

local RANGE = 350 -- studs from the camera
local BELT_STUDS = 16 -- belt studs per second at RunSpeed 1 (16 = default WalkSpeed: run forward and you stay in place)
local CARRY = true -- the belt physically carries whoever stands on it
local BELT_DIR = 1 -- set to -1 if the belt pattern moves the wrong way
local EASE = 4

type Entry = { info: any, t: number, v: number, blink: number, shut: boolean, twice: boolean }
local entries: { [Model]: Entry } = {}

local function add(inst: Instance)
	local info = inst:IsA("Model") and Data.Treadmills[inst:GetAttribute("Treadmill") :: any]
	if info then entries[inst :: Model] = { info = info, t = math.random() * 10, v = 0, blink = 1 + math.random() * 4, shut = false, twice = false } end
end

local base: (any, number) -> CFrame
local function offset(r: any, t: number): CFrame
	if r.look then -- heads glance left and right, hold, and nod a little on top of their own motion
		local yaw, nod = r.look * math.tanh(2.2 * math.sin(t * 0.9)), 1.6 * math.sin(t * 1.7 + 1)
		return CFrame.Angles(math.rad(nod), math.rad(yaw), 0) * base(r, t)
	end
	return base(r, t)
end

function base(r: any, t: number): CFrame
	local m, amp, side = r.motion, r.amp, r.side
	local s = math.sin(t * r.speed + r.phase)
	if m == "spinX" then return CFrame.Angles(math.rad(amp * t), 0, 0)
	elseif m == "spinY" then return CFrame.Angles(0, math.rad(amp * t * side), 0)
	elseif m == "spinZ" then return CFrame.Angles(0, 0, math.rad(amp * t * side))
	elseif m == "rockX" then return CFrame.Angles(math.rad(amp * s), 0, 0)
	elseif m == "rockY" then return CFrame.Angles(0, math.rad(amp * s * side), 0)
	elseif m == "rockZ" or m == "flap" then return CFrame.Angles(0, 0, math.rad(amp * s * side))
	elseif m == "bob" then return CFrame.new(0, amp * (0.5 + 0.5 * s), 0)
	elseif m == "jitter" then
		local k = math.floor(t * r.speed) + r.phase
		local function h(n: number): number
			return ((math.sin(k * 12.9898 + n * 78.233) * 43758.5453) % 1) * 2 - 1
		end
		return CFrame.new(amp * 0.3 * h(1), amp * 0.3 * h(3), amp * 0.3 * h(2))
	elseif m == "chomp" then return CFrame.Angles(-math.rad(amp * (0.5 + 0.5 * s)), 0, 0)
	end
	return CFrame.identity
end

RunService.PreRender:Connect(function(dt: number)
	local cam = workspace.CurrentCamera
	if not cam then return end
	local eye = cam.CFrame.Position
	for model, e in entries do
		local root = model.PrimaryPart
		if not root then continue end
		local want = if model:GetAttribute("Running") == false then 0 else (model:GetAttribute("RunSpeed") :: any) or 1
		e.v += (want - e.v) * math.min(1, dt * EASE)
		if (root.Position - eye).Magnitude > RANGE then continue end
		-- looked up every frame: with StreamingEnabled the parts arrive (and leave) after the model itself
		-- blink: the lids part is simply visible for a moment; now and then twice in a row
		e.blink -= dt
		if e.blink <= 0 then
			e.shut = not e.shut
			if e.shut then
				e.blink = 0.13
			else
				e.twice = not e.twice and math.random() < 0.25
				e.blink = if e.twice then 0.14 else 2.2 + math.random() * 3.5
			end
			for _, r in e.info.parts do
				local lid = r.blink and model:FindFirstChild(r.part)
				if lid and lid:IsA("BasePart") then lid.Transparency = if e.shut then 0 else 1 end
			end
		end
		local belt = model:FindFirstChild("Belt") :: BasePart?
		if belt and CARRY then belt.AssemblyLinearVelocity = root.CFrame.ZVector * BELT_STUDS * BELT_DIR * e.v end
		if e.v < 0.01 then continue end
		e.t += dt * e.v
		local joints = model:FindFirstChild("Joints")
		if joints then
			for _, r in e.info.parts do
				local j = joints:FindFirstChild(r.part) :: Motor6D?
				if j then j.C0 = CFrame.new(r.pivot[1], r.pivot[2], r.pivot[3]) * offset(r, e.t) end
			end
		end
		local tex = belt and belt:FindFirstChild("Scroll") :: Texture?
		if tex then tex.OffsetStudsV = (e.t * BELT_STUDS * BELT_DIR) % e.info.belt.tileStuds end
	end
end)

CollectionService:GetInstanceAddedSignal("Treadmill"):Connect(function(inst) task.spawn(add, inst) end)
CollectionService:GetInstanceRemovedSignal("Treadmill"):Connect(function(inst) entries[inst :: any] = nil end)
for _, inst in CollectionService:GetTagged("Treadmill") do task.spawn(add, inst) end
