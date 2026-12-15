-- Run with execute_luau (Edit datamodel). Returns lighting.json text for render_preview.py; save it next to the
-- recipe (or pass --lighting). Sky/ground colours are not in Lighting: keep the defaults or eyeball a screenshot.
local L = game:GetService("Lighting")
local function c3(c) return { c.R, c.G, c.B } end
local sd = L:GetSunDirection()
local out = {
	Brightness = L.Brightness, ClockTime = L.ClockTime, ExposureCompensation = L.ExposureCompensation,
	SunDirection = { sd.X, sd.Y, sd.Z }, Ambient = c3(L.Ambient), OutdoorAmbient = c3(L.OutdoorAmbient),
	ColorShift_Top = c3(L.ColorShift_Top), ShadowSoftness = L.ShadowSoftness,
	ColorCorrection = { Brightness = 0, Contrast = 0, Saturation = 0 },
	SkyHorizon = { 0.12, 0.62, 1.0 }, SkyZenith = { 0.0, 0.42, 1.0 }, Ground = { 0.26, 0.70, 0.07 },
}
for _, e in L:GetChildren() do
	if e:IsA("ColorCorrectionEffect") and e.Enabled then
		out.ColorCorrection = { Brightness = e.Brightness, Contrast = e.Contrast, Saturation = e.Saturation }
	end
end
return game:GetService("HttpService"):JSONEncode(out)
