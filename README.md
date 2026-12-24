# MiOS TFT 原生主题

这里收录 [SilenceXSJ](https://github.com/SilenceXSJ) 为 [MiOS TFT](https://github.com/ampm801031-ux/ninebot-tft-miui-firmware) 制作的外置主题。每个主题在 `themes/` 下独立维护。目前发布一款 **EVA 五档座舱**，五个行驶场景共用一个安装包。

[P8 预览版下载](https://github.com/SilenceXSJ/MiOS-NTM-Themes/releases/tag/v0.1.0-preview.8) · [5 寸安装包](themes/xsj_eva_sync/xsj_eva_sync.ntm) · [交互模拟](docs/验收.md#交互模拟) · [五档对照](themes/xsj_eva_sync/report/compare_swift_ntm.png) · [免责声明](#免责声明)

> **预览版**　仅面向 5 寸、854 × 480 的 MiOS v1.6.4 仪表。已完成 SDK 格式校验、预算检查和离线对拍。真实固件 QEMU 与实车尚未验证，暂不声明具体车型兼容性。

![从 NTM 安装包直接离线渲染的五档座舱，按 E、D、S、X1、X2 排列](previews/eva-five-gears.png)

**X1 发波**　切档完成后，当前输出功率须持续达到车辆上报峰值的 **75%**。连续达标 0.25 秒后开始蓄力，沿用原版抬头、张嘴动作，达标共 2.61 秒时发波并带动整屏。低于门槛立即闭嘴、停波。持续高功率只触发一次，回落到峰值的 50% 或以下满 0.5 秒后可再次触发。[模拟方法](docs/验收.md#复查-x1-动态功率) · [原版镜头与安装包实测](themes/xsj_eva_sync/report/x1_power.txt)

**驻车和开机**　P 和模拟开机沿用当前驾驶档的画面。X2 巡航与驻车时机体不再上下移动，切入时保留短促震动。[分档验证](themes/xsj_eva_sync/report/parking.txt)

**线条修订**　五档的机械直边采用原生抗锯齿指令。波线共用中心线，保留原型的 X1 斜顶尖柱和原有切档时序。[线条检查](themes/xsj_eva_sync/report/lines.txt) · [布局回归](themes/xsj_eva_sync/report/line_scope.txt)

**P5 体积优化**　比 P4 减少 31,112 B。五份角色原图、动作和换档时序保持不变。SDK 对两个版本的安装包逐帧比较，1,650 帧的像素与状态均一致。[对比记录](themes/xsj_eva_sync/report/portrait_frames.txt) · [完整循环负载](themes/xsj_eva_sync/report/kit_load.txt)

**换档**　按原版 Swift 重做了五种全屏过渡，持续 1.18 秒。安装包按实时输入绘制，支持在[本机模拟器](docs/验收.md#交互模拟)里重播、暂停和拖动换档进度。[Swift 与安装包同一时刻的画面](themes/xsj_eva_sync/report/compare_shifts.png)只包含这两个来源。

**档位映射**　仪表上报 A 或 E 时，座舱和菜单均显示 E。两种输入互相切换时，液面、角色和仪表连续运行。D、S、X1、X2 维持各自的档位与转场。主题只负责显示，不更改车辆的实际档位。

[波形原图](themes/xsj_eva_sync/report/compare_waves.png) · [电量条对照](themes/xsj_eva_sync/report/compare_e_battery.png) · [20 种换档与 A 输入验证](themes/xsj_eva_sync/report/shifts.txt) · [SDK 九场景](themes/xsj_eva_sync/report/sdk_preview.png) · [六项菜单](themes/xsj_eva_sync/report/sdk_modals.png)

## EVA 五档座舱

原版 [EVA 1.0.4](https://github.com/SilenceXSJ/NinebotDash-Theme-EVA/tree/fd87a6c522dff5e5198a17d4e27d2926ce8b3dc4/themes/eva) 的左侧速度表、中央角色、右下电量和底栏沿用原绘制逻辑。安装后由仪表根据车辆上报的档位和数据绘制，不需要手机持续投屏。X1 与 X2 属于这个主题，车辆需要提供相应的档位信号才会切入。

| 档位 | 画面 |
| --- | --- |
| E | 绫波零、LCL 培养舱、液流纹与双向液柱 |
| D | 明日香、蜂窝雷达与同步频谱 |
| S | 碇真嗣、肩部机架、斜向推进纹与双轨平显 |
| X1 | 初号机、桁架和翼刃、落地裂隙、抬头张颚与气浪 |
| X2 | 兽化贰号机、拘束齿与爪痕、交叉斩与刀锋高光 |

驻车 P、坡驻 H 和暂时缺失的档位信号沿用最近一次有效驾驶档的画面。状态文字独立显示。冷启动没有档位记录时先显示 E。开机充电时保留六项菜单，待机充电使用全屏画面。倒车提示消失后，R 跟随独立倒车状态。

## 免责声明

EVA 五档座舱是 **SilenceXSJ 独立制作的非官方同人主题**，与九号、MiOS 固件作者、NinebotDash 原作者及《新世纪福音战士》相关权利人没有官方合作或背书关系。角色、名称、商标和标识归各自权利人所有。代码许可不授予这些素材的使用权。如有权利问题，请通过[本仓库的 Issues](https://github.com/SilenceXSJ/MiOS-NTM-Themes/issues)联系维护者。

本预览版按现状提供，仅做过离线模拟，尚未在真实固件和车辆上验证。无法保证特定车型、仪表或固件版本的兼容性，也无法保证显示数据始终准确、及时。请自行评估安装和使用风险，停车后再操作。若车速、档位、电量或告警显示异常，请停止使用并切回内置主题。

## 取用安装包

安装只需一个 **[xsj_eva_sync.ntm](themes/xsj_eva_sync/xsj_eva_sync.ntm)**。当前包大小 **992,632 B**，占 1 MiB 的 **94.66%**。扣除 8 KiB 预留后，还有 47,752 B 可用。角色图集占 69.42%，完整数据见[包内各项占用](docs/移植记录.md#安装包体积)。下方为当前文件的 SHA-256。

```text
fcd49f747d9bb18df7132fe338a11baff47771eb9722f9ee66c815ed23877847  xsj_eva_sync.ntm
```

固件作者在 [v1.6.5 的更新说明](https://github.com/ampm801031-ux/ninebot-tft-miui-firmware/blob/f1f5bd606747619d1637fc7205bb9999b97e4c65/README.md#L34-L38)中保留了旧版主题入口。当前版本沿用原有设置菜单，尚未做 v1.6.5 实机验证。

仅适用于已经运行兼容 MiOS 的仪表。请先参阅[固件作者的版本说明与导入流程](https://github.com/ampm801031-ux/ninebot-tft-miui-firmware/tree/c9ec3346a26502c3ff3f1348e19da5ac6b9f4201#readme)，确认版本与 `/data` 实际可用空间。停车状态下在 `miosflasher` 卡片 4「外部主题管理与无线上传」选择「选择本地 `.ntm` 主题包」。需要回退时使用「切回内置默认主题」。此仓库不提供整机固件。

## 移植与验收

- [移植记录](docs/移植记录.md)列出原版 Swift 函数、几何尺寸、档位映射和简化项。五份角色矢量母稿按实际显示区域渲染。X1 直接画最终裂痕，保留头部与下颚动作。
- [验收与复现](docs/验收.md)列出 SDK 校验、换档验证、原版对照和待验证项目。模拟结果不能代替真车表现。
- [主题定义卡](themes/xsj_eva_sync/主题定义卡.md) · [特效实现单](themes/xsj_eva_sync/特效实现单-五档座舱.md) · [预算](themes/xsj_eva_sync/report/budget.txt) · [角色校验](themes/xsj_eva_sync/report/artwork.txt) · [社区分享草稿](docs/投稿草稿.md)

## 本地构建

使用 Python 3.13。SDK 作为子模块固定到[作者工具仓库的 29bcbb3](https://github.com/shaun071212-cell/MiOS-NTM-Theme-Design/tree/29bcbb34756eaeb06853c14eeacfa841370e083f)。以下命令在 macOS 上验证过。

```sh
git clone --recurse-submodules https://github.com/SilenceXSJ/MiOS-NTM-Themes.git
cd MiOS-NTM-Themes
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python themes/xsj_eva_sync/build_xsj_eva_sync.py
python sdk/tools/ntm_sdk.py validate themes/xsj_eva_sync/xsj_eva_sync.ntm
```

验证安装包时运行 `python scripts/simulate.py --open`，作者 SDK 直接读取仓库中的 `.ntm`。本地可调档位、电量、速度、当前功率和峰值功率，支持暂停、单帧、换档回放、进度定位、充电和菜单。安装 `requirements-dev.txt` 后可在同一帧切换作者 SDK 原始绘制与 Skia 矢量模拟。详见[模拟说明](docs/验收.md#交互模拟)。

已克隆的仓库可执行 `git submodule update --init sdk`。打开 [主题目录](themes/xsj_eva_sync) 中的 `index.html` 即可离线审阅。发布包固定为 V1 / C1，网页内的其他方案仅供评审。

## 署名与许可

**非官方衍生版本，已于 2026-12-24 修改。** [SilenceXSJ](https://github.com/SilenceXSJ) 将本人 [NinebotDash EVA 六档主题](https://github.com/SilenceXSJ/NinebotDash-Theme-EVA/tree/fd87a6c522dff5e5198a17d4e27d2926ce8b3dc4) 移植到 MiOS。原仪表框架 [NinebotDash](https://github.com/zyfzsi/NinebotDash) 由 Fancy（zyfzsi）开发。本项目独立维护，未获原项目、厂商或权利人背书。

原创代码按 GPL-3.0-only 分发，保留 [LICENSE](LICENSE) 与 [NOTICE](NOTICE) 第 7 条附加条款。字体子集源自 Inter 和 Noto Sans SC，见 [Inter OFL](themes/xsj_eva_sync/fonts/inter-OFL.txt) 与 [Noto Sans SC OFL](themes/xsj_eva_sync/fonts/notosanssc-OFL.txt)。EVA 为非官方同人作品，《新世纪福音战士》相关角色、商标与标识归各自权利人所有，代码许可不转授第三方权利。
