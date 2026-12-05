# 峡谷高清样张 2 号报告 —— 斜俯视可行性验证（铁锄战士）

日期：2026-11-25 晚间轮 ｜ 状态：**验证完成，结论＝生成路线可行；未部署、未动线上、未动游戏树任何文件**（产物全在 `~/workspace/games/hd-heroes/sample2/` 与 `sample2_angle_test.png`）
全程原始记录：`sample2/ANGLE_TEST_LOG.md`（判定口径、基线、每轮提示词与实测都在里面）。

## 结论

第一格的视角偏差（规格 60° 斜俯视、生成成正面/侧面）**可解**，但要分两段走：

1. **静态 idle：纯文本强视角约束一次到位。** 第 1 轮纯文本生成的 idle 即为真斜俯视（笠顶面完整可见、脸隐于笠檐、肩背展开、躯干腿足纵向压缩）。
2. **动态姿势（walk 起）：必须用「合格 idle 做画布」的编辑锚定。** 纯文本打 walk 两帧全部掉进「上俯下正」混合视角（笠/肩背是俯视、腿按正面全长绘制，D≈1.9）；改以 idle 原图为画布、编辑指令只换姿势并明写锁视角/锁比例/不许拉长腿之后，两帧 walk 一次全过。

## 判定法（先写死再看图，可复现）

脚本 `sample2/measure_angle.py`（品红键控→轮廓/色域测量）。合格线冻结前先量了第一格 5 张正面/侧面帧作基线。主判据三条（v2，单帧全过才算合格）：

- **D 纵向压缩**＝人物包围盒高/宽 ≤ 1.45（基线 1.67–1.95；合格帧实测 1.03–1.07）
- **B 笠顶面填充**＝斗笠色域像素/其包围盒面积 ≥ 0.55（基线 0.33–0.44；合格帧 0.66–0.67）
- **E 笠盘横贯比**＝斗笠色域宽/人物包围盒宽 ≥ 0.70（基线 0.42–0.48；合格帧 0.93–0.94）

口径修订留痕（详见日志）：v1 的肤色占比 C 经分带诊断证明测的是笠面/木柄/草鞋的暖棕色而非脸，**已废止**；T25 分离度不足降为佐证。回判验证：5 张基线帧按 v2 全部不合格、3 张合格帧全部合格，无一临界擦边。

三帧实测：idle D1.032/B0.657/E0.929；walk A D1.070/B0.668/E0.941；walk B D1.054/B0.659/E0.927。后处理（同第一格品红键控管线）：品红残留 0、三帧统一缩放系数、256 帧落盘 `sample2/frames/`，总览图 `sample2_angle_test.png`。

## 量产可直接复用的成功配方（全文留档）

**第一段·idle 生成提示词**（纯文本，单人、品红底 #FF00FF）：
> One single full-body game character sprite, high-detail painterly digital painting: a Chinese tea-country farmer warrior standing idle, a large iron hoe resting on his shoulder, wearing a wide conical bamboo straw hat, a deep teal-blue rolled-sleeve shirt, a green tea-leaf patterned sash across his chest, brown trousers and straw sandals. CAMERA ANGLE IS THE PRIORITY: a steep top-down oblique view, camera high above the character looking down at a 60-degree angle, exactly like a hero in a top-down MOBA game seen from above. We look down onto the TOP surface of his bamboo hat, so the hat appears as a large wide ellipse; his shoulders and upper back are visible below the hat; his face is mostly hidden in shadow under the hat brim; his torso and legs are strongly foreshortened vertically, legs look short, both feet visible near the bottom of the figure pointing down-frame. Single character centered, standing on nothing, solid pure magenta background (#FF00FF), no ground, no floor, no shadow, no text, no other objects.

（换英雄时只替换人物描述段，视角段与背景段逐字保留。）

**第二段·姿势编辑指令**（以该英雄合格 idle 原图为画布/输入图，逐姿势一改）：
> Keep this exact character, this exact steep top-down camera angle and this exact compact foreshortened proportion (the whole figure stays roughly as tall as it is wide, just like this image). Change only the pose into a walking stride: one leg stepping slightly forward and down-frame, the other trailing, knees bent, both feet staying close under the body with SHORT foreshortened legs — do not lengthen the legs, do not switch to a front view, the hat must remain a big ellipse seen from above with its top surface visible, face still hidden under the brim. Same magenta background, same painting style.

（walk 反向帧把 "one leg" 换成 "the OTHER leg"；其余动作把斜体姿势句换成对应动作描述，锁定句逐字保留。每帧生成后必须跑 measure_angle.py 按 v2 复判，不过判不入集。）

## 边界与未验（如实标注）

- 本格只验 idle＋walk；attack/hit/death/cast 动态幅度更大，锚定编辑对它们是否同样成立**未验**，量产轮须逐动作复判。
- B/E 两条是斗笠专属指标；其余 5 名英雄若无宽笠，须以 D 为主判据、另定头顶可见指标，不在本格结论覆盖内。
- 68px 显示尺寸下步态帧间差异（两足位置）可辨但幅度小，动画播放流畅度与真机观感仍归用户/量产轮页面实跑，本格证明不了。
- 视角的绝对角度（是否恰为几何 60°）无量角实测：判定锚的是「与正面/侧面基线明确分离＋笠顶面完整可见」的规格实质（能看到头顶/笠顶面、肩背、俯视缩短比例），三项均有数值留痕。

## 下一步（供主代理排期）

样张报用户时把 `sample2_angle_test.png` 与第一格总览一并呈上：画风＋视角两关都过后，铁锄战士按本配方补齐其余动作帧（逐帧复判）即成第一名俯视全套，再逐个推进其余 5 名英雄。
