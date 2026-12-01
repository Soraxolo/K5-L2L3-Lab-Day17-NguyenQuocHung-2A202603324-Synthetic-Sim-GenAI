"""Sinh ảnh dashcam bằng Stable Diffusion 1.5 cho 5 nhóm kịch bản Day 17.

Chạy: .venv-gen/bin/python work/gen_ai_images.py
Ảnh thô -> work/gen_raw/, nhật ký prompt/seed -> work/gen_log.json
"""
import json, os
from pathlib import Path
import torch
from diffusers import StableDiffusionPipeline

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "work/gen_raw"
OUT.mkdir(parents=True, exist_ok=True)

MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
REV = "451f4fe16113bff5a5d2269ed5ad43b0592e9a14"
W, H, STEPS, CFG = 640, 384, 32, 7.5

NEG = ("distorted limbs, extra arms, extra legs, deformed face, warped wheels, "
       "duplicate objects, melted car body, text, watermark, signature, illustration, "
       "cartoon, painting, cctv top view, aerial view, interior of car dashboard")

BASE = "photo taken from a car dashcam, forward facing view of the road, eye level, 35mm lens, "

GROUPS = {
    "g1": dict(
        desc="Trẻ em xuất hiện từ sau xe buýt đang đỗ",
        prompts=[
            BASE + "Vietnamese residential street, a city bus parked at the curb ahead, a child stepping out from behind the parked bus onto the road, overcast morning, documentary road safety photo",
            BASE + "narrow Vietnamese street, large bus stopped on the right side, small child walking out in front of the bus, parked motorbikes on the sidewalk, afternoon light",
            BASE + "Vietnamese suburban road, yellow school bus parked ahead, a child in a white shirt emerging from behind the bus, wet asphalt after rain",
            BASE + "Vietnamese town street, a bus stopped at a bus stop, two children crossing in front of the bus, a car waiting behind the bus, cloudy day",
        ]),
    "g2": dict(
        desc="Đêm mưa, người băng qua đường",
        prompts=[
            BASE + "Hanoi street at night, heavy rain, a pedestrian crossing the road ahead, wet road with reflections of street lights, headlights glare",
            BASE + "Vietnamese city street at night in the rain, a woman with an umbrella crossing in front of the car, a bus and a car ahead, reflective wet asphalt",
            BASE + "rainy night in Ho Chi Minh City, a man in a raincoat walking across the road, taillights of a car ahead, blurred rain streaks, dark sky",
            BASE + "night time heavy rain Vietnamese street, pedestrian crossing at a zebra crossing, city bus stopped at the crossing, wet reflective road",
        ]),
    "g3": dict(
        desc="Ngõ hẹp ban ngày, nhiều người và xe đỗ",
        prompts=[
            BASE + "narrow Vietnamese alley in daytime, parked cars along both sides, several people walking in the alley, laundry and shop signs, bright daylight",
            BASE + "tight residential alley in Hanoi old quarter, a car parked on the left, people walking towards the camera, low buildings, midday sun",
            BASE + "narrow lane in a Vietnamese neighbourhood, a delivery van parked ahead, two pedestrians passing by, daytime, cluttered street",
            BASE + "small Vietnamese street between houses, parked cars, a group of people standing and walking, sunny afternoon",
        ]),
    "g4": dict(
        desc="Sương mù hoặc ngược sáng",
        prompts=[
            BASE + "Vietnamese road in dense fog, a bus and a car ahead barely visible, a person standing on the roadside, low visibility, grey light",
            BASE + "foggy morning on a Vietnamese highway, truck and car ahead in the mist, a pedestrian walking on the shoulder, headlights in the fog",
            BASE + "driving into low sun glare on a Vietnamese street, strong backlight, silhouette of a pedestrian crossing, a car ahead, lens flare",
            BASE + "misty mountain road in Vietnam, a bus coming in the opposite direction, a person walking on the roadside, heavy fog, overcast",
        ]),
    "g5": dict(
        desc="Giờ tan tầm đông đúc",
        prompts=[
            BASE + "crowded Vietnamese city street at rush hour, buses and cars queued ahead, many pedestrians on the roadside, late afternoon",
            BASE + "traffic jam in Hanoi at rush hour, a city bus on the left, cars stopped ahead, people crossing between vehicles, hazy evening light",
            BASE + "busy street in Ho Chi Minh City during evening rush hour, bus stopped at the kerb, dense car traffic, pedestrians waiting to cross",
            BASE + "congested Vietnamese road at dusk, line of cars and a bus ahead, pedestrians walking along the road, street lights turning on",
        ]),
}

SEED0 = 172900
pipe = StableDiffusionPipeline.from_pretrained(
    MODEL, revision=REV, torch_dtype=torch.float16, safety_checker=None, variant="fp16").to("cuda")
pipe.set_progress_bar_config(disable=True)

log = []
k = 0
for g, cfg in GROUPS.items():
    idx = 0
    for p_i, prompt in enumerate(cfg["prompts"]):
        for rep in range(2):          # 2 seed / prompt -> 8 ảnh thô mỗi nhóm
            idx += 1; k += 1
            seed = SEED0 + 7 * k
            gen = torch.Generator("cuda").manual_seed(seed)
            img = pipe(prompt, negative_prompt=NEG, width=W, height=H,
                       num_inference_steps=STEPS, guidance_scale=CFG, generator=gen).images[0]
            name = f"{g}_{idx:02d}.png"
            img.save(OUT / name)
            log.append(dict(file=name, group=g, group_desc=cfg["desc"], prompt=prompt,
                            negative=NEG, seed=seed, steps=STEPS, guidance_scale=CFG,
                            size=[W, H], model=MODEL, model_revision=REV))
            print(name, "seed", seed, flush=True)
json.dump(log, open(ROOT / "work/gen_log.json", "w"), indent=1, ensure_ascii=False)
print("DONE", len(log))
