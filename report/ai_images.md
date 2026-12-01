# Ảnh sinh bằng AI

- **Model / công cụ:** Stable Diffusion v1.5 (`stable-diffusion-v1-5/stable-diffusion-v1-5`, revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`, weights fp16), chạy bằng `diffusers` 0.43.0 trên GPU RTX 4060 Laptop 8 GB tại máy cá nhân. Sinh text-to-image, scheduler mặc định (PNDM), 32 bước, `guidance_scale=7.5`, ảnh 640×384. Script: [`work/gen_ai_images.py`](../work/gen_ai_images.py) (lượt 1) và [`work/gen_ai_images2.py`](../work/gen_ai_images2.py) (lượt 2). Mỗi ảnh có seed cố định nên sinh lại được y hệt; prompt + seed đầy đủ nằm trong [`work/gen_log.json`](../work/gen_log.json), riêng 25 ảnh đã giữ thì trong [`work/selection.json`](../work/selection.json).
- **Giấy phép:** trọng số SD 1.5 theo CreativeML OpenRAIL-M; ảnh sinh ra chỉ dùng cho bài tập, không dùng vào các mục đích bị cấm trong giấy phép. Ảnh CARLA ghi công theo `data/class_pack/ATTRIBUTION.csv`.

## Prompt đã dùng

Negative prompt dùng chung cho lượt 1:

```
distorted limbs, extra arms, extra legs, deformed face, warped wheels, duplicate objects,
melted car body, text, watermark, signature, illustration, cartoon, painting, cctv top view,
aerial view, interior of car dashboard
```

Lượt 2 thêm vào negative prompt: `aerial view, drone view, top down, long exposure, light trails, empty road, split image, collage, border` — vì lượt 1 ra nhiều ảnh chụp từ trên cao, ảnh phơi sáng dài chỉ còn vệt đèn, và ảnh đường trống.

Mọi prompt đều bắt đầu bằng tiền tố cố định để ép đúng góc nhìn dashcam:

```
photo taken from a car dashcam, forward facing view of the road, eye level, 35mm lens, ...
```

**G1 — Trẻ em xuất hiện từ sau xe buýt đang đỗ** — prompt của các ảnh đã giữ:

- `Vietnamese residential street, a city bus stopped at the kerb on the right, a child in a red t-shirt walking onto the road in front of the bus, a car coming the other way, overcast morning`
- `Vietnamese town street, large bus at a bus stop ahead, a child walking across the road in front of the bus, an adult on the pavement, cloudy afternoon`
- `quiet Vietnamese street, bus stopped ahead on the right, two children running across the road, a white car parked on the left, daytime`
- `school bus parked on the right side of a Vietnamese street, a small boy stepping into the lane ahead of the car, houses and shops, daylight`

**G2 — Đêm mưa, người băng qua đường** — prompt của các ảnh đã giữ:

- `Vietnamese city street at night in the rain, a woman with an umbrella crossing in front of the car, a bus and a car ahead, reflective wet asphalt`
- `night rain, a woman crossing a Vietnamese street, a white car stopped ahead, street lamp reflections on the wet road`
- `rainy night in Ho Chi Minh City, a man in a raincoat walking across the road, taillights of a car ahead, blurred rain streaks, dark sky`
- `rainy night in a Vietnamese city, a pedestrian in a dark coat walking across the road right in front of the car, a bus with lit windows stopped on the right, wet asphalt`

**G3 — Ngõ hẹp ban ngày, nhiều người và xe đỗ** — prompt của các ảnh đã giữ:

- `narrow Vietnamese alley in daytime, parked cars along both sides, several people walking in the alley, laundry and shop signs, bright daylight`
- `small Vietnamese street between houses, parked cars, a group of people standing and walking, sunny afternoon`
- `tight residential alley in Hanoi old quarter, a car parked on the left, people walking towards the camera, low buildings, midday sun`

**G4 — Sương mù hoặc ngược sáng** — prompt của các ảnh đã giữ:

- `Vietnamese road in dense fog, a bus and a car ahead barely visible, a person standing on the roadside, low visibility, grey light`
- `foggy morning on a Vietnamese highway, truck and car ahead in the mist, a pedestrian walking on the shoulder, headlights in the fog`
- `foggy morning, a white car directly ahead on the road and a bus behind it, a pedestrian walking along the shoulder, grey misty light`
- `hazy backlit street in Vietnam, bus stopped ahead, silhouette of a pedestrian walking in front of the bus, sun low behind the buildings`
- `thick fog on a Vietnamese street, a bus and a car about twenty metres ahead with their lights on, a man in a jacket walking on the roadside, low visibility`

**G5 — Giờ tan tầm đông đúc** — prompt của các ảnh đã giữ:

- `bumper to bumper traffic in a Vietnamese city, a city bus directly ahead in the same lane, cars on both sides, pedestrians walking along the kerb, late afternoon`
- `busy street in Ho Chi Minh City during evening rush hour, bus stopped at the kerb, dense car traffic, pedestrians waiting to cross`
- `crowded Vietnamese city street at rush hour, buses and cars queued ahead, many pedestrians on the roadside, late afternoon`
- `rush hour in Hanoi, a bus stopped at the kerb on the right, cars queued ahead, two pedestrians crossing in front of the car, street level view`
- `traffic jam in Hanoi at rush hour, a city bus on the left, cars stopped ahead, people crossing between vehicles, hazy evening light`

## Số ảnh

| | Số ảnh |
|---|---:|
| Sinh ra (2 lượt) | **64** |
| Giữ lại | **25** |
| Loại | **39** |

Giữ đúng **5 ảnh cho mỗi nhóm G1–G5**. 39 ảnh bị loại vẫn giữ lại trong `work/gen_raw/` (lưu dạng JPEG cho nhẹ) để đối chiếu; 25 ảnh được giữ nằm ở `ai_images/` dạng PNG gốc.

Lý do loại, đếm theo từng nhóm lý do:

| Lý do loại | Số ảnh | File |
|---|---:|---|
| Không có vật nào thuộc 3 lớp — đường trống hoặc chỉ còn vệt đèn | 15 | g1_02, g1_05, g2_01, g2_05, g2_07, g4_02, g4_04, g4_05, g4_06, g4_07, g4_08, g4_11, g4_13, g5_07, g5_08 |
| Sai góc nhìn hoặc khung hình hỏng — nhìn từ trên cao, cận cảnh chân người / nắp capô, ảnh bị ghép đôi | 7 | g1_07, g2_10, g2_11, g3_02, g4_14, g5_01, g5_06 |
| Xe nhoè thành vệt, không tách được từng vật | 2 | g2_02, g5_04 |
| Ảnh dùng được nhưng nhóm đã đủ 5 ảnh | 15 | g1_01, g1_03, g1_04, g1_06, g1_08, g1_11, g1_14, g1_16, g2_08, g3_05, g3_06, g4_09, g4_15, g5_09, g5_11 |

## Nhãn

File nhãn: [`ai_images/boxes.xml`](../ai_images/boxes.xml) — **111 box** trên 25 ảnh: `person` 37, `car` 54, `bus` 20. Trong đó 44 box bật `occluded` và 21 box chạm biên ảnh (`truncated=true`). Không ảnh nào bị bỏ trắng.

Quy ước tôi áp dụng khi gán, ghi ra đây để người chấm đối chiếu được:

- Box bám **phần nhìn thấy**, mỗi vật một box; vật bị che thì box dừng ở mép vật che và bật `occluded`.
- Người cầm ô: box chỉ bao **người**, không bao cái ô.
- Người đang lái xe hai bánh tính là `person`; bản thân xe máy, xe đạp, xe lam ba bánh thì **không** gán.
- Xe van chở khách cỡ nhỏ xếp vào `car`; xe khách thân dài, xe buýt hai tầng xếp vào `bus`.
- Bỏ vật có cạnh nhỏ hơn khoảng 20 px, **trừ** người đứng nghiêng: người vẫn giữ nếu cao từ ~45 px trở lên dù chỉ rộng 12–18 px (box nhỏ nhất trong lô là 12×48 px ở `g1_09`).
- Những đốm sáng nhoè trong ảnh mưa đêm (`g2_04`, `g2_06`, `g2_12`) mà không phân biệt được là ô tô hay xe tải thì tôi bỏ qua, không đoán bừa — đây là chỗ nhãn của lô AI yếu nhất.

Ảnh đã vẽ box để tự kiểm nằm ở `work/check/` (JPEG, phóng 2×). Lệnh dựng lại nhãn và ảnh kiểm tra:

```bash
.venv/bin/python work/make_boxes_xml.py
```

| Ảnh | Seed | Box | person | car | bus |
|---|---:|---:|---:|---:|---:|
| g1_09.png | 174011 | 3 | 2 | 0 | 1 |
| g1_10.png | 174022 | 5 | 1 | 3 | 1 |
| g1_12.png | 174044 | 4 | 1 | 2 | 1 |
| g1_13.png | 174055 | 3 | 1 | 1 | 1 |
| g1_15.png | 174077 | 5 | 2 | 2 | 1 |
| g2_03.png | 172977 | 3 | 1 | 1 | 1 |
| g2_04.png | 172984 | 4 | 1 | 2 | 1 |
| g2_06.png | 172998 | 3 | 1 | 2 | 0 |
| g2_09.png | 174231 | 4 | 2 | 1 | 1 |
| g2_12.png | 174264 | 4 | 1 | 3 | 0 |
| g3_01.png | 173019 | 3 | 3 | 0 | 0 |
| g3_03.png | 173033 | 5 | 4 | 1 | 0 |
| g3_04.png | 173040 | 2 | 2 | 0 | 0 |
| g3_07.png | 173061 | 7 | 7 | 0 | 0 |
| g3_08.png | 173068 | 7 | 1 | 6 | 0 |
| g4_01.png | 173075 | 1 | 0 | 1 | 0 |
| g4_03.png | 173089 | 1 | 0 | 1 | 0 |
| g4_10.png | 174110 | 5 | 3 | 0 | 2 |
| g4_12.png | 174132 | 3 | 0 | 2 | 1 |
| g4_16.png | 174176 | 4 | 1 | 3 | 0 |
| g5_02.png | 173138 | 10 | 1 | 9 | 0 |
| g5_03.png | 173145 | 6 | 0 | 6 | 0 |
| g5_05.png | 173159 | 7 | 0 | 4 | 3 |
| g5_10.png | 174198 | 8 | 0 | 4 | 4 |
| g5_12.png | 174220 | 4 | 2 | 0 | 2 |

## Lỗi thường gặp ở ảnh AI

1. **Bỏ qua quan hệ không gian trong prompt.** Yêu cầu "đứa trẻ bước ra *từ sau* xe buýt đang đỗ" gần như không bao giờ ra đúng: lượt 1 có 8 ảnh G1 thì không ảnh nào có cả xe buýt lẫn trẻ em trong cùng khung. Phải đổi cách viết thành hai mệnh đề rời ("a bus stopped at the kerb on the right, a child walking onto the road in front of the bus") ở lượt 2 mới ra được `g1_12`, `g1_13`, `g1_15`. Model dựng được *vật*, không dựng được *quan hệ*.
2. **Đường trống.** 15/39 ảnh bị loại là vì không có vật nào thuộc 3 lớp — nhất là nhóm sương mù: prompt tả sương quá mạnh thì model vẽ sương và bỏ luôn xe. Thêm `empty road` vào negative prompt có đỡ nhưng không hết.
3. **Góc nhìn trôi khỏi dashcam.** Dù prompt mở đầu bằng "photo taken from a car dashcam, forward facing view", vẫn có ảnh chụp từ trên cao (`g5_01`, `g5_06`), cận cảnh nắp capô (`g2_11`), chỉ thấy chân người (`g2_10`, `g4_14`), và một ảnh bị ghép thành hai nửa có viền đỏ (`g3_02`).
4. **Chi tiết nhỏ hỏng.** Biển số luôn là ký tự vô nghĩa; chữ trên thân xe buýt và biển hiệu là chữ giả; bánh xe ở vài ảnh méo. Những lỗi này không ảnh hưởng tới box `person/car/bus` nên tôi vẫn giữ ảnh.
5. **Người ở xa bị mất chi tiết.** Người cách xa khoảng 20 m trở lên thường chỉ còn một vệt màu không rõ đầu/chân, nên không gán được — đó là lý do số box `person` tập trung ở các ảnh G3 và G5 (người gần).
6. **Bối cảnh không chắc là Việt Nam.** Prompt ghi "Vietnamese street" nhưng nhiều ảnh ra xe buýt hai tầng kiểu Anh hoặc phố kiểu Nam Á (`g1_14`, `g1_15`, `g5_10`). Giữ vì vẫn đúng lớp và đúng góc nhìn, nhưng nếu cần đúng bối cảnh Việt Nam thì phải fine-tune hoặc dùng ControlNet, prompt không đủ.

## So với ảnh CARLA

**Ảnh AI hơn ở đâu**

- Đa dạng hơn hẳn. 25 ảnh AI có 20 xe buýt với đủ kiểu dáng, màu, góc nhìn (chính diện, chếch, cắt mép) — trong khi 30 ảnh CARLA chỉ có đúng một mẫu xe buýt, luôn nhìn ngang, tỉ lệ box rộng/cao gói gọn trong 2,02–2,54. Người trong ảnh AI có trẻ em, người mặc áo mưa, người đội nón, người ngồi xe máy; ảnh CARLA thì 30/32 nhãn người là cùng một nhân vật mặc đồ kaki.
- Mật độ giao thông thật. 54 box `car` trên 25 ảnh AI, so với 14 box `car` trên 30 ảnh CARLA mà 8 trong số đó là vệt dưới 20 px. Nhóm G5 cho cảnh tắc đường nhiều lớp che nhau — đúng thứ lô CARLA không có.
- Thời tiết nhìn ra được. Mưa đêm trong G2 có phản chiếu, loá đèn pha, hạt mưa; sương trong G4 làm vật xa mờ dần theo khoảng cách. Lô CARLA khai `rain=42` nhưng nhiều frame mặt đường khô hẳn.
- Rẻ và gọn: sinh 64 ảnh chỉ cần một GPU laptop 8 GB và hai lần chạy script, không phải dựng cảnh hay chạy simulator.

**Ảnh AI kém ở đâu**

- **Không có nhãn sẵn.** Đây là khác biệt lớn nhất. CARLA cho sẵn instance mask, semantic mask, visibility, bbox chính xác tới từng pixel — tôi kiểm 76 đối tượng, không cái nào lệch 1 px. Ảnh AI phải gán tay, box chỉ chính xác ở mức mắt người ước lượng, và những đốm nhoè trong ảnh mưa đêm thì không ai gán chắc chắn được.
- **Không kiểm soát được kịch bản.** Muốn "xe buýt cách 10–12 m, người bước ra từ phía sau" thì CARLA đặt đúng từng mét, còn SD phải sinh 16 ảnh mới được 3 ảnh gần đúng. Không có seed nào cho ra được "người bị xe buýt che 50%" — ca quan trọng nhất của bài.
- **Không tái lập được chuỗi.** CARLA cho nhiều frame liên tiếp cùng một cảnh; ảnh AI mỗi seed là một thế giới khác, không dùng để huấn luyện tracking hay kiểm tra tính nhất quán theo thời gian.
- **Không có dữ liệu đi kèm.** Không depth, không LiDAR, không toạ độ 3D, không thông số camera — nên chỉ dùng được cho detector 2D.
- **Sai vật lý và sai bối cảnh.** Biển số là ký tự giả, bóng đổ đôi khi không khớp hướng sáng, xe buýt hai tầng kiểu Anh xuất hiện trên "phố Việt Nam". Với dữ liệu huấn luyện thì các lỗi này tạo nhiễu thống kê mà mình không đo được.

**Kết luận dùng hai nguồn thế nào**

Hai nguồn bù nhau đúng chỗ yếu của nhau: CARLA mạnh ở nhãn chính xác và kịch bản điều khiển được nhưng nghèo về ngoại hình và thời tiết; ảnh AI mạnh về ngoại hình, mật độ và thời tiết nhưng nhãn phải tự làm và không điều khiển được. Cách dùng hợp lý là lấy CARLA làm phần dữ liệu có nhãn đáng tin (và sửa lại kịch bản theo đề xuất ở [`carla_review.md`](carla_review.md)), còn ảnh AI dùng để bổ sung đa dạng ngoại hình — với điều kiện có người soát nhãn, vì nhãn tự gán trên ảnh mờ là nguồn sai lớn nhất của phần này.
