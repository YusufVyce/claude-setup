--!strict
-- TreadmillVFX (LocalScript, StarterPlayerScripts). Particles, lights, helixes and timed bursts: a different effect for every treadmill (TreadmillEffects.VFX).
-- Auras and particles only, nothing on the floor. Textures: Effects.VFXImages (blank = built-in Roblox ones). Effects exist only while a treadmill is near, follow Running / RunSpeed, and thin out on
-- low graphics. Fire a burst from anywhere (e.g. on a speed gain) by changing the attribute: model:SetAttribute("Burst", os.clock())
local CollectionService = game:GetService("CollectionService")
local RunService = game:GetService("RunService")
local Data = require(game:GetService("ReplicatedStorage"):WaitForChild("TreadmillData"))
local Effects = require(game:GetService("ReplicatedStorage"):WaitForChild("TreadmillEffects"))
local Floaters = require(game:GetService("ReplicatedStorage"):WaitForChild("TreadmillFloaters"))
local Points = require(game:GetService("ReplicatedStorage"):WaitForChild("TreadmillPoints"))

local NEAR, FAR = 350, 380 -- build inside NEAR, remove outside FAR
local SPARK, SMOKE, FIRE = "rbxasset://textures/particles/sparkles_main.dds", "rbxasset://textures/particles/smoke_main.dds", "rbxasset://textures/particles/fire_main.dds"
local FALLBACK = { glow = SMOKE, wisp = FIRE, smoke = SMOKE } -- everything else falls back to SPARK
local SHEET = { wisp = "OneShot", smoke = "OneShot", bat = "Loop", butterfly = "Loop", pflame = "OneShot", pmist = "OneShot" } -- 4x4 flipbooks
local ORIENT = { cam = Enum.ParticleOrientation.FacingCamera, up = Enum.ParticleOrientation.FacingCameraWorldUp, vel = Enum.ParticleOrientation.VelocityParallel }
local FACE = { Top = Enum.NormalId.Top, Bottom = Enum.NormalId.Bottom, Front = Enum.NormalId.Front, Back = Enum.NormalId.Back, Left = Enum.NormalId.Left, Right = Enum.NormalId.Right }

local function nseq(t: any, mul: number?): NumberSequence
	local keys = {}
	for _, k in t do table.insert(keys, NumberSequenceKeypoint.new(k[1], k[2] * (mul or 1))) end
	return NumberSequence.new(keys)
end
local function cseq(list: any): ColorSequence
	local n, keys = #list, {}
	for i, hex in list do table.insert(keys, ColorSequenceKeypoint.new(if n > 1 then (i - 1) / (n - 1) else 0, Color3.fromHex(hex))) end
	if n == 1 then return ColorSequence.new(Color3.fromHex(list[1])) end
	return ColorSequence.new(keys)
end
local function quality(): number
	local ok, q = pcall(function() return UserSettings():GetService("UserGameSettings").SavedQualityLevel.Value end)
	if not ok or q == 0 then return 0.8 end
	return math.clamp(q / 7, 0.35, 1)
end

type Point = { cf: CFrame, part: string }
type Fx = { near: number,  folder: Model?, emitters: { { e: ParticleEmitter, rate: number, n: number, period: number, due: number, pts: { Point }?, holder: BasePart?, acc: number, queue: number } }, lights: { { l: PointLight, b: number } }, orbits: { { p: BasePart, o: any, a: number } }, floats: { { p: BasePart, f: any } }, t: number, flicker: boolean, v: number, pulse: number, conn: RBXScriptConnection? }
local live: { [Model]: Fx } = {}

local function emitter(L: any, holder: BasePart): ParticleEmitter
	local e = Instance.new("ParticleEmitter")
	local own = Effects.VFXImages[L.tex]
	local hasOwn = own ~= nil and own ~= ""
	e.Texture = if hasOwn then own else (FALLBACK[L.tex] or SPARK)
	if hasOwn and SHEET[L.tex] then
		e.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
		if SHEET[L.tex] == "Loop" then
			e.FlipbookMode = Enum.ParticleFlipbookMode.Loop
			e.FlipbookFramerate = NumberRange.new(14)
			e.FlipbookStartRandom = true
		else
			e.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
		end
	end
	e.Lifetime = NumberRange.new(L.life[1], L.life[2])
	e.Speed = NumberRange.new(L.speed[1], L.speed[2])
	e.SpreadAngle = Vector2.new(L.spread, L.spread)
	e.Acceleration = Vector3.new(L.acc[1], L.acc[2], L.acc[3])
	e.Drag = L.drag
	e.Orientation = ORIENT[L.mode]
	if L.mode == "vel" then
		e.Rotation = NumberRange.new(90) -- texture is drawn upright
	elseif L.rot ~= 0 then
		e.Rotation = NumberRange.new(-180, 180)
		e.RotSpeed = NumberRange.new(-L.rot, L.rot)
	end
	e.EmissionDirection = FACE[L.dir]
	e.Transparency = nseq(L.trans)
	e.Squash = NumberSequence.new(L.squash)
	if L.inward then
		e.Shape = Enum.ParticleEmitterShape.Sphere
		e.ShapeInOut = Enum.ParticleEmitterShapeInOut.Inward
		e.ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface
	end
	e.Color, e.Brightness, e.LightEmission = cseq(L.colors), L.br, L.le
	e.Size, e.ZOffset = nseq(L.size), L.z
	e.LightInfluence = 0
	e.LockedToPart = L.lock
	e.Rate = 0
	e.Parent = holder
	return e
end

-- where the effect leaves the model: exposed surface points with their outward normal, per treadmill
local NORMAL = { [0] = CFrame.Angles(0, 0, -math.pi / 2), CFrame.Angles(0, 0, math.pi / 2), CFrame.identity, CFrame.Angles(math.pi, 0, 0), CFrame.Angles(math.pi / 2, 0, 0), CFrame.Angles(-math.pi / 2, 0, 0) }
local parsed: { [string]: { any } } = {}
local function outlets(name: string, src: string): { Point }?
	if src == "" or not Points[name] then return nil end
	if not parsed[name] then
		local all = {}
		for x, y, z, n, part, glow in string.gmatch(Points[name], "([^,;]+),([^,;]+),([^,;]+),(%d),([^,;]*),(%d)") do
			table.insert(all, { cf = CFrame.new(tonumber(x) :: number, tonumber(y) :: number, tonumber(z) :: number) * NORMAL[tonumber(n) :: number] * CFrame.new(0, 0.4, 0), part = if part == "" then "" else name .. part, n = n, z = tonumber(z), glow = glow == "1" })
		end
		parsed[name] = all
	end
	local out = {}
	for _, p in parsed[name] do
		local ok = src == "any" or (src == "glow" and p.glow) or (src == "side" and p.n ~= "2") or (src == "top" and p.n == "2") or (src == "head" and p.z < -7) or (src == "headtop" and p.n == "2" and p.z < -7)
		if ok then table.insert(out, p) end
	end
	return if #out > 4 then out else parsed[name]
end

local pivots: { [string]: CFrame } = {}
local function rest(model: Model, part: string): CFrame -- hinge at rest -> treadmill space
	local cf = pivots[part]
	if not cf then
		cf = CFrame.identity
		for _, r in Data.Treadmills[model:GetAttribute("Treadmill") :: any].parts do
			if r.part == part then cf = CFrame.new(-r.pivot[1], -r.pivot[2], -r.pivot[3]) end
		end
		pivots[part] = cf
	end
	return cf
end

local function emit(fx: Fx, e: ParticleEmitter, L: any, q: number, name: string?, holder: BasePart?)
	local n, period = L.burst[1], L.burst[2]
	table.insert(fx.emitters, { e = e, rate = if n > 0 then 0 elseif L.lock then L.rate else L.rate * q, n = if n > 0 then math.max(1, math.ceil(n * q)) else 0, period = period, due = os.clock() + 0.3 + math.random() * 0.5, pts = if name then outlets(name, L.src) else nil, holder = holder, acc = 0, queue = 0 })
end

-- an invisible carrier that circles the head and drops particles (helix), or a glowing comet with a trail
local function orbiter(o: any, parent: Instance, fx: Fx, q: number): BasePart
	local p = Instance.new("Part")
	if o.layer then
		p.Name, p.Transparency, p.Anchored, p.Size = "Helix", 1, true, Vector3.one * 0.4
		p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = false, false, false, false
		emit(fx, emitter(o.layer, p), o.layer, q)
		p.Parent = parent
		return p
	end
	p.Name, p.Shape, p.Material = "Orbit", Enum.PartType.Ball, Enum.Material.Neon
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Size, p.Color = Vector3.one * o.w * 0.4, Color3.new(1, 1, 1)
	local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
	a0.Position, a1.Position = Vector3.new(0, o.w / 2, 0), Vector3.new(0, -o.w / 2, 0)
	a0.Parent, a1.Parent = p, p
	local t = Instance.new("Trail")
	t.Attachment0, t.Attachment1 = a0, a1
	t.FaceCamera, t.LightEmission, t.LightInfluence, t.Brightness = true, 0.4, 0, 1
	t.Color = ColorSequence.new(Color3.fromHex(o.color))
	t.Transparency = NumberSequence.new(0.15, 1)
	t.WidthScale = NumberSequence.new(1, 0.1)
	t.Lifetime = 0.7
	t.Parent = p
	p.Parent = parent
	return p
end

local function build(model: Model, fx: Fx)
	local spec = Effects.VFX[model:GetAttribute("Treadmill") :: any]
	local root = model.PrimaryPart
	if not spec or not root then return end
	local q = quality()
	local folder = Instance.new("Model")
	folder.Name = "VFX"
	for _, L in spec.layers do
		local p = Instance.new("Part")
		p.Name, p.Transparency, p.Anchored = "Emit", 1, true
		p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = false, false, false, false
		p.Size = if L.src ~= "" then Vector3.one * 0.2 else Vector3.new(L.box[1], L.box[2], L.box[3])
		p.CFrame = root.CFrame * CFrame.new(L.at[1], L.at[2], L.at[3])
		p.Parent = folder
		emit(fx, emitter(L, p), L, q, model:GetAttribute("Treadmill") :: any, p)
	end
	for _, s in spec.lights do
		local p = Instance.new("Part")
		p.Name, p.Transparency, p.Anchored, p.Size = "Light", 1, true, Vector3.one
		p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = false, false, false, false
		p.CFrame = root.CFrame * CFrame.new(s.at[1], s.at[2], s.at[3])
		p.Parent = folder
		local l = Instance.new("PointLight")
		l.Color, l.Range, l.Brightness, l.Shadows = Color3.fromHex(s.color), s.range, 0, false
		l.Parent = p
		table.insert(fx.lights, { l = l, b = s.brightness })
	end
	for _, o in spec.orbits do
		for i = 1, o.n do
			table.insert(fx.orbits, { p = orbiter(o, folder, fx, q), o = o, a = (i - 1) / o.n * math.pi * 2 })
		end
	end
	-- floating glow shapes beside the lane (Neon meshes from ReplicatedStorage.TreadmillFXKit)
	local kit = game:GetService("ReplicatedStorage"):FindFirstChild("TreadmillFXKit")
	local floaters = Floaters[model:GetAttribute("Treadmill") :: any]
	if kit and floaters then
		for i, f in floaters do
			local src = kit:FindFirstChild("FX_" .. f.mesh)
			if src and (q > 0.5 or i % 2 == 1) then
				local p = src:Clone() :: BasePart
				p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
				p.Material, p.Color, p.Size = Enum.Material.Neon, Color3.fromHex(f.color), p.Size * f.s
				p.CFrame = root.CFrame * CFrame.new(f.x, f.y, f.z)
				p.Parent = folder
				table.insert(fx.floats, { p = p, f = f })
			end
		end
	end
	fx.flicker = spec.flicker
	fx.folder = folder
	folder.Parent = workspace
end

local function clear(fx: Fx)
	if fx.folder then fx.folder:Destroy() end
	fx.folder, fx.emitters, fx.lights, fx.orbits, fx.floats = nil, {}, {}, {}, {}
end

local function burst(fx: Fx)
	if not fx.folder then return end
	for _, x in fx.emitters do
		if x.rate > 0 and x.e.LightEmission > 0.3 and not x.e.LockedToPart then
			local n = math.ceil(math.min(14, x.rate * 0.6))
			if x.pts then x.queue += n else x.e:Emit(n) end
		end
	end
	fx.pulse = 1
end

local function add(inst: Instance)
	if not inst:IsA("Model") or not Effects.VFX[inst:GetAttribute("Treadmill") :: any] then return end
	local fx: Fx = { floats = {}, t = math.random() * 20, near = 1, folder = nil, emitters = {}, lights = {}, orbits = {}, flicker = false, v = 0, pulse = 0, conn = nil }
	fx.conn = inst:GetAttributeChangedSignal("Burst"):Connect(function() burst(fx) end)
	live[inst] = fx
end
local function remove(inst: Instance)
	local fx = live[inst :: any]
	if fx then
		clear(fx)
		if fx.conn then fx.conn:Disconnect() end
		live[inst :: any] = nil
	end
end

local acc = 0
RunService.Heartbeat:Connect(function(dt: number)
	acc += dt
	if acc < 1 / 20 then return end
	dt, acc = acc, 0
	local cam = workspace.CurrentCamera
	if not cam then return end
	local eye, now = cam.CFrame.Position, os.clock()
	for model, fx in live do
		local root = model.PrimaryPart
		if root then
			local d = (root.Position - eye).Magnitude
			if not fx.folder and d < NEAR then build(model, fx) elseif fx.folder and d > FAR then clear(fx) end
			if fx.folder then
				local want = if model:GetAttribute("Running") == false then 0.25 else math.clamp((model:GetAttribute("RunSpeed") :: any) or 1, 0.25, 2)
				fx.v += (want - fx.v) * math.min(1, dt * 4)
				fx.near = math.round((if d > 150 then 0.5 else math.clamp((d - 10) / 30, 0.35, 1)) * 4) / 4 -- calmer when the camera is close
				fx.pulse = math.max(0, fx.pulse - dt * 2.5)
				for _, x in fx.emitters do -- timed bursts: emit on the beat, faster when the runner is faster
					if x.n > 0 and now >= x.due then
						x.due = now + x.period / math.clamp(fx.v, 0.5, 2)
						if fx.v > 0.3 then
							if x.pts then x.queue += x.n else x.e:Emit(math.max(1, math.floor(x.n * fx.near))) end
						end
					end
				end
				for _, x in fx.emitters do -- only write real changes: writing Rate restarts the emission timer
					local r = x.rate * fx.v * (if x.e.LockedToPart then 1 else fx.near)
					if x.n == 0 and not x.pts and math.abs(x.e.Rate - r) > x.rate * 0.05 then x.e.Rate = r end
				end
				for i, x in fx.lights do
					local breathe = 0.85 + 0.15 * math.sin(now * 2.2 + i)
					if fx.flicker and math.random() < 0.25 then breathe = math.random() * 1.2 end
					x.l.Brightness = x.b * 0.16 * (breathe * fx.v + fx.pulse * 2)
				end
			end
		end
	end
end)

-- comets move every frame, emitters and lights only need 20 Hz
RunService.PreRender:Connect(function(dt: number)
	local cam = workspace.CurrentCamera
	if not cam then return end
	local eye = cam.CFrame.Position
	for model, fx in live do
		local root = model.PrimaryPart
		if fx.folder and root then
			-- spray: every frame the outlet jumps to another spot on the model (moving parts included) and lets particles out along the surface normal
			local joints = model:FindFirstChild("Joints")
			for _, x in fx.emitters do
				if x.pts and x.holder then
					x.acc = math.min(x.acc + x.rate * fx.v * fx.near * dt, 3)
					local n = math.floor(x.acc)
					x.acc -= n
					if x.queue > 0 then
						local k = math.min(x.queue, 2)
						x.queue -= k
						n += k
					end
					if n > 0 then
						local p = x.pts[math.random(#x.pts)]
						local j = if p.part ~= "" and joints then joints:FindFirstChild(p.part) :: Motor6D? else nil
						local body = j and j.Part1
						if body and j then
							x.holder.CFrame = body.CFrame * j.C1 * rest(model, p.part) * p.cf
						else
							x.holder.CFrame = root.CFrame * p.cf
						end
						if (x.holder.Position - eye).Magnitude > 14 then x.e:Emit(n) end -- never right in the player's face
					end
				end
			end
			fx.t += dt * math.max(fx.v, 0.3)
			local t = fx.t
			for _, x in fx.floats do -- hover, turn, orbit
				local f = x.f
				local a, y = math.rad(f.v * t) + f.p, f.y + f.bob * math.sin(t * f.w * 1.57 + f.p)
				local at, rot
				if f.style == "orbit" then
					at, rot = CFrame.new(17 * math.cos(a), y, 4 + 20 * math.sin(a)), CFrame.Angles(0, a * 2, 0)
				else
					at = CFrame.new(f.x, y, f.z)
					rot = if f.style == "tilt" then CFrame.Angles(1.15, 0, if f.x > 0 then 0.35 else -0.35) * CFrame.Angles(0, 0, a)
						elseif f.style == "face" then CFrame.Angles(0, 0, a)
						elseif f.style == "spin" then CFrame.Angles(0, a, 0)
						elseif f.style == "tumble" then CFrame.Angles(a * 0.7, a, a * 0.4)
						else CFrame.Angles(0, math.sin(a * 0.8) * 0.5, math.sin(a) * 0.4)
				end
				x.p.CFrame = root.CFrame * at * rot
			end
			for _, x in fx.orbits do
				x.a += math.rad(x.o.v) * dt * math.max(fx.v, 0.25)
				local c, s = math.cos(x.a), math.sin(x.a)
				x.p.CFrame = root.CFrame * CFrame.new(c * x.o.r, x.o.y + s * math.sin(math.rad(x.o.tilt)) * x.o.r + math.sin(x.a * x.o.k) * x.o.h, s * x.o.r * 0.8 + x.o.z)
			end
		end
	end
end)

CollectionService:GetInstanceAddedSignal("Treadmill"):Connect(add)
CollectionService:GetInstanceRemovedSignal("Treadmill"):Connect(remove)
for _, inst in CollectionService:GetTagged("Treadmill") do add(inst) end
