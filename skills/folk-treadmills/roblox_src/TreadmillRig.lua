--!strict
-- TreadmillRig (ModuleScript, ServerStorage or ReplicatedStorage, next to TreadmillData).
-- Builds one rigged treadmill Model out of the imported kit folder:
--   local Rig = require(path.TreadmillRig)
--   local model = Rig.Build(game.ServerStorage.TreadmillSetKit, "Frost", CFrame.new(0, 0, 0), workspace)
-- Result: Model (PrimaryPart "Root", anchored, invisible; tag "Treadmill"; attributes Treadmill, Rarity, RunSpeed, Running)
--   Body + Belt welded to Root, every moving part on a Motor6D from Root with its joint at the hinge. An AnimationController + Animator is
--   included, so you can also animate it in the Animation Editor (joint names = part names). TreadmillAnimator plays the built-in motion.
local CollectionService = game:GetService("CollectionService")
local Data = require(script.Parent:WaitForChild("TreadmillData"))

local Rig = {}
Rig.YAW_FIX = 0 -- degrees; same value as the AxisProbe check gives for TreadmillSetSetup

local function parts(inst: Instance): { BasePart }
	local out: { BasePart } = {}
	for _, d in inst:GetDescendants() do
		if d:IsA("BasePart") then table.insert(out, d) end
	end
	return out
end

local function weld(a: BasePart, b: BasePart)
	local w = Instance.new("WeldConstraint")
	w.Part0, w.Part1, w.Parent = a, b, b
end

-- clones a kit model so that its file origin (= hinge) sits at cf; returns the solid part and all parts
local function place(kit: Instance, name: string, cf: CFrame, parent: Instance): (BasePart?, { BasePart })
	local src = kit:FindFirstChild(name)
	if not src then return nil, {} end
	local m = src:Clone()
	if m:IsA("Model") then
		m:PivotTo(cf * CFrame.Angles(0, math.rad(Rig.YAW_FIX), 0))
	elseif m:IsA("BasePart") then
		m:PivotTo(cf * CFrame.Angles(0, math.rad(Rig.YAW_FIX), 0))
	end
	local list = if m:IsA("BasePart") then { m :: BasePart } else parts(m)
	local solid: BasePart? = nil
	for _, p in list do
		local glow = string.match(p.Name, "_Glow_(%a+)")
		if glow then
			p.Material = Enum.Material.Neon
			p.Color = Data.Glow[glow] or p.Color
			p.CastShadow = false
			p.CanCollide = false -- glow pieces are thin skins; their hull would block the lane
		else
			p.Material = Enum.Material.SmoothPlastic
			solid = solid or p
		end
		p.CanTouch = false
		p.Massless = true
		p.Parent = parent
	end
	if m:IsA("Model") then m:Destroy() end
	solid = solid or list[1]
	if solid then
		for _, p in list do
			if p ~= solid then weld(solid, p) end
		end
	end
	return solid, list
end

function Rig.Build(kit: Instance, name: string, cf: CFrame, parent: Instance): Model
	local info = assert(Data.Treadmills[name], "unknown treadmill " .. name)
	local model = Instance.new("Model")
	model.Name = name
	model.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	local root = Instance.new("Part")
	root.Name, root.Size, root.Transparency = "Root", Vector3.new(1, 1, 1), 1
	root.Anchored, root.CanCollide, root.CanQuery, root.CanTouch = true, false, false, false
	root.CFrame = cf
	root.Parent = model
	model.PrimaryPart = root

	local body, bodyParts = place(kit, name, cf, model)
	assert(body, "kit has no model named " .. name)
	body.Name = "Body"
	for _, p in bodyParts do p.Anchored = false end
	weld(root, body)

	local b = info.belt
	local belt = Instance.new("Part")
	belt.Name = "Belt"
	belt.Size = Vector3.new(b.size[1], b.size[2], b.size[3])
	belt.CFrame = cf * CFrame.new(b.center[1], b.center[2], b.center[3])
	belt.Material, belt.Color = Enum.Material.SmoothPlastic, Color3.fromRGB(28, 28, 34)
	belt.TopSurface = Enum.SurfaceType.Smooth
	belt.Massless = true
	belt.Parent = model
	local id = Data.BeltImages[name]
	if id and id ~= "" then
		local t = Instance.new("Texture")
		t.Name, t.Texture, t.Face = "Scroll", id, Enum.NormalId.Top
		t.StudsPerTileU, t.StudsPerTileV = b.size[1], b.tileStuds
		t.Parent = belt
	else -- no image uploaded yet: use the imported belt mesh (looks right, does not scroll)
		local mesh, list = place(kit, name .. "Belt", cf, model)
		if mesh then
			belt.Transparency = 1
			for _, p in list do p.Anchored, p.CanCollide = false, false end
			weld(root, mesh)
		end
	end
	belt.Anchored = true -- its own anchored part, so AssemblyLinearVelocity can carry players

	local joints = Instance.new("Folder")
	joints.Name = "Joints"
	joints.Parent = model
	for _, r in info.parts do
		local hinge = CFrame.new(r.pivot[1], r.pivot[2], r.pivot[3])
		local solid, list = place(kit, r.part, cf * hinge, model)
		if solid then
			solid.Name = r.part
			for _, p in list do
				p.Anchored, p.CanCollide = false, false
				if r.fx then p.CanQuery = false end
				if r.blink then p.Transparency, p.CastShadow, p.CanQuery = 1, false, false end -- eyelids: shown only while blinking
			end
			if r.fx then solid:SetAttribute("VFX", true) end
			local j = Instance.new("Motor6D")
			j.Name = r.part
			j.Part0, j.Part1 = root, solid
			j.C0 = hinge
			j.C1 = solid.CFrame:ToObjectSpace(cf * hinge)
			j.Parent = joints
		else
			warn("TreadmillRig: kit has no model named " .. r.part)
		end
	end

	local ac = Instance.new("AnimationController")
	Instance.new("Animator").Parent = ac
	ac.Parent = model
	model:SetAttribute("Treadmill", name)
	model:SetAttribute("Rarity", info.rarity)
	model:SetAttribute("Running", true)
	model:SetAttribute("RunSpeed", 1)
	CollectionService:AddTag(model, "Treadmill")
	model.Parent = parent
	return model
end

return Rig
