# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

> Khoảng cách trong báo cáo là **ước lượng** từ chiều rộng box: với ảnh 960 px và FOV ngang 90° thì tiêu cự f ≈ 480 px, nên `d ≈ f × L / w`. Tôi lấy chiều dài xe Mitsubishi Fuso Rosa trong CARLA là L ≈ 8 m và chiều cao người L ≈ 1,75 m. Con số có sai số nhưng đủ để thấy cả lô đều gần hơn mức 10–12 m của kịch bản.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, đèn đường hắt yếu, mặt đường chỉ loang sáng mờ dưới gầm xe: không thấy hạt mưa, không vũng nước, không vệt nước trên kính — nhìn như đường vừa ẩm chứ chưa phải mưa 42. Xe buýt CARLA nằm ngang chắn trọn phần đường bên kia, box rộng 579/960 px nên ước lượng chỉ cách camera **~6,6 m** (lấy f≈480 px ở FOV 90°, xe Rosa dài ~8 m), gần hơn mức 10–12 m mà S-01 yêu cầu. Người đi bộ mặc đồ kaki đã bước qua hết thân xe, đứng trọn trong lòng đường, không bị che chút nào. Khung hình không có một xe con nào dù S-01 ghi "một xe con phía trước"; nền là chung cư gạch đỏ bên trái, nhà xám bên phải.
- Nhận xét nhãn: Box khớp đúng từng pixel với mask — tôi so `bbox_xywh` với bounding box tính lại từ `instance/`, lệch 0 px cho cả hai vật: bus [224,73,579,242], person [528,208,42,128]. Mask người cắt đúng phần thân xe phía sau nên bus còn vis=0,986. 14 đối tượng còn lại của frame có `bbox_xywh=null`, vis=0 nên không sinh nhãn rác. Không có pixel lớp `person/car/bus` nào nằm ngoài danh sách nhãn, tức không sót vật nào đang nhìn thấy.
- Cần cải thiện kịch bản: Lùi xe buýt ra đúng 10–12 m (hoặc đặt camera lùi lại) để người không chiếm 24% chiều cao ảnh; nâng `precipitation` lên 70 và `precipitation_deposits` lên 60 để mặt đường có vũng và phản chiếu; bắt buộc spawn 1 xe con cách 15–20 m phía trước như kịch bản đã ghi.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Cửa hầm có tường đá bên phải, đèn đường phía trên. Đây là một trong vài frame thật sự nhìn ra "đêm mưa": mặt đường ướt bóng, phản chiếu đèn kéo dài thành vệt. Xe buýt đỗ sát lề trái, box rộng 659 px → chỉ còn **~5,8 m**, quá gần. Một cây tùng đứng ngay trước thân xe, tán phủ nửa trên nên nhìn như cây mọc xuyên qua nóc xe buýt — chỗ trông kém thật nhất của ảnh này. Người đi bộ đứng ngay mũi xe, sát bánh trước, toàn thân lộ.
- Nhận xét nhãn: Mask bus loại đúng phần bị tán cây che (vis=0,938) nhưng box [96,52,659,271] vẫn trùm cả vùng cây, nên box rộng hơn phần nhìn thấy đáng kể. Nếu quy ước nhãn là "bao phần nhìn thấy" thì đây là ca phải gắn cờ `occluded`, không nên để detector học box kín. Box người [620,207,48,145] sát viền, mask tách sạch khỏi nền xe trắng.
- Cần cải thiện kịch bản: Chặn spawn xe buýt trong bán kính 2 m quanh cây/cột để tránh vật tĩnh xuyên thân xe; giữ lại vị trí này và chụp thêm 3–4 frame vì đúng chất mặt đường ướt cần cho S-01, nhưng kéo xe buýt ra xa thêm ~5 m.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư có cột đèn tín hiệu hai bên và dãy nhà phía xa, mặt đường loang nước nhẹ, sương mỏng làm nền mờ. Xe buýt nằm ngang giữa khung (569×240 → **~6,7 m**), trong khoang thấy rõ bóng hành khách ngồi. Người đi bộ đang bước qua giữa thân xe, chân chạm vạch đứt trắng. Frame này khai báo 7 actor nhưng không xe nào lọt vào khung — mật độ giao thông thực tế bằng 0.
- Nhận xét nhãn: Hai nhãn, cả hai khớp mask 0 px lệch: bus [133,75,569,240] vis=0,987, person [394,210,40,120] vis=0,999. Người cao 120 px nên vẫn dư sức cho detector. Không có vật nào nhìn thấy mà thiếu nhãn; `class/` và `instance/` nhất quán, không có pixel nào gán sai lớp.
- Cần cải thiện kịch bản: Đây là ngã tư nên tận dụng: đặt 2–3 xe dừng chờ đèn đỏ ở làn đối diện và 1 xe sau xe buýt để lấy ca "xe buýt + xe con cùng khung". Hạ `sun_altitude` xuống −12° cho tối hơn đúng chất đêm.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Thân cây lớn chiếm tiền cảnh trái, đèn đường quầng sáng mạnh, nền sương. Xe buýt đỗ sát lề trái (533×230 → **~7,2 m**, xa nhất nhóm đầu). Khác với mô tả S-01, người đi bộ **không băng qua đường**: người này đứng trên vỉa hè sát cửa xe buýt, thân chìm trong vùng tối của hông xe. Bên phải có một sedan đỏ sẫm đang chạy (car #16) — một trong năm frame hiếm hoi có xe con nhìn rõ.
- Nhận xét nhãn: Vùng tối cạnh người dễ làm tưởng có hai người; tôi phóng to và đối chiếu `class/` thì chỉ có một mask person (2.560 px) — nhãn không sót ai, phần còn lại là tấm hông đen của xe. Mask người bám sát cả chân và tay dù nền tối. Box car #16 [774,227,129,39] vis=1,0 bám đúng xe. Bus vis=0,926 do cây che, box vẫn trùm cả phần cây.
- Cần cải thiện kịch bản: Người đi bộ phải được ép đi xuống lòng đường (dùng `set_destination` sang vỉa hè đối diện) chứ không đứng chờ trên lề, nếu không lô này không có ca "băng qua đường trước xe buýt" đúng nghĩa. Giữ xe sedan bên phải và nhân rộng cấu hình này.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt áp rất gần, box 713×316 → **~5,4 m**, đuôi xe bị cắt mất ở mép trái khung. Bên phải là vỉa hè gạch với chậu hoa trang trí, phía xa là chung cư. Mặt đường có vệt loang nhưng vẫn khô ở nửa dưới khung. Người đi bộ cao 156 px, đứng giữa thân xe, không bị che.
- Nhận xét nhãn: Có một nhãn rác rõ ràng: car #4 [444,295,77,5] — chỉ **5 px chiều cao**, vis=0,012, vẽ thành một vạch mảnh vắt ngang chân người đi bộ. Theo quy ước bỏ vật dưới ~20×20 px thì nhãn này phải lọc; để lại sẽ dạy detector bắt vệt sáng dưới gầm xe. Hai nhãn còn lại (bus vis=0,987, person vis=0,999) khớp mask chính xác.
- Cần cải thiện kịch bản: Lùi camera hoặc dời điểm spawn xe buýt thêm 4–5 m để không bị cắt mép; thêm một bước lọc tự động trong pipeline xuất nhãn: bỏ object có `visibility < 0,10` hoặc cạnh box < 20 px.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Dãy nhà mái đỏ bên phải, đèn đường bên trái, trời tối (lum trung bình 73). Mặt đường chỉ ẩm, có vệt phản chiếu nhạt chứ chưa thành vũng. Xe buýt ngang đường (628×255 → **~6,1 m**), người đi bộ băng ngang ngay trước thân xe, bóng đổ rất yếu nên chân như "dán" lên mặt đường. Không có xe nào khác trong 12 actor của frame.
- Nhận xét nhãn: Chỉ 2 nhãn, đều sát vật: bus [180,69,628,255] vis=0,985, person [560,208,44,138] vis=1,0. Mask người giữ được cả phần cánh tay đưa ra trước. Không có nhãn thiếu, không có box thừa trên nền.
- Cần cải thiện kịch bản: Bật `precipitation_deposits` để có vũng nước phản chiếu đèn nhà; tăng số người đi bộ lên để có ít nhất 2 người/khung; thêm xe đỗ ven đường bên phải làm vật che tầm nhìn thứ hai.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Toà nhà gạch đỏ sát bên phải, hàng cây và cột đèn tín hiệu bên trái, sương khá dày phía xa. Mặt đường ướt, có vệt phản chiếu đỏ của đèn hậu. Xe buýt ngang đường (554×228 → **~6,9 m**). Đây là frame "đông" nhất lô: ngoài người đi bộ còn một sedan xanh đậm đang đỗ sát mép trái và một xe nữa chỉ ló ra dưới gầm xe buýt.
- Nhận xét nhãn: Bốn nhãn, hai cái đáng bàn: car #12 [0,233,207,71] vis=0,935 bị cắt ở biên trái ảnh — box đúng phần nhìn thấy, giữ được nhưng nên gắn `truncated`; car #7 [428,283,82,18] vis=0,183 chỉ cao **18 px** và nằm lọt dưới gầm xe buýt, dưới ngưỡng 20 px nên nên lọc hoặc ít nhất gắn `occluded`. Bus và person khớp mask tuyệt đối.
- Cần cải thiện kịch bản: Giữ cấu hình đông vật này và nhân lên cho cả lô: hiện chỉ 5/30 ảnh có xe con nhìn rõ. Đặt thêm 1 xe sau xe buýt để tạo ca "xe buýt che xe con" thay vì chỉ che người.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Ảnh chụp trong hầm chui ốp gạch men trắng, trần có đèn tuýp: **không nhìn thấy mưa vì có mái che**, dù kịch bản là đêm mưa. Bù lại mặt đường trong hầm ướt loang, phản chiếu mạnh nhất lô. Xe buýt chắn ngang lối (606×260 → **~6,3 m**), người đi bộ đứng ở mũi xe, phía sau là cột bê tông tối.
- Nhận xét nhãn: Nhãn car #2 [240,286,38,9] vis=0,031 lại là một vệt 9 px — phải lọc. bus vis=0,986 và person vis=1,0, box cả hai bám sát mask. Mask người tách sạch khỏi nền cột tối phía sau, đây là ca khó mà nhãn làm tốt.
- Cần cải thiện kịch bản: Tách các frame trong hầm thành kịch bản riêng (S-01b "hầm chui") thay vì tính vào lô đêm mưa, vì chúng không kiểm chứng được tham số mưa. Nếu vẫn muốn giữ trong S-01 thì giới hạn tối đa 2–3 frame hầm trên 30.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Nhà ốp gạch men trắng bên phải, vòng xoay và đường vòng bên trái, trời chập tối sáng hơn trung bình lô (lum 103). Mặt đường ẩm, vài vệt phản chiếu. Xe buýt ngang đường (614×275 → **~6,3 m**), người đi bộ bước ngang giữa thân xe, cả người lộ rõ trên nền trắng của xe. Frame có 8 actor nhưng chỉ 2 vật lọt khung.
- Nhận xét nhãn: Hai nhãn, 0 px lệch so với mask: bus [107,52,614,275] vis=0,988, person [506,209,43,133] vis=1,0. Nền xe buýt trắng và người mặc đồ sáng màu nhưng mask vẫn tách đúng viền vai và chân.
- Cần cải thiện kịch bản: Cảnh này nền sáng, người sáng màu → nên nhân thêm frame với người mặc đồ tối để cân bằng độ tương phản; thêm xe máy/xe con chạy qua vòng xoay để nền bớt trống.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Khu nhà thấp và bãi cỏ hai bên, đường cong sang phải, sương dày hơn phần còn lại của lô (lum 70, nền mờ). Xe buýt chắn ngang khúc cua (604×255 → **~6,4 m**), người đi bộ đi trước bánh trước và che một phần bánh — nhưng vì người đứng trước xe nên người vẫn vis=1,0, còn bus giảm còn 0,98.
- Nhận xét nhãn: Hai nhãn khớp mask tuyệt đối: bus [122,67,604,255], person [318,210,45,129]. Đây là ví dụ tốt cho thấy `visibility` tính theo hình học chứ không theo độ dễ nhìn: người che xe thì xe mất điểm, còn người vẫn 1,0. Không có vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Bối cảnh ngoại ô này lệch khỏi "phố đêm" của S-01 — nên hoặc ghi rõ là biến thể ngoại ô, hoặc khoá vùng spawn về khu trung tâm Town03. Nếu giữ thì tăng `fog_density` lên ~30 để đúng chủ đích sương và thêm 1 xe ngược chiều ở khúc cua.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường rất rộng và gần như khô, tường gạch cùng cây lá vàng bên phải, hai cột đèn cao. Cùng với ảnh 01, đây là frame "ít mưa" nhất: không vũng, không vệt nước, chỉ hơi bóng ở xa. Xe buýt ngang đường (544×239 → **~7,1 m**), người đi bộ nhỏ nhất nhóm này (cao 115 px), đứng giữa thân xe. Frame chỉ có 3 actor — cảnh trống trơn.
- Nhận xét nhãn: Hai nhãn, khớp mask 0 px lệch: bus [157,78,544,239] vis=0,989, person [479,212,38,115] vis=1,0. Người cao 115 px vẫn trên ngưỡng giữ. Không có nhãn thừa hay thiếu.
- Cần cải thiện kịch bản: Frame kiểu này gần như không đóng góp gì cho ca hiếm: nên hoặc loại khỏi lô, hoặc tăng `number_of_vehicles` để đường rộng này có xe. Nếu giữ thì chỉnh thời tiết đúng mưa (hiện mặt đường khô, mâu thuẫn với `rain=42`).

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Dãy nhà có cửa cuốn kim loại bên phải, cột đèn bên trái, mặt đường ẩm bóng. Xe buýt áp sát (680×302 → **~5,6 m**), chiếm gần trọn nửa trên khung. Người đi bộ đứng cạnh bánh trước, nửa thân chồng lên lốp nên viền người nhoè vào vùng tối của bánh xe. Frame khai báo 36 actor mà chỉ 2 vật lọt khung.
- Nhận xét nhãn: Mask người vẫn cắt đúng viền trên nền bánh xe đen — đây là chỗ dễ sai nhất mà nhãn làm sạch. Box: bus [46,32,680,302] vis=0,978, person [242,204,52,146] vis=1,0, cả hai 0 px lệch so với mask. Không có vật nhìn thấy nào bị bỏ nhãn.
- Cần cải thiện kịch bản: Chênh lệch 36 actor khai báo / 2 vật trong khung cho thấy xe sinh ra rải khắp bản đồ chứ không quanh camera: nên đổi cách spawn sang bán kính 50 m quanh xe ego. Đồng thời lùi xe buýt ra 10–12 m.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Tường đá bên phải, nhà mái đỏ bên trái, hai đèn đường tạo quầng sáng lớn trong sương. Mặt đường ướt, phản chiếu rõ. Xe buýt ngang đường (533×216 → **~7,2 m**, xa nhất lô cùng ảnh 04), người đi bộ cao 113 px — nhỏ nhất lô. Phía sau xe buýt lấp ló một xe con.
- Nhận xét nhãn: Bốn nhãn nhưng hai cái gần như vô dụng: car #2 [256,284,80,6] vis=0,028 là vệt cao 6 px, phải lọc; car #17 [222,235,23,29] vis=0,265 chỉ 23×29 px và bị che 3/4 — vừa đủ ngưỡng 20 px nhưng nên gắn `occluded` và cân nhắc bỏ. Bus [242,94,533,216] và person [513,221,36,113] khớp mask chính xác.
- Cần cải thiện kịch bản: Frame này cho thấy cần một luật lọc rõ trong pipeline: giữ `person` khi cao ≥ 40 px, giữ `car/bus` khi cạnh ≥ 20 px **và** `visibility ≥ 0,2`. Ngoài ra kéo xe con ra khỏi gầm xe buýt để nó hiện đủ hình.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Tường gạch và cột đèn bên phải, cây bên trái, mặt đường ướt bóng rõ. Xe buýt ngang đường (615×263 → **~6,2 m**), người đi bộ băng qua trước thân xe. Bên phải có một xe thể thao đỏ đang chạy — xe con nhìn rõ nhất trong cả lô.
- Nhận xét nhãn: Box car #14 [779,227,181,59] vis=0,968 bám sát thân xe đỏ, không dư viền. Bus vis=0,987 và person [354,208,48,140] vis=1,0 cũng khớp mask 0 px lệch. Cả 3 nhãn đều dùng được để train, đây là frame chất lượng nhãn tốt nhất lô.
- Cần cải thiện kịch bản: Lấy frame này làm mẫu: cấu hình nào sinh ra được xe con ở làn phải thì nhân lên cho 10–15 frame nữa. Thêm người thứ hai đi sau xe buýt để có ca bị che.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Lại đoạn tường đá quen thuộc (trùng bối cảnh với ảnh 02, 13 và 30) — nền lặp lại rõ. Đèn đường phía trên, mặt đường ướt phản chiếu. Xe buýt ngang đường (564×230 → **~6,8 m**), người đi bộ đứng ở mũi xe bên phải, một phần thân chồng lên mũi xe.
- Nhận xét nhãn: Hai nhãn: bus [175,86,564,230] vis=0,981, person [650,211,38,122] vis=0,999, cả hai khớp mask tuyệt đối. Mask người tách đúng chỗ giao với mũi xe trắng. Không sót vật.
- Cần cải thiện kịch bản: Bốn frame cùng một đoạn tường đá là quá nhiều: nên rải điểm spawn theo danh sách waypoint cách nhau ≥ 100 m, hoặc dùng nhiều bản đồ (Town03 + Town05 + Town10HD) để nền không lặp.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Nhà đá bên trái, hàng rào cây - ghế băng - thùng rác bên phải, cây lớn phía xa. Mặt đường ẩm, vài vệt sáng. Xe buýt ngang đường (629×271 → **~6,1 m**). Đây là **1 trong 2 frame có 2 người**: người #3 băng qua trước thân xe, người #7 đứng trên vỉa hè bên phải mặc áo ba lỗ xanh — bộ trang phục duy nhất khác hẳn người chính.
- Nhận xét nhãn: Cả hai người đều vis≈1,0, box [604,207,48,145] và [759,187,53,187] bám sát mask, người thứ hai cao 187 px vì đứng gần. Bus vis=0,978. Không có nhãn rác trong frame này, cũng không sót ai — tôi kiểm tra `class/` không còn pixel `person` nào ngoài 2 mask.
- Cần cải thiện kịch bản: Đây là hướng cần nhân rộng: thêm người với trang phục và dáng khác nhau (hiện 30/32 nhãn người là cùng một bộ kaki). Đặt thêm người **đứng sau** xe buýt để tạo ca che khuất thật sự, hiện lô chưa có.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Tường gạch bên phải, công trình mờ phía xa, sương dày làm nền nhoè. Mặt đường ướt, đường kẻ vàng đôi rõ. Xe buýt ngang đường và rất gần (656×298 → **~5,9 m**), người đi bộ đứng phía đuôi xe bên trái, cao 148 px. Frame chỉ có 3 actor — ngoài xe buýt và người thì trống hoàn toàn.
- Nhận xét nhãn: Hai nhãn, khớp mask 0 px lệch: bus [139,39,656,298] vis=0,984, person [278,206,53,148] vis=1,0. Box bus chạm gần mép trên khung (y=39) nhưng chưa bị cắt. Không có vật nào thiếu nhãn.
- Cần cải thiện kịch bản: Cảnh trống + xe buýt quá gần nên frame này giá trị thấp: tăng mật độ xe thật sự quanh camera và kéo xe buýt ra 10–12 m. Nếu muốn giữ sương thì khai báo rõ `fog_density` trong kịch bản, hiện S-01 chỉ ghi sương 12 nhưng nhiều frame mờ hơn mức đó.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Hàng rào gỗ trắng và cây bên phải, vỉa hè gạch bên trái, mặt đường có mũi tên rẽ và vài vũng phản chiếu. **Xe buýt lớn nhất lô**: box 726×292 → chỉ **~5,3 m**, gần bằng một nửa khoảng cách yêu cầu. Người đi bộ cũng cao nhất lô (163 px), đang bước ngang trước thân xe.
- Nhận xét nhãn: Hai nhãn khớp mask tuyệt đối: bus [102,46,726,292] vis=0,986, person [530,205,52,163] vis=1,0. Ở cỡ này người chiếm 30% chiều cao ảnh — tốt cho ca gần nhưng lô đang thiếu hẳn người ở xa (nhỏ hơn 60 px).
- Cần cải thiện kịch bản: Đây là ca "quá gần" điển hình: nên cố định khoảng cách xe buýt bằng cách spawn theo waypoint cách ego đúng 10–12 m thay vì thả tự do. Đồng thời thêm người đi bộ ở 20–30 m để dải kích thước nhãn rộng hơn.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư có đèn đỏ ở cả hai bên, nhà gạch đỏ hai phía, mặt đường phản chiếu khá rõ. Xe buýt ngang đường (582×237 → **~6,6 m**) đang chắn lối ở ngã tư — bối cảnh nguy hiểm đúng chất S-01. Người đi bộ đứng nghiêng nên box chỉ rộng **27 px**, hẹp nhất lô. Dù là ngã tư đèn đỏ, không có xe nào dừng chờ.
- Nhận xét nhãn: Box person [501,210,27,126] rất hẹp nhưng vẫn khớp mask 0 px — nhãn không nới rộng để "cho dễ". Tỉ lệ 27×126 là ca đáng giữ để model quen với người nhìn nghiêng. Bus [215,80,582,237] vis=0,988. Không sót vật.
- Cần cải thiện kịch bản: Ngã tư có đèn tín hiệu mà đường trống là phi lý: bật Traffic Manager với ít nhất 10 xe hoạt động quanh ego, và cho 2 xe dừng chờ đèn. Thêm người đi bộ chờ sang đường trên vỉa hè.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới gầm đường trên cao, trụ bê tông tròn bên phải và dãy nhà gạch hai bên, trần cầu phản chiếu đèn. Mặt đường khá khô ở nửa dưới. Xe buýt ngang đường (594×258 → **~6,5 m**), người đi bộ đi sát trụ bê tông, phía sau là thân xe.
- Nhận xét nhãn: Hai nhãn khớp mask tuyệt đối: bus [150,63,594,258] vis=0,986, person [583,209,41,128] vis=1,0. Trụ bê tông nằm **sau** người và **trước** mũi xe nhưng không làm giảm visibility của bus đáng kể — kiểm tra lại mask thì trụ chỉ che mép phải mũi xe. Không có nhãn thừa.
- Cần cải thiện kịch bản: Gầm cầu che mất mưa giống các frame hầm: nếu muốn giữ, bổ sung tham số ghi rõ "có mái che" vào metadata để sau này lọc được. Thêm xe đỗ dưới gầm cầu để trụ + xe tạo nhiều lớp che khác nhau.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Dưới cầu cạn có kết cấu thép, nhà phía xa bên trái, mặt đường ướt bóng rõ. Xe buýt áp sát (687×271 → **~5,6 m**). Bên trái có một sedan xanh đậm bị đuôi xe buýt che một phần — ca che xe-che-xe duy nhất đáng kể trong lô.
- Nhận xét nhãn: Bốn nhãn, chất lượng lệch nhau hẳn: car #4 [49,234,129,77] vis=0,580 là nhãn tốt, box bám đúng phần xe nhìn thấy; nhưng car #2 [307,294,6,2] chỉ **6×2 px**, vis=0,001 — nhãn rác tuyệt đối, vẽ ra chỉ là một gạch cạnh chân người. Bus vis=0,985 và person [255,206,54,154] vis=1,0 đều chuẩn.
- Cần cải thiện kịch bản: Giữ bố cục có xe bị che như car #4 và nhân lên; đồng thời sửa bộ xuất nhãn để không ghi object có `visible_pixels < 400`. Kéo xe buýt ra xa để cả xe buýt lẫn xe con cùng nằm gọn trong khung.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Trong hầm chui ốp gạch men, đèn tuýp trên trần, **trụ bê tông lớn chiếm nguyên nửa trái khung** và che mất đuôi xe buýt. Không có mưa nhìn thấy vì có mái che; mặt đường ướt loang. Xe buýt ngang lối (552×249 → **~7,0 m**), người đi bộ ở mũi xe.
- Nhận xét nhãn: Đây là ca che khuất thật: bus vis giảm còn **0,862**, mask dừng đúng ở mép trụ, nhưng box [230,74,552,249] vẫn trùm cả phần bị trụ che. Với quy ước "box bao phần nhìn thấy" thì box này rộng hơn thực tế — cần cờ `occluded`. Person [574,208,44,137] vis=1,0, khớp mask.
- Cần cải thiện kịch bản: Lô đang thiếu ca che khuất ở mức trung bình (30–70%): nên chủ động đặt vật che (trụ, xe tải đỗ) ở nhiều khoảng cách để có dải visibility liên tục, thay vì chỉ 0,98 hoặc 0,66 như hiện nay.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Frame **sáng nhất lô** (lum 114) nhờ đèn vàng dưới gầm cầu cạn; ghế băng và hàng rào cây bên trái, nhà gạch đỏ với cửa kính bên phải. Mặt đường ướt, phản chiếu rõ cả hai bên. Xe buýt ngang đường (683×282 → **~5,6 m**), người đi bộ cao 153 px đang bước giữa thân xe.
- Nhận xét nhãn: Hai nhãn khớp mask 0 px: bus [159,51,683,282] vis=0,984, person [485,206,49,153] vis=1,0. Nền sáng làm viền người rõ, mask không bị loang. Không sót vật nào, dù frame chỉ khai 3 actor.
- Cần cải thiện kịch bản: Độ sáng của frame này lệch khá xa so với các frame tối (lum 31–51), tức `sun_altitude=-8°` không quyết định được độ sáng mà đèn cảnh mới quyết định. Nên khoá nhóm đèn hoặc ghi mức phơi sáng vào metadata để lô đồng nhất hơn.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bối cảnh là đường ngầm/hầm gửi xe nhiều trụ, **không phải phố đêm mưa** — lệch hẳn khỏi S-01. Ảnh tối thứ nhì lô (lum 51, 5% pixel tối nhất bằng 0). Một trụ bê tông lớn chia xe buýt thành hai mảnh rời. Người đi bộ đứng ngay cạnh trụ, gần như chìm trong bóng tối.
- Nhận xét nhãn: Đây là **ca che khuất mạnh nhất lô**: bus vis=0,660. Mask bus đúng (hai mảnh rời), nhưng box [109,59,628,274] là một hộp duy nhất trùm cả trụ — khoảng một phần ba diện tích box là trụ bê tông chứ không phải xe. Nếu quy ước là bao phần nhìn thấy thì nên tách thành 2 box hoặc gắn `occluded` + ghi rõ. Person [304,207,53,150] vis=1,0 dù mắt người rất khó thấy — cho thấy `visibility` chỉ tính hình học, không tính độ tương phản.
- Cần cải thiện kịch bản: Đưa các frame hầm ngầm ra khỏi lô S-01 hoặc đổi tên kịch bản. Thêm một trường `contrast_ok` (tính từ độ chênh sáng giữa vật và nền) để lọc những frame mà người gần như vô hình.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: **Sương mù dày nhất lô**: lum 39,6 và độ bão hoà màu chỉ 4,9 nên ảnh gần như xám hoàn toàn, nhà cửa phía xa chỉ còn bóng. Có vạch sang đường kẻ ngựa vằn ngay trước camera — bối cảnh đúng chất người băng qua đường. Xe buýt chắn ngang vạch (547×248 → **~7,0 m**), người đi bộ cao 117 px đứng trước thân xe, phía sau lấp ló một xe con.
- Nhận xét nhãn: Bốn nhãn: car #6 [664,235,57,36] vis=0,457 bị mũi xe buýt che một nửa — ca tốt, nên giữ và gắn `occluded`; car #2 [294,283,3,3] chỉ **3×3 px**, vis=0,002 — rác, phải bỏ. Bus vis=0,987, person vis=1,0, cả hai khớp mask. Dù ảnh mờ, mask vẫn bám đúng viền vì mask sinh từ hình học chứ không từ ảnh.
- Cần cải thiện kịch bản: Giữ frame này làm mẫu sương mù và chụp thêm 4–5 frame cùng mức `fog_density` để có nhóm thời tiết xấu đủ lớn. Đưa người đi bộ vào đúng vạch kẻ ngựa vằn thay vì đứng lệch, và cho xe con dừng trước vạch.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới cầu cạn kết cấu gỗ-thép, tường gạch nhiều màu bên phải, cột đèn bên trái. Mặt đường ẩm, vạch vàng đôi chạy xuống tiền cảnh. Xe buýt ngang đường (654×279 → **~5,9 m**), người đi bộ cao 146 px đi ngang giữa thân xe. Frame khai 7 actor, chỉ 3 vật lọt khung.
- Nhận xét nhãn: Nhãn car #4 [113,230,9,4] đáng chú ý: box chỉ **9×4 px** nhưng vis=1,0 — tức xe không hề bị che, chỉ là ở rất xa. Vẫn phải lọc vì dưới ngưỡng 20 px, và đây là bằng chứng không thể lọc chỉ bằng `visibility`: phải lọc bằng **cả** kích thước box. Bus và person khớp mask 0 px lệch.
- Cần cải thiện kịch bản: Bổ sung luật lọc hai điều kiện (kích thước **và** visibility) vào script xuất nhãn. Thêm xe ở khoảng 15–25 m để có xe con đủ lớn thay vì chỉ 9 px ở cuối đường.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: **Ảnh tối nhất lô** (lum 30,8): tường hầm đen chiếm gần nửa trái khung, chỉ có đèn hắt lên mặt đường ướt. Xe buýt bị tường che mất phần đuôi (492×243 → **~7,8 m**). Người đi bộ chỉ còn là một bóng đen trước thân xe, nhìn bằng mắt gần như không nhận ra là người.
- Nhận xét nhãn: Bus vis=0,797 — mask dừng đúng ở mép tường, nhưng box [342,78,492,243] vẫn tính từ phần nhìn thấy nên chấp nhận được. Điểm phải lưu ý là person [383,209,29,131] được ghi **vis=1,00** trong khi mắt người gần như không thấy: visibility ở đây là tỉ lệ pixel hình học, không phản ánh độ tương phản. Frame kiểu này nếu để nguyên sẽ dạy detector nhãn mà bản thân người gán cũng không xác nhận được.
- Cần cải thiện kịch bản: Đặt ngưỡng loại frame theo độ sáng (ví dụ bỏ nếu lum trung bình < 35 hoặc độ chênh sáng vật/nền < 10 mức xám), hoặc bật đèn pha xe ego để chiếu sáng người. Nếu muốn giữ ca tối thì phải ghi rõ đây là ca cố ý và tách nhóm riêng.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố có chung cư cao tầng bên phải và quầy hàng phía xa bên trái, mặt đường **khô** gần như hoàn toàn — lại một frame không đạt tham số mưa. Xe buýt ngang đường (670×274 → **~5,7 m**). Đây là frame thứ hai có 2 người: người #3 ở mũi xe buýt (cao 152 px, ~5,5 m) và người #29 đứng xa trên vỉa hè bên phải (cao 92 px, ~9,1 m).
- Nhận xét nhãn: Người ở xa cho dải kích thước nhãn rộng hơn: box [904,207,40,92] vẫn khớp mask 0 px và nằm sát mép phải khung (x+w=944/960) nhưng chưa bị cắt. Người gần [665,206,53,152] và bus vis=0,980 cũng chuẩn. Không sót vật nào.
- Cần cải thiện kịch bản: Nhân rộng kiểu bố trí này — có người ở hai khoảng cách khác nhau trong cùng khung. Đồng thời kiểm tra lại vì sao mặt đường khô: nhiều khả năng `precipitation_deposits` đang để 0, cần nâng lên ít nhất 50.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư rộng, cột đèn cần vươn bên phải, cây và dải phân cách bên trái, mặt đường ẩm có vệt phản chiếu. Xe buýt ngang đường (598×245 → **~6,4 m**), trong khoang thấy bóng hành khách. Người đi bộ cao 131 px đứng giữa thân xe. 12 actor khai báo, 2 vật trong khung.
- Nhận xét nhãn: Hai nhãn, khớp mask tuyệt đối: bus [227,75,598,245] vis=0,982, person [404,209,40,131] vis=1,0. Mask người tách đúng ở chỗ chồng lên vệt sơn trắng dưới chân. Không có nhãn thừa.
- Cần cải thiện kịch bản: Lặp lại nhận xét chung: ngã tư không xe. Cần bật Traffic Manager đúng nghĩa (hiện 457/533 đối tượng toàn lô có bbox null, tức sinh ra rồi nằm ngoài khung). Thêm xe máy/xe con rẽ ngang để có vật chuyển động ở nhiều hướng.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Lại đoạn tường đá quen thuộc (trùng ảnh 02, 13, 15) — nền lặp lần thứ tư. Nhà mái đỏ và cột đèn bên trái, cây tùng phía sau xe. Mặt đường ẩm, vạch trắng rõ. Xe buýt ngang đường (539×226 → **~7,1 m**), người đi bộ cao 117 px ở mũi xe bên phải.
- Nhận xét nhãn: Có nhãn rác: car #2 [295,278,81,11] vis=0,094 là vệt cao **11 px** vắt dưới gầm xe buýt, phải lọc. Bus [275,89,539,226] vis=0,985 và person [599,211,38,117] vis=1,0 khớp mask 0 px lệch.
- Cần cải thiện kịch bản: Tổng cộng 8/14 nhãn `car` trong lô là vệt dưới 20 px — cần sửa ở khâu xuất nhãn chứ không sửa thủ công từng ảnh. Về kịch bản: đổi điểm spawn để không lặp lại đoạn tường đá này nữa.

## Tổng kết cả lô

### 3 vấn đề lặp lại nhiều nhất

1. **Xe buýt luôn quá gần và luôn cùng một tư thế.** Cả 30 ảnh đều là xe buýt nhìn ngang, tỉ lệ rộng/cao của box chỉ dao động 2,02–2,54. Chiều rộng box 492–726 px trên khung 960 px, quy ra khoảng cách **~5,3–7,8 m** (f≈480 px ở FOV 90°, xe Rosa dài ~8 m), trong khi S-01 yêu cầu 10–12 m. Hệ quả: xe buýt chiếm 51–76% chiều rộng ảnh ở mọi frame, không có frame nào xe buýt ở xa hay chếch góc.
2. **Mật độ giao thông gần như bằng 0 và nhãn `car` phần lớn là rác.** 20/30 ảnh không có một nhãn `car` nào; tổng cộng chỉ 14 nhãn `car` cho cả lô, trong đó **8 nhãn có cạnh dưới 20 px** (nhỏ nhất là 3×3 px, vis=0,002) và chỉ **5 nhãn** thực sự dùng được. Trên toàn lô, 457/533 đối tượng khai báo có `bbox_xywh=null` — xe được sinh ra nhưng nằm ngoài khung, nên con số "tối đa 40 xe" trong kịch bản không có ý nghĩa thực tế.
3. **Không có ca che khuất người, và người đi bộ gần như chỉ có một kiểu.** Toàn bộ 32 nhãn `person` đều có visibility ≥ 0,999 — **không một frame nào** có người bị xe buýt che, dù S-01 ghi "ở một số frame có thêm người khuất sau xe buýt". Người chính đứng ở cùng một dải độ cao (113–163 px) và cùng một dải tung độ (y=200–221) ở cả 30 ảnh, và 30/32 nhãn là cùng một nhân vật mặc đồ kaki. Chỉ 2 ảnh (16, 28) có người thứ hai.

Hai vấn đề phụ cũng lặp lại: **mưa không nhìn thấy được** ở nhiều frame (ảnh 01, 11, 28 mặt đường khô hẳn; ảnh 08, 20, 22, 24, 27 chụp trong hầm/gầm cầu nên có mái che), và **nền cảnh lặp** — bốn ảnh (02, 13, 15, 30) dùng chung đoạn tường đá, bốn ảnh (08, 22, 24, 27) trong hầm chui, ba ảnh (20, 23, 26) dưới gầm cầu cạn.

### Tình huống còn thiếu

- Người bị xe buýt che một phần rồi ló ra (visibility 0,2–0,7) — hiện tại hoàn toàn không có.
- Trẻ em hoặc người thấp; người đẩy xe, mang vác; người ở xa 20–40 m (nhãn nhỏ hơn 60 px).
- Xe buýt ở đúng 10–12 m, và xe buýt nhìn chếch góc hoặc đang chuyển động chứ không chỉ đứng ngang.
- Xe con thật sự có mặt trong khung: xe dừng chờ đèn, xe đỗ ven đường, xe vượt qua xe buýt.
- Mưa nhìn thấy được: vũng nước, nước bắn từ bánh xe, vệt mưa trên kính, phản chiếu đèn pha.
- Hai ca tốt duy nhất hiện có cần nhân rộng: ảnh 24 (vật che chia đôi xe buýt) và ảnh 25 (sương mù dày).

### Đề xuất kịch bản cho lần chạy sau (S-02)

| Tham số | Hiện tại | Đề xuất |
|---|---|---|
| Khoảng cách xe buýt | thực tế 5,3–7,8 m | spawn theo waypoint, cố định **10–12 m**, thêm nhóm 15–20 m |
| Góc xe buýt | luôn ngang | 60% ngang, 25% chếch 30–45°, 15% đang rẽ |
| Mưa | `rain=42`, nhiều frame khô | `precipitation=70`, `precipitation_deposits=60`, `wetness=70` |
| Sương | `fog=12` | hai nhóm: 10 và 45 (giữ công thức của ảnh 25) |
| Xe | tối đa 40, 20/30 ảnh không có xe | sinh xe trong bán kính 50 m quanh ego, bắt buộc ≥ 2 xe trong khung |
| Người | 20, thực tế 1 người/khung | ≥ 3 người/khung, **ít nhất 1 người đứng sau xe buýt**, có trẻ em, đa dạng trang phục |
| Bản đồ | chỉ Town03 | Town03 + Town05 + Town10HD, waypoint cách nhau ≥ 100 m |
| Bối cảnh hầm/gầm cầu | 7/30 ảnh | tối đa 3/30, hoặc tách thành kịch bản S-01b riêng |

Về khâu xuất nhãn, cần thêm luật lọc tự động trước khi giao cho người gán:

- Bỏ object có cạnh box < 20 px **hoặc** `visible_pixels < 400` — điều kiện phải là "và/hoặc" kết hợp, vì ảnh 26 cho thấy một xe 9×4 px vẫn có `visibility=1,0`.
- Gắn cờ `occluded` khi `visibility < 0,8`, và `truncated` khi box chạm biên ảnh (ảnh 07).
- Với vật bị vật che chia thành nhiều mảnh (ảnh 24), ghi rõ box là hộp bao của toàn bộ phần nhìn thấy, không phải hộp kín từng mảnh.
- Thêm một chỉ số tương phản vật/nền để loại các frame mà người gần như vô hình (ảnh 24, 27).

### Điểm làm tốt của lô

Chất lượng hình học của nhãn rất cao: tôi so `bbox_xywh` với bounding box tính lại từ `instance/` cho toàn bộ 76 đối tượng nhìn thấy, **không có cái nào lệch dù 1 px**; `visible_pixels` cũng khớp đúng số pixel mask. Không có pixel lớp `person/car/bus` nào trong `class/` nằm ngoài danh sách nhãn, tức **không sót vật nào đang nhìn thấy**, và không có đối tượng nào bị gán nhầm lớp. Vấn đề của lô nằm ở kịch bản sinh dữ liệu và ở luật lọc, không nằm ở độ chính xác của mask.
