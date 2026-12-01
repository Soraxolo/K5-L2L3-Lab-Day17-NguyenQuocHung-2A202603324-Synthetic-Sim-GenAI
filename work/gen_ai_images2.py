"""Lượt sinh thứ hai: bù nhóm G1, G4 (lượt 1 ra ảnh trống, không có vật để gán nhãn) và G5."""
import json
from pathlib import Path
import torch
from diffusers import StableDiffusionPipeline

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "work/gen_raw"; OUT.mkdir(parents=True, exist_ok=True)
MODEL = "stable-diffusion-v1-5/stable-diffusion-v1-5"
REV = "451f4fe16113bff5a5d2269ed5ad43b0592e9a14"
W, H, STEPS, CFG = 640, 384, 32, 7.5

NEG = ("aerial view, drone view, top down, long exposure, light trails, empty road, "
       "distorted limbs, extra arms, deformed face, warped wheels, duplicate objects, "
       "text, watermark, illustration, cartoon, split image, collage, border")
BASE = "photo taken from a car dashcam, forward facing view of the road, eye level, 35mm lens, "

JOBS = [
    ("g1", BASE + "Vietnamese residential street, a city bus stopped at the kerb on the right, a child in a red t-shirt walking onto the road in front of the bus, a car coming the other way, overcast morning"),
    ("g1", BASE + "school bus parked on the right side of a Vietnamese street, a small boy stepping into the lane ahead of the car, houses and shops, daylight"),
    ("g1", BASE + "Vietnamese town street, large bus at a bus stop ahead, a child walking across the road in front of the bus, an adult on the pavement, cloudy afternoon"),
    ("g1", BASE + "quiet Vietnamese street, bus stopped ahead on the right, two children running across the road, a white car parked on the left, daytime"),
    ("g4", BASE + "thick fog on a Vietnamese street, a bus and a car about twenty metres ahead with their lights on, a man in a jacket walking on the roadside, low visibility"),
    ("g4", BASE + "foggy morning, a white car directly ahead on the road and a bus behind it, a pedestrian walking along the shoulder, grey misty light"),
    ("g4", BASE + "driving towards the low sun on a Vietnamese road, strong backlight, a car ahead in silhouette and a person crossing the road, long shadows"),
    ("g4", BASE + "hazy backlit street in Vietnam, bus stopped ahead, silhouette of a pedestrian walking in front of the bus, sun low behind the buildings"),
    ("g5", BASE + "bumper to bumper traffic in a Vietnamese city, a city bus directly ahead in the same lane, cars on both sides, pedestrians walking along the kerb, late afternoon"),
    ("g5", BASE + "rush hour in Hanoi, a bus stopped at the kerb on the right, cars queued ahead, two pedestrians crossing in front of the car, street level view"),
    ("g2", BASE + "rainy night in a Vietnamese city, a pedestrian in a dark coat walking across the road right in front of the car, a bus with lit windows stopped on the right, wet asphalt"),
    ("g2", BASE + "night rain, a woman crossing a Vietnamese street, a white car stopped ahead, street lamp reflections on the wet road"),
]

SEED0 = 174000
pipe = StableDiffusionPipeline.from_pretrained(
    MODEL, revision=REV, torch_dtype=torch.float16, safety_checker=None, variant="fp16").to("cuda")
pipe.set_progress_bar_config(disable=True)

log = json.load(open(ROOT / "work/gen_log.json"))
have = {g: max([int(e["file"].split("_")[1][:2]) for e in log if e["group"] == g] + [0])
        for g in ("g1", "g2", "g3", "g4", "g5")}
k = 0
for g, prompt in JOBS:
    for rep in range(2):
        k += 1; have[g] += 1
        seed = SEED0 + 11 * k
        img = pipe(prompt, negative_prompt=NEG, width=W, height=H, num_inference_steps=STEPS,
                   guidance_scale=CFG, generator=torch.Generator("cuda").manual_seed(seed)).images[0]
        name = f"{g}_{have[g]:02d}.png"
        img.save(OUT / name)
        log.append(dict(file=name, group=g, group_desc="", prompt=prompt, negative=NEG, seed=seed,
                        steps=STEPS, guidance_scale=CFG, size=[W, H], model=MODEL, model_revision=REV))
        print(name, "seed", seed, flush=True)
json.dump(log, open(ROOT / "work/gen_log.json", "w"), indent=1, ensure_ascii=False)
print("DONE total", len(log))
