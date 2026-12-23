// Copyright (c) 2026 SilenceXSJ
// SPDX-License-Identifier: GPL-3.0-only
// Licensed under the GNU General Public License v3.0 with additional terms under Section 7 (see NOTICE).
// Modified 2026-12-10 for the unofficial EVA theme collection.
// Evangelion character rights remain with their respective owners.
// Generated from src/EVATheme.swift.j2 by scripts/build_themes.py.
import Foundation

// @ninebot-theme
// id: eva
// swiftCase: eva
// kotlinCase: EVA
// tier: community
// order: 1120
// name: EVA
// shortTag: 六档座舱
// subtitle: 绫波零、明日香与碇真嗣 · 初号机与贰号机接战
// description: A/E 档由绫波零驾驶零号机助力与节能巡航，D 档保留经典红服明日香的单姿态、呼吸与双眼同步眨动。S 档切入碇真嗣的运动座舱，X1 唤醒初号机，X2 进入暴走贰号机。六种目标档转场随实车档位触发，P 档暂用 D 档画面。
// author: SilenceXSJ
// authorUrl: https://github.com/SilenceXSJ
// appearance: dark
// brands: all
// screens: all
// tags: scifi, mechanical, racing
// entry: drawEVATheme
// reactive: true
// navigation: true
// mapBackdrop: true
// continuousDynamic: true
// usesGear: true

private enum AsukaStage {
    case A
    case E
    case D
    case S
    case X1
    case X2
}

private struct AsukaStagePalette {
    let kind: AsukaStage
    let code: String
    let nameplate: DashPath
    let kanjiTitle: String
    let engTag: String
    let bgKanji: [String]
    let bgNum: String
    let primary: DashColor
    let secondary: DashColor
    let danger: DashColor
    let bgGlow: DashColor
    let coreWhite: DashColor
    let powerBadge: String
    let footerStatus: String
    let compactFooterStatus: String?
    let syncBase: Double
    let portraitH: Double
    let portraitOffset: Double
    let portraitAspect: Double
}

// Both front-facing pilots frame the head at about 36% of the cockpit crop.
private let evaReiAspect = 438.0 / 740.0

private let evaA = AsukaStagePalette(
    kind: AsukaStage.A, code: "A", nameplate: evaNameplateA(), kanjiTitle: "静 音 始 動", engTag: "EVA-00",
    bgKanji: ["零", "号", "機"], bgNum: "00",
    primary: rgba(144.0, 214.0, 250.0), secondary: rgba(252.0, 159.0, 170.0), danger: rgba(255.0, 173.0, 77.0),
    bgGlow: rgba(36.0, 72.0, 113.0), coreWhite: rgba(244.0, 250.0, 255.0),
    powerBadge: "補助電源 // ASSIST", footerStatus: "REI // ASSIST", compactFooterStatus: nil,
    syncBase: 0.34, portraitH: 408.0, portraitOffset: 12.0,
    portraitAspect: evaReiAspect
)

private let evaE = AsukaStagePalette(
    kind: AsukaStage.E, code: "E", nameplate: evaNameplateE(), kanjiTitle: "節 電 巡 航", engTag: "LCL-00",
    bgKanji: ["零", "号", "機"], bgNum: "00",
    primary: rgba(93.0, 228.0, 199.0), secondary: rgba(169.0, 227.0, 255.0), danger: rgba(255.0, 141.0, 117.0),
    bgGlow: rgba(19.0, 81.0, 86.0), coreWhite: rgba(240.0, 255.0, 250.0),
    powerBadge: "省電運転 // ECO", footerStatus: "REI // ECO CRUISE", compactFooterStatus: nil,
    syncBase: 0.54, portraitH: 408.0, portraitOffset: 12.0,
    portraitAspect: evaReiAspect
)

private let evaD = AsukaStagePalette(
    kind: AsukaStage.D, code: "D", nameplate: evaNameplateD(), kanjiTitle: "戦 闘 巡 航", engTag: "EVA-02",
    bgKanji: ["弐", "号", "機"], bgNum: "02",
    primary: rgba(255.0, 134.0, 18.0), secondary: rgba(38.0, 255.0, 152.0), danger: rgba(255.0, 48.0, 56.0),
    bgGlow: rgba(158.0, 42.0, 12.0), coreWhite: rgba(255.0, 245.0, 228.0),
    powerBadge: "内部電源 // DRIVE", footerStatus: "EVA-02 // SYNC NORMAL", compactFooterStatus: "EVA-02 // SYNC",
    syncBase: 0.82, portraitH: 360.0, portraitOffset: 0.0,
    portraitAspect: 583.0 / 592.0
)

private let evaS = AsukaStagePalette(
    kind: AsukaStage.S, code: "S", nameplate: evaNameplateS(), kanjiTitle: "臨 戦 加 速", engTag: "SHINJI",
    bgKanji: ["初", "号", "機"], bgNum: "01",
    primary: rgba(87.0, 169.0, 255.0), secondary: rgba(255.0, 179.0, 70.0), danger: rgba(255.0, 83.0, 60.0),
    bgGlow: rgba(25.0, 54.0, 124.0), coreWhite: rgba(239.0, 248.0, 255.0),
    powerBadge: "戦闘出力 // SPORT", footerStatus: "EVA-01 // HIGH SYNC", compactFooterStatus: "EVA-01 // SPORT",
    syncBase: 0.94, portraitH: 408.0, portraitOffset: 16.0,
    portraitAspect: 550.0 / 880.0
)

private let evaX1 = AsukaStagePalette(
    kind: AsukaStage.X1, code: "X1", nameplate: evaNameplateX1(), kanjiTitle: "初 号 覚 醒", engTag: "EVA-01",
    bgKanji: ["初", "号", "機"], bgNum: "01",
    primary: rgba(174.0, 122.0, 255.0), secondary: rgba(171.0, 255.0, 54.0), danger: rgba(255.0, 158.0, 39.0),
    bgGlow: rgba(78.0, 39.0, 144.0), coreWhite: rgba(246.0, 240.0, 255.0),
    powerBadge: "覚醒出力 // AWAKE", footerStatus: "EVA-01 // AWAKENED", compactFooterStatus: "EVA-01 // AWAKE",
    syncBase: 1.0, portraitH: 392.0, portraitOffset: -5.0,
    portraitAspect: 646.0 / 900.0
)

private let evaX2 = AsukaStagePalette(
    kind: AsukaStage.X2, code: "X2", nameplate: evaNameplateX2(), kanjiTitle: "獣 化 暴 走", engTag: "CODE:777",
    bgKanji: ["暴", "走", "極"], bgNum: "777",
    primary: rgba(255.0, 42.0, 48.0), secondary: rgba(24.0, 255.0, 138.0), danger: rgba(255.0, 186.0, 20.0),
    bgGlow: rgba(180.0, 18.0, 16.0), coreWhite: rgba(255.0, 248.0, 232.0),
    powerBadge: "限界突破 // BEAST", footerStatus: "CODE 777 // EVA-02", compactFooterStatus: "EVA-02 // 777",
    syncBase: 1.0, portraitH: 392.0, portraitOffset: -5.0,
    portraitAspect: 670.0 / 900.0
)

private func resolveAsukaStage(_ label: String) -> AsukaStagePalette {
    switch label {
    case "A", "N", "R": return evaA
    case "E", "1": return evaE
    case "S", "3", "4": return evaS
    case "X1", "5", "6", "7", "8", "9": return evaX1
    case "X2", "10", "11", "12", "13", "14", "15": return evaX2
    // P / PARK 驻车界面暂缓，与无档位数据一样显示经典 D 档。
    default: return evaD
    }
}

private let evaBlack = rgba(4.0, 5.0, 7.0)
private let evaGreen = rgba(24.0, 255.0, 138.0)
private let evaRed = rgba(255.0, 44.0, 58.0)
private let evaAmber = rgba(255.0, 154.0, 36.0)
private let asukaX1PortalTitleEnd = 0.82

private func evaLabel(_ c: DashCanvas, _ text: String, _ x: Double, _ y: Double, _ size: Double,
                            _ color: DashColor, _ align: DashTextAlign = DashTextAlign.left) {
    c.drawText(text: text, x: x, y: y, size: size, weight: DashFontWeight.bold, color: color, align: align, monoDigits: true)
}

private func evaPolygon(_ x: Double, _ y: Double, _ radius: Double, _ n: Int, _ angle: Double) -> DashPath {
    let path = DashPath()
    for i in 0..<n {
        let a = angle + toDouble(i) * 2.0 * DASH_PI / toDouble(n)
        let px = x + radius * dCos(a)
        let py = y + radius * dSin(a)
        if i == 0 {
            path.moveTo(px, py)
        } else {
            path.lineTo(px, py)
        }
    }
    path.close()
    return path
}

private func evaStripe(_ c: DashCanvas, _ box: DashRect, _ ink: DashColor, _ pitch: Double, _ scroll: Double) {
    c.save()
    c.clipRect(rect: box)
    let path = DashPath()
    var x = box.minX - box.height - pitch + dRem(scroll, pitch)
    while x < box.maxX + pitch {
        path.moveTo(x, box.maxY)
        path.lineTo(x + box.height, box.minY)
        path.lineTo(x + box.height + pitch * 0.49, box.minY)
        path.lineTo(x + pitch * 0.49, box.maxY)
        path.close()
        x += pitch
    }
    c.fillPath(path: path, color: ink)
    c.restore()
}

// DashCanvas has no shared hypot helper. Normalize first so four Newton steps cover every screen size.
private func evaDistance(_ x: Double, _ y: Double) -> Double {
    let scale = dMax(dAbs(x), dAbs(y))
    guard scale > 0.0 else { return 0.0 }
    let ratio = dMin(dAbs(x), dAbs(y)) / scale
    let square = 1.0 + ratio * ratio
    var root = 1.0
    var iteration = 0
    while iteration < 4 {
        root = (root + square / root) * 0.5
        iteration += 1
    }
    return root * scale
}

private struct EVAFrame {
    let ctx: DashThemeContext
    let stage: ResponsiveStage
    let screen: DashRect
    let preferredPortraitX: Double
    let portraitLane: DashRect
    let heroY: Double
    let footerY: Double
    let deck: DashRect
    let pocket: DashRect
    let mapMix: Double
    let ground: EVAGroundFrame?
}

// Keep a whole portrait on the roomier side of each native overlay, including mirrored layouts.
private func evaAvoidOverlay(_ lane: DashRect, _ mask: DashRect) -> DashRect {
    if mask.maxX <= lane.minX || mask.minX >= lane.maxX || mask.maxY <= lane.minY || mask.minY >= lane.maxY {
        return lane
    }
    let left = dMax(0.0, mask.minX - lane.minX)
    let right = dMax(0.0, lane.maxX - mask.maxX)
    let above = dMax(0.0, mask.minY - lane.minY)
    let below = dMax(0.0, lane.maxY - mask.maxY)
    if dMin(lane.height, dMax(left, right)) >= dMin(lane.width, dMax(above, below)) {
        let width = dMax(left, right)
        return DashRect(x: left >= right ? lane.x : lane.maxX - width, y: lane.y, width: width, height: lane.height)
    }
    let height = dMax(above, below)
    return DashRect(x: lane.x, y: above >= below ? lane.y : lane.maxY - height, width: lane.width, height: height)
}

private func evaLayout(_ ctx: DashThemeContext, _ ground: EVAGroundFrame?) -> EVAFrame {
    let stage = resolveResponsiveStage(ctx: ctx, policy: UpperLayoutPolicy.expandHeroWhenNoNav)
    let work = stage.workRect
    let m = ctx.metrics
    let left = stage.navDockedLeft
    let footerY = work.maxY - mHy(m, 62.0)
    let panelH = footerY - work.minY
    let deckW = work.width * 0.318
    let pad = mWx(m, 24.0)
    let deckX = left ? work.minX + pad : work.maxX - pad - deckW
    let deck = DashRect(x: deckX, y: work.minY, width: deckW, height: panelH)
    let pocketW = work.width * 0.229
    let pocketX = left ? work.maxX - pad - pocketW : work.minX + pad
    var pocketTop = work.minY + panelH * 0.63
    var pocketEnd = footerY - mHy(m, 8.0)
    let preferredX = work.midX + (left ? mWx(m, 60.0) : -mWx(m, 60.0))
    let portraitMinX = left ? deck.maxX : pocketX + pocketW
    let portraitMaxX = left ? pocketX : deck.minX
    var lane = DashRect(x: portraitMinX, y: work.minY, width: portraitMaxX - portraitMinX, height: work.height)
    if let fk = ctx.screen.floatingKeepout {
        lane = evaAvoidOverlay(lane, fk)
        if ctx.screen.floatingAnchor == KeepoutAnchor.topLeft || ctx.screen.floatingAnchor == KeepoutAnchor.topRight {
            pocketTop = dMax(pocketTop, fk.maxY + mHy(m, 12.0))
        } else if ctx.screen.floatingAnchor == KeepoutAnchor.bottomRight || ctx.screen.floatingAnchor == KeepoutAnchor.bottomLeft {
            pocketTop = work.minY + mHy(m, 24.0)
            pocketEnd = dMin(pocketEnd, fk.minY - mHy(m, 12.0))
        }
    }
    for mask in ctx.screen.extraKeepouts {
        lane = evaAvoidOverlay(lane, mask)
    }
    let margin = mPx(m, 6.0)
    let nav = ctx.effectiveNav
    let mapMode = !m.isCompactScreen && !nav.simpleMode && nav.status == NavigationStatus.navigating
    let pocket = DashRect(x: pocketX, y: pocketTop, width: pocketW, height: dMin(mHy(m, 126.0), pocketEnd - pocketTop))
    return EVAFrame(ctx: ctx, stage: stage, screen: DashRect(x: 0.0, y: 0.0, width: ctx.screen.width, height: ctx.screen.height),
                          preferredPortraitX: preferredX, portraitLane: lane.insetBy(dx: margin, dy: margin),
                          heroY: work.minY + panelH * 0.508, footerY: footerY, deck: deck, pocket: pocket,
                          mapMix: mapMode ? stage.navMixEase : 0.0, ground: ground)
}

private func evaGroundPressure(_ ctx: DashThemeContext, _ previous: Double) -> Double {
    let drive = ctx.signals.hasPower ? ctx.power.outputFrac : 0.0
    let load = 0.46 * ctx.fx.speedFrac + 0.54 * drive
    if load > previous {
        return ctx.fx.didSnap ? load : reactiveExpEase(previous, load, ctx.fx.dt, 0.22)
    }
    return previous
}

public func drawEVATheme(canvas: DashCanvas, powerFX: PowerFXState, reactiveFX: ReactiveThemeState, s: TelemetrySnapshot) {
    let wasX1 = reactiveFX.activeThemeKey == "eva" && resolveAsukaStage(reactiveFX.activeGearLabel).kind == AsukaStage.X1
    let lastStamp = reactiveFX.lastStamp
    // Keep the X1 clock and peak ground pressure in two writable per-renderer channels.
    // Read them before beginReactiveThemeFrame advances the host's animation state.
    let previousPhase = reactiveFX.ambientPhase
    let previousPressure = reactiveFX.warpSurge
    let ctx = beginReactiveThemeFrame(themeKey: "eva", canvas: canvas, state: reactiveFX, powerFX: powerFX, s: s)
    let previous = resolveAsukaStage(ctx.fx.previousGearLabel)
    let active = strLen(ctx.fx.activeGearLabel) > 0 ? ctx.fx.activeGearLabel : ctx.effectiveGear.label
    let current = ctx.signals.hasVehicleGear ? resolveAsukaStage(active) : evaD
    let duration = 1.18 // Match the full-screen gear change in GearShiftTheme.
    let changing = ctx.signals.hasVehicleGear && !ctx.fx.didSnap && ctx.fx.gearShiftElapsedSec < duration && previous.kind != current.kind
    var ground: EVAGroundFrame? = nil
    if current.kind == AsukaStage.X1 || (changing && previous.kind == AsukaStage.X1) {
        let entering = current.kind == AsukaStage.X1 && (!wasX1 || previousPhase == 0.0 || ctx.now < lastStamp)
        let entranceDelay = duration * asukaX1PortalTitleEnd
        let timeline = entranceDelay + 2.0 * asukaX1BreathPeriod
        var age = previousPhase * timeline - entranceDelay + dMax(0.0, ctx.now - lastStamp)
        var pressure = previousPressure
        if entering {
            age = changing ? -dMax(0.0, entranceDelay - ctx.fx.gearShiftElapsedSec) : 0.0
            pressure = 0.0
        }
        // After the floor settles, only the five-second jaw cycle needs a clock.
        if age >= 2.0 * asukaX1BreathPeriod {
            age = asukaX1BreathPeriod + dRem(age, asukaX1BreathPeriod)
        }
        if current.kind == AsukaStage.X1 && age >= 0.0 {
            pressure = evaGroundPressure(ctx, pressure)
        }
        reactiveFX.ambientPhase = (age + entranceDelay) / timeline
        reactiveFX.warpSurge = pressure
        ground = evaGroundFrame(dMax(0.0, age), pressure, !changing)
    } else {
        reactiveFX.ambientPhase = 0.0
    }
    let frame = evaLayout(ctx, ground)
    if changing {
        let p = dClamp(ctx.fx.gearShiftElapsedSec / duration, 0.0, 1.0)
        renderAsukaGearTransition(canvas, frame, previous, current, p)
    } else if let release = ground?.roarRelease {
        asukaX1RoarScene(canvas, frame, current, release)
    } else {
        evaScene(canvas, frame, current, 1.0)
    }
    // Keep moving effects out of the 480×272 panel's native ABS/lock, TCS
    // and lamp clusters. These positions are fixed to the glass (issue #1).
    if ctx.screen.id == "4.3inch" {
        canvas.fillRect(rect: DashRect(x: 162.0, y: 246.0, width: 58.0, height: 24.0), color: evaBlack)
        canvas.fillRect(rect: DashRect(x: 270.0, y: 246.0, width: 30.0, height: 24.0), color: evaBlack)
        if changing {
            canvas.fillRect(rect: DashRect(x: 375.0, y: 249.0, width: 105.0, height: 21.0), color: evaBlack)
        }
    }
}

private func evaNavViewportSlot(_ f: EVAFrame) -> SlotPlacement {
    let dock = f.stage.navSlot.rect
    let visible = DashRect(x: dock.x, y: dock.y, width: dock.width, height: dock.height * f.mapMix)
    return SlotPlacement(rect: visible, alpha: f.mapMix, scale: f.stage.navSlot.scale)
}

private struct AsukaX1Projection {
    let origin: DashPoint
    let at: DashPoint
    let scale: Double
}

private func asukaX1Project(_ c: DashCanvas, _ projection: AsukaX1Projection?) {
    if let lens = projection {
        c.translate(dx: lens.at.x, dy: lens.at.y)
        c.scale(sx: lens.scale, sy: lens.scale)
        c.translate(dx: -lens.origin.x, dy: -lens.origin.y)
    }
}

// Clip readable layers in physical screen coordinates, before applying a moving slice's offset.
private func evaScene(_ canvas: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ hud: Double,
                      _ zoom: Double = 1.0, _ dx: Double = 0.0, _ dy: Double = 0.0, _ spin: Double = 0.0,
                      camera: AsukaX1Projection? = nil, refraction: AsukaX1Projection? = nil, lite: Bool = false) {
    let portrait = evaPortraitRect(f, g, zoom)
    let fixedMap = !lite && camera != nil && refraction == nil && f.mapMix > 0.015
    canvas.save()
    asukaX1Project(canvas, refraction)
    asukaX1Project(canvas, camera)
    canvas.translate(dx: dx, dy: dy)
    evaBackdrop(canvas, f, g, portrait, lite)
    if !lite && g.kind == AsukaStage.X1 && portrait.height > 0.0 {
        // The gantry stands behind the loaded floor. Both sit beneath the dashboard overlays.
        evaStageHardware(canvas, f, g, portrait)
        let work = f.stage.workRect
        canvas.clipRect(rect: DashRect(x: work.x, y: work.y, width: work.width, height: f.footerY - work.y))
        evaGroundCracks(canvas, f, asukaX1Pose(portrait, spin))
    }

    canvas.restore()
    canvas.save()
    canvas.clipOutKeepouts()
    if fixedMap {
        canvas.save()
    }
    asukaX1Project(canvas, refraction)
    asukaX1Project(canvas, camera)
    canvas.translate(dx: dx, dy: dy)
    if !lite && g.kind != AsukaStage.X1 {
        evaStageHardware(canvas, f, g, portrait)
    }
    evaWatermark(canvas, f, g, portrait.midX)
    evaPortrait(canvas, f, g, portrait, spin, lite)
    if fixedMap {
        canvas.restore()
    }
    let dock = f.stage.navSlot.rect
    if !lite && f.mapMix > 0.015 && refraction == nil {
        let slot = evaNavViewportSlot(f)
        let pal = DashThemePalette(isDark: true, bgPrimary: evaBlack, surfaceFill: g.bgGlow, surfaceStroke: g.primary,
                                   trackFill: g.bgGlow, textPrimary: g.coreWhite, textSecondary: g.secondary,
                                   textMuted: g.primary, accentPrimary: g.primary, accentSecondary: g.secondary,
                                   accentWarn: evaAmber, accentDanger: evaRed, accentRegen: evaGreen)
        drawNavViewportWidget(canvas: canvas, slot: slot, slideOffsetX: f.stage.navSlideOffsetX, ctx: f.ctx,
                              pal: pal, frameStyle: NavFrameStyle.seamlessVignette)
    }
    if fixedMap {
        asukaX1ClipOutMap(canvas, f)
        asukaX1Project(canvas, camera)
    }
    let deckTop = dLerp(f.deck.y, dock.maxY + mHy(f.ctx.metrics, 5.0), f.mapMix)
    let deck = DashRect(x: f.deck.x, y: deckTop, width: f.deck.width, height: f.footerY - deckTop)
    evaDriveDeck(canvas, f, g, deck, lite)
    if !lite {
        evaPocket(canvas, f, g)
        evaFooter(canvas, f, g)
    }
    canvas.restore()
    if hud < 1.0 {
        canvas.fillRect(rect: f.screen, color: rgba(4.0, 5.0, 7.0, 1.0 - hud))
    }
}

private func evaWatermark(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ centerX: Double) {
    let m = f.ctx.metrics
    let sign = f.stage.navDockedLeft ? 1.0 : -1.0
    for i in 0..<3 {
        evaLabel(c, g.bgKanji[i], centerX - sign * mWx(m, 132.0), f.heroY + mHy(m, -110.0 + 81.0 * toDouble(i)),
                       mSp(m, 84.0), withAlpha(g.primary, g.kind == AsukaStage.D ? 0.15 : 0.065), DashTextAlign.center)
    }
    evaLabel(c, g.bgNum, centerX + sign * mWx(m, 129.0), f.heroY + mHy(m, 34.0),
                   mSp(m, 112.0), withAlpha(g.secondary, g.kind == AsukaStage.D ? 0.12 : 0.065), DashTextAlign.center)
}

private func evaPortraitRect(_ f: EVAFrame, _ g: AsukaStagePalette, _ zoom: Double) -> DashRect {
    let m = f.ctx.metrics
    let lane = f.portraitLane
    let rei = g.kind == AsukaStage.A || g.kind == AsukaStage.E
    let travel = mHy(m, g.kind == AsukaStage.D ? 2.6 : (rei ? 1.2 : 0.0))
    // Reserve the full breathing motion for portraits framed to end at the footer.
    let footerLimit = g.portraitOffset == 0.0 ? f.footerY - travel : f.footerY + mHy(m, g.portraitOffset)
    let bottom = dMin(footerLimit, lane.maxY - travel)
    let aspect = g.portraitAspect
    let fitHeight = dMin(lane.width / aspect, bottom - travel - lane.minY)
    let height = dMax(0.0, dMin(mHy(m, g.portraitH) * zoom, fitHeight))
    let width = height * aspect
    var x = f.preferredPortraitX - width * 0.5
    var y = bottom + travel * dSin(f.ctx.now * (rei ? 1.05 : 2.4)) - height
    if g.kind == AsukaStage.X1 {
        // Register the painted boot in the revised drawing to the original cockpit
        // contact (122/646, 854/900), then fit the whole assembly beside native overlays.
        x += (asukaGroundContact.x - asukaGroundNear.sole.x) * width / 646.0
        y += (asukaGroundContact.y - asukaGroundNear.sole.y) * height / 900.0
        // Leave the foreshortened near knee and lance fully visible above the footer.
        y = dMin(y, dMin(f.footerY, lane.maxY) - height)
    }

    return DashRect(x: dClamp(x, lane.minX, lane.maxX - width), y: y, width: width, height: height)
}

private func evaUnit01Silhouette(_ c: DashCanvas, _ f: EVAFrame, _ rect: DashRect, _ spin: Double) {
    let body = asukaX1Pose(rect, spin)
    let phase = dRem(f.ground?.elapsed ?? 0.0, asukaX1BreathPeriod)
    let face = asukaX1FacePose(body, phase, false)
    asukaSpriteDraw(c, "eva_stage_x1", body)
    asukaSpriteDraw(c, "eva_stage_x1_head", face.head)
    asukaSpriteDraw(c, "eva_stage_x1_jaw", face.jaw)
}

private func evaPortrait(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect, _ spin: Double, _ lite: Bool) {
    guard rect.height > 0.0 else { return }
    let m = f.ctx.metrics
    let nitro = f.ctx.fx.nitroMix
    c.save()
    c.clipRect(rect: DashRect(x: f.stage.workRect.x, y: f.stage.workRect.y, width: f.stage.workRect.width, height: f.deck.height))
    if lite {
        if g.kind == AsukaStage.A || g.kind == AsukaStage.E {
            let body = asukaSpriteRoot(rect, 438.0, 740.0, spin)
            asukaSpriteDraw(c, "eva_stage_ae_body", body)
            asukaSpriteDraw(c, "eva_stage_ae_face", body)
            asukaSpriteDraw(c, "eva_stage_ae_fringe", body)
        } else if g.kind == AsukaStage.D {
            asukaSpriteDraw(c, "eva_stage_d", asukaSpriteRoot(rect, 583.0, 592.0, spin))
        } else if g.kind == AsukaStage.S {
            evaShinji(c, f, g, rect, spin, 0.0, true)
        } else if g.kind == AsukaStage.X1 {
            evaUnit01Silhouette(c, f, rect, spin)
        } else {
            asukaSpriteDraw(c, "eva_stage_x2", asukaSpriteRoot(rect, 670.0, 900.0, spin))
        }
        c.restore()
        return
    }
    c.drawRadialGlow(cx: rect.midX, cy: rect.maxY - rect.height * 0.56, radius: rect.height * (g.kind == AsukaStage.X1 ? 0.38 : 0.52),
                     innerColor: withAlpha(g.primary, 0.24), outerColor: withAlpha(g.primary, 0.0))
    if g.kind == AsukaStage.A || g.kind == AsukaStage.E {
        evaRei(c, f, g, rect, spin, nitro)
    } else if g.kind == AsukaStage.S {
        evaShinji(c, f, g, rect, spin, nitro)
    } else if g.kind == AsukaStage.X1 {
        evaUnit01(c, f, g, rect, spin, nitro)
    } else if g.kind == AsukaStage.X2 {
        evaUnit02(c, f, g, rect, spin, nitro)
    } else {
        evaDrawPilot(c, rect, f.ctx.now, nitro)
    }
    if g.kind == AsukaStage.X1 {
        c.restore()
        return
    }
    let waistCrop = g.kind == AsukaStage.A || g.kind == AsukaStage.E || g.kind == AsukaStage.S
    let fadeHeight = waistCrop ? dMin(mHy(m, 46.0), rect.height * 0.13) : mHy(m, 22.0)
    let fadeEnd = waistCrop ? dMin(rect.maxY, f.footerY) : f.footerY
    let fade = DashRect(x: f.stage.workRect.x, y: fadeEnd - fadeHeight, width: f.stage.workRect.width, height: fadeHeight)
    c.fillLinearGradient(rect: fade, x1: 0.0, y1: fade.minY, x2: 0.0, y2: fade.maxY,
                         colors: [withAlpha(evaBlack, 0.0), withAlpha(evaBlack, waistCrop ? 1.0 : 0.92)])
    c.restore()
}

// All parts keep the master's artboard. Ink, clips and lights use the same pivot and
// scale-then-rotate order as drawImage on both platforms.
private struct AsukaSpritePose {
    let w: Double
    let h: Double
    let pivot: DashPoint
    let at: DashPoint
    let unit: Double
    let stretch: Double
    let degrees: Double
}

private func asukaSpriteRoot(_ rect: DashRect, _ w: Double, _ h: Double, _ spin: Double) -> AsukaSpritePose {
    return AsukaSpritePose(w: w, h: h, pivot: DashPoint(x: w * 0.5, y: h * 0.5), at: DashPoint(x: rect.midX, y: rect.midY),
                           unit: rect.height / h, stretch: 1.0, degrees: spin * 180.0 / DASH_PI)
}

private func asukaSpritePoint(_ p: AsukaSpritePose, _ x: Double, _ y: Double) -> DashPoint {
    let dx = (x - p.pivot.x) * p.unit
    let dy = (y - p.pivot.y) * p.unit * p.stretch
    let a = p.degrees * DASH_PI / 180.0
    return DashPoint(x: p.at.x + dx * dCos(a) - dy * dSin(a), y: p.at.y + dx * dSin(a) + dy * dCos(a))
}

// A joint follows its parent's attachment point. Axial compression belongs to the
// torso itself, so the skull and arms stay rigid as the shoulders drop.
private func asukaSpriteJoint(_ parent: AsukaSpritePose, _ x: Double, _ y: Double, _ degrees: Double = 0.0,
                              _ scale: Double = 1.0, _ stretch: Double = 1.0, _ dx: Double = 0.0, _ dy: Double = 0.0) -> AsukaSpritePose {
    return AsukaSpritePose(w: parent.w, h: parent.h, pivot: DashPoint(x: x, y: y), at: asukaSpritePoint(parent, x + dx, y + dy),
                           unit: parent.unit * scale, stretch: stretch, degrees: parent.degrees + degrees)
}

private func asukaSpriteDraw(_ c: DashCanvas, _ name: String, _ p: AsukaSpritePose, _ alpha: Double = 1.0, _ additive: Bool = false) {
    c.drawImage(name: name, cx: p.at.x, cy: p.at.y, width: p.w * p.unit, height: p.h * p.unit, anchorX: p.pivot.x / p.w,
                anchorY: p.pivot.y / p.h, rotationDeg: p.degrees, scaleY: p.stretch, alpha: alpha, additive: additive)
}

private func asukaSpriteGlow(_ c: DashCanvas, _ p: AsukaSpritePose, _ x: Double, _ y: Double, _ radius: Double, _ ink: DashColor, _ alpha: Double) {
    let center = asukaSpritePoint(p, x, y)
    c.drawRadialGlow(cx: center.x, cy: center.y, radius: radius * p.unit, innerColor: withAlpha(ink, alpha), outerColor: withAlpha(ink, 0.0))
}

private func asukaReiLid(_ opening: DashPath, _ lashes: DashPath, _ p: AsukaSpritePose, _ blink: Double,
                         _ x: Double, _ y: Double, _ span: Double, _ slant: Double) {
    let outer = asukaSpritePoint(p, x, y + 2.0 * blink)
    let inner = asukaSpritePoint(p, x + span, y + slant + blink)
    let midX = x + span * 0.48
    let midY = y + slant * 0.48
    let upper = asukaSpritePoint(p, midX, midY + dLerp(-27.0, 17.5, blink))
    let lower = asukaSpritePoint(p, midX, midY + dLerp(33.0, 17.5, blink))
    opening.moveTo(outer.x, outer.y)
    opening.quadTo(upper.x, upper.y, inner.x, inner.y)
    opening.quadTo(lower.x, lower.y, outer.x, outer.y)
    opening.close()
    let tip = asukaSpritePoint(p, x - span * 0.064, y - 2.6 + 2.0 * blink)
    lashes.moveTo(tip.x, tip.y)
    lashes.lineTo(outer.x, outer.y)
    lashes.quadTo(upper.x, upper.y, inner.x, inner.y)
}

private func asukaReiEyes(_ c: DashCanvas, _ f: EVAFrame, _ p: AsukaSpritePose) {
    let phase = dRem(dRem(f.ctx.now, 5.8) + 5.8, 5.8) - 1.0
    let blink = smoothstep(phase / 0.14) * (1.0 - smoothstep((phase - 0.26) / 0.20))
    if blink <= 0.001 {
        asukaSpriteDraw(c, "eva_stage_ae_eyes", p)
        asukaSpriteDraw(c, "eva_stage_ae_eye_ink", p)
        return
    }
    let opening = DashPath()
    let lashes = DashPath()
    asukaReiLid(opening, lashes, p, blink, 169.0, 162.0, 45.0, -1.0)
    asukaReiLid(opening, lashes, p, blink, 298.7, 157.5, -44.3, 2.0)
    if blink < 0.999 {
        c.save()
        c.clipPath(path: opening)
        asukaSpriteDraw(c, "eva_stage_ae_eyes", p)
        c.restore()
    }
    let movingInk = smoothstep(blink / 0.22)
    if movingInk < 1.0 {
        asukaSpriteDraw(c, "eva_stage_ae_eye_ink", p, 1.0 - movingInk)
    }
    c.strokePath(path: lashes, color: rgba(55.0, 39.0, 49.0, movingInk),
                 lineWidth: dMax(mLine(f.ctx.metrics, 1.4), 3.0 * p.unit), cap: DashLineCap.round, join: DashLineJoin.round)
}

private func asukaReiBubbles(_ c: DashCanvas, _ p: AsukaSpritePose, _ t: Double, _ ink: DashColor) {
    for i in 0..<7 {
        let seed = toDouble(i)
        let rise = dRem(t * 0.14 + seed * 0.618, 1.0)
        let drift = 6.0 * dSin(rise * 2.0 * DASH_PI + seed)
        let x = (i % 2 == 0 ? 43.0 : 402.0) + drift + 18.0 * hashUnit(i, 8)
        let bubble = asukaSpritePoint(p, x, 455.0 - rise * 182.0)
        let opacity = 0.33 * dSin(rise * DASH_PI)
        let radius = (3.6 + 3.0 * hashUnit(i, 13)) * p.unit
        c.fillCircle(cx: bubble.x, cy: bubble.y, radius: radius, color: withAlpha(ink, opacity * 0.60))
        c.fillCircle(cx: bubble.x - radius * 0.22, cy: bubble.y - radius * 0.24, radius: radius * 0.52,
                     color: withAlpha(ink, opacity))
    }
}

private func evaRei(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect, _ spin: Double, _ nitro: Double) {
    let base = asukaSpriteRoot(rect, 438.0, 740.0, spin)
    let t = f.ctx.now
    let wave = t * 2.0 * DASH_PI / 6.9
    let back = asukaSpriteJoint(base, 233.0, 40.0, 1.28 * dSin(wave - 0.72))
    let front = asukaSpriteJoint(base, 233.0, 40.0, 0.96 * dSin(wave))
    let eco = g.kind == AsukaStage.E
    if eco {
        asukaReiBubbles(c, base, t, g.primary)
    }
    c.setShadow(blur: 6.0 * base.unit, color: withAlpha(g.primary, 0.61))
    asukaSpriteDraw(c, "eva_stage_ae_body", base)
    c.clearShadow()
    asukaSpriteDraw(c, "eva_stage_ae_instruments", base)
    let regen = eco ? smoothstep((f.ctx.fx.loadRegenFrac - 0.05) / 0.80) : 0.0
    let instrumentLight = dLerp(0.36 * regen, 0.76, nitro)
    if instrumentLight > 0.0 {
        asukaSpriteDraw(c, "eva_stage_ae_instruments", base, instrumentLight, true)
    }
    asukaSpriteDraw(c, "eva_stage_ae_back_hair", back)
    asukaSpriteDraw(c, "eva_stage_ae_face", base)
    asukaReiEyes(c, f, base)
    asukaSpriteDraw(c, "eva_stage_ae_fringe", front)
    let light = 0.25 + 0.13 * dSin(t * 1.16)
    let clipLight = dLerp(light, 0.92, nitro)
    asukaSpriteGlow(c, front, 151.0, 70.0, 19.0 + 17.0 * nitro, g.primary, clipLight)
    asukaSpriteGlow(c, front, 306.0, 57.0, 19.0 + 17.0 * nitro, g.primary, clipLight)
    asukaSpriteGlow(c, base, 209.0, 472.0, 23.0 + 35.0 * nitro, g.primary, dLerp(light + 0.24 * regen, 0.94, nitro))
}

private func evaShinji(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect, _ spin: Double, _ nitro: Double, _ lite: Bool = false) {
    let base = asukaSpriteRoot(rect, 550.0, 880.0, spin)
    let phase = dRem(f.ctx.now, 3.8) * 2.0 * DASH_PI / 3.8
    let load = f.ctx.fx.loadOutFrac
    let brace = smoothstep(0.5 - 0.5 * dCos(phase))
    let effort = 0.62 * brace + 0.38 * load
    let torso = asukaSpriteJoint(base, 306.0, 780.0, 0.0, 1.0, dLerp(1.008, 0.973, effort))
    if !lite {
        let reach = dLerp(-0.80, 2.45, effort)
        let right = asukaSpriteJoint(torso, 476.0, 454.0, -reach)
        let left = asukaSpriteJoint(torso, 140.0, 455.0, reach)
        asukaSpriteDraw(c, "eva_stage_s_right_arm", right)
        asukaSpriteDraw(c, "eva_stage_s_hips", base)
        asukaSpriteDraw(c, "eva_stage_s_left_arm", left)
    }
    asukaSpriteDraw(c, "eva_stage_s_torso", torso)
    if !lite && nitro > 0.0 {
        asukaSpriteDraw(c, "eva_stage_s_torso", torso, 0.20 * nitro, true)
    }

    // The jaw overlaps the exposed neck at (277, 249). The collar and shoulder
    // shells remain on the compressed torso and cover the rotating arm roots.
    let head = asukaSpriteJoint(torso, 277.0, 249.0, dLerp(-1.55, 2.05, effort), 1.0 + 0.019 * effort,
                                1.0, 4.5 * effort, 4.0 * effort)
    asukaSpriteDraw(c, "eva_stage_s_head", head)
    let sync = lite ? 0.0 : dLerp(smoothstep((load - 0.55) / 0.45), 1.0, nitro)
    if sync > 0.0 {
        let near = asukaSpritePoint(head, 288.2, 187.7)
        let far = asukaSpritePoint(head, 386.4, 194.2)
        let reflection = rgba(224.0, 244.0, 255.0, 0.80 * sync)
        c.fillCircle(cx: near.x, cy: near.y, radius: 3.7 * head.unit, color: reflection)
        c.fillCircle(cx: far.x, cy: far.y, radius: 3.3 * head.unit, color: reflection)
    }
    let lag = 0.44 * (dCos(phase) - dCos(phase - 0.65))
    let wind = f.ctx.fx.speedFrac * (0.55 * dSin(3.0 * phase - 0.82) + 0.18 * dSin(5.0 * phase - 1.10))
    let hair = asukaSpriteJoint(head, 335.0, 98.0, lag + wind)
    asukaSpriteDraw(c, "eva_stage_s_hair", hair)
    if lite {
        return
    }
    let pulse = (0.14 + 0.14 * brace) * (0.48 + 0.52 * load)
    asukaSpriteGlow(c, torso, 345.0, 567.0, 36.0 + 33.0 * nitro, g.primary, dLerp(pulse, 0.91, nitro))
    asukaSpriteGlow(c, torso, 345.0, 564.0, 19.0 + 6.0 * nitro, g.secondary, dLerp(pulse + 0.22 * sync, 0.94, nitro))
    asukaSpriteGlow(c, hair, 261.0, 106.0, 17.0, g.primary, pulse + 0.30 * sync)
    asukaSpriteGlow(c, hair, 451.0, 117.0, 17.0, g.secondary, pulse + 0.26 * sync)
}

private struct AsukaGroundKnot {
    let at: DashPoint
    let width: Double
}

private func asukaGroundKnot(_ x: Double, _ y: Double, _ width: Double) -> AsukaGroundKnot {
    return AsukaGroundKnot(at: DashPoint(x: x, y: y), width: width)
}

private struct AsukaGroundRift {
    let stops: [AsukaGroundKnot]
    let delay: Double
}

// Width is the settled opening at each bend. Branches grow from a bend of their parent.
private let asukaGroundNearRifts = [
    AsukaGroundRift(stops: [asukaGroundKnot(0.0, 0.0, 17.0), asukaGroundKnot(22.0, 2.0, 19.0), asukaGroundKnot(44.0, 11.0, 8.0),
                            asukaGroundKnot(63.0, 8.0, 16.0), asukaGroundKnot(85.0, 15.0, 7.0), asukaGroundKnot(79.0, 23.0, 13.0),
                            asukaGroundKnot(108.0, 17.0, 12.0), asukaGroundKnot(136.0, 27.0, 5.0), asukaGroundKnot(158.0, 16.0, 12.0),
                            asukaGroundKnot(196.0, 20.0, 7.0), asukaGroundKnot(224.0, 4.0, 10.5), asukaGroundKnot(254.0, 8.0, 5.0),
                            asukaGroundKnot(272.0, -5.0, 9.0), asukaGroundKnot(294.0, -3.0, 4.0), asukaGroundKnot(327.0, -21.0, 7.0),
                            asukaGroundKnot(364.0, -16.0, 3.5), asukaGroundKnot(383.0, -27.0, 6.0), asukaGroundKnot(414.0, -25.0, 3.0),
                            asukaGroundKnot(445.0, -41.0, 4.5), asukaGroundKnot(484.0, -40.0, 2.0), asukaGroundKnot(527.0, -54.0, 0.0)], delay: 0.0),
    AsukaGroundRift(stops: [asukaGroundKnot(0.0, 0.0, 14.0), asukaGroundKnot(-21.0, 5.0, 9.0), asukaGroundKnot(-43.0, 2.0, 16.0),
                            asukaGroundKnot(-59.0, 13.0, 7.0), asukaGroundKnot(-78.0, 12.0, 11.0), asukaGroundKnot(-103.0, 20.0, 6.0),
                            asukaGroundKnot(-127.0, 9.0, 12.0), asukaGroundKnot(-153.0, 11.0, 7.0), asukaGroundKnot(-181.0, -2.0, 12.5),
                            asukaGroundKnot(-218.0, 4.0, 6.0), asukaGroundKnot(-253.0, -9.0, 9.0), asukaGroundKnot(-264.0, -6.0, 4.0),
                            asukaGroundKnot(-289.0, -19.0, 8.0), asukaGroundKnot(-325.0, -14.0, 5.0), asukaGroundKnot(-345.0, -27.0, 5.5),
                            asukaGroundKnot(-386.0, -23.0, 3.0), asukaGroundKnot(-410.0, -35.0, 3.5), asukaGroundKnot(-468.0, -41.0, 0.0)], delay: 0.025),
    AsukaGroundRift(stops: [asukaGroundKnot(63.0, 8.0, 6.5), asukaGroundKnot(76.0, -6.0, 8.0), asukaGroundKnot(98.0, -7.0, 3.5),
                            asukaGroundKnot(121.0, -23.0, 6.0), asukaGroundKnot(155.0, -24.0, 3.0), asukaGroundKnot(171.0, -39.0, 4.0),
                            asukaGroundKnot(203.0, -38.0, 2.0), asukaGroundKnot(238.0, -56.0, 2.5), asukaGroundKnot(282.0, -65.0, 0.0)], delay: 0.045),
    AsukaGroundRift(stops: [asukaGroundKnot(-59.0, 13.0, 5.5), asukaGroundKnot(-75.0, 26.0, 3.0),
                            asukaGroundKnot(-96.0, 27.0, 3.5), asukaGroundKnot(-127.0, 43.0, 0.0)], delay: 0.06),
    AsukaGroundRift(stops: [asukaGroundKnot(-153.0, 11.0, 6.5), asukaGroundKnot(-168.0, -5.0, 5.0), asukaGroundKnot(-192.0, -8.0, 3.0),
                            asukaGroundKnot(-207.0, -25.0, 4.0), asukaGroundKnot(-242.0, -30.0, 2.0), asukaGroundKnot(-270.0, -48.0, 0.0)], delay: 0.055),
    AsukaGroundRift(stops: [asukaGroundKnot(224.0, 4.0, 8.0), asukaGroundKnot(230.0, -13.0, 4.5), asukaGroundKnot(251.0, -18.0, 5.0),
                            asukaGroundKnot(260.0, -35.0, 2.0), asukaGroundKnot(292.0, -43.0, 3.0), asukaGroundKnot(309.0, -61.0, 0.0)], delay: 0.065),
    AsukaGroundRift(stops: [asukaGroundKnot(-253.0, -9.0, 7.0), asukaGroundKnot(-278.0, -1.0, 4.0), asukaGroundKnot(-293.0, -3.0, 5.0),
                            asukaGroundKnot(-321.0, 13.0, 2.0), asukaGroundKnot(-348.0, 14.0, 3.0), asukaGroundKnot(-377.0, 28.0, 0.0)], delay: 0.07)
]
private let asukaGroundFarRifts = [
    AsukaGroundRift(stops: [asukaGroundKnot(0.0, 0.0, 13.0), asukaGroundKnot(27.0, 5.0, 9.0), asukaGroundKnot(47.0, -5.0, 13.0),
                            asukaGroundKnot(68.0, -4.0, 6.0), asukaGroundKnot(90.0, -17.0, 9.0), asukaGroundKnot(111.0, -15.0, 4.0),
                            asukaGroundKnot(151.0, -28.0, 8.0), asukaGroundKnot(185.0, -26.0, 4.5), asukaGroundKnot(211.0, -43.0, 6.0),
                            asukaGroundKnot(257.0, -45.0, 3.5), asukaGroundKnot(281.0, -57.0, 5.0), asukaGroundKnot(337.0, -58.0, 2.0),
                            asukaGroundKnot(368.0, -72.0, 3.5), asukaGroundKnot(417.0, -73.0, 1.5), asukaGroundKnot(474.0, -88.0, 0.0)], delay: 0.0),
    AsukaGroundRift(stops: [asukaGroundKnot(0.0, 0.0, 9.0), asukaGroundKnot(-25.0, 3.0, 5.0), asukaGroundKnot(-44.0, -11.0, 9.0),
                            asukaGroundKnot(-74.0, -12.0, 5.0), asukaGroundKnot(-107.0, -26.0, 7.0), asukaGroundKnot(-145.0, -23.0, 3.5),
                            asukaGroundKnot(-177.0, -39.0, 6.0), asukaGroundKnot(-222.0, -41.0, 3.0), asukaGroundKnot(-243.0, -53.0, 4.5),
                            asukaGroundKnot(-307.0, -57.0, 2.0), asukaGroundKnot(-345.0, -70.0, 3.0), asukaGroundKnot(-414.0, -74.0, 0.0)], delay: 0.035),
    AsukaGroundRift(stops: [asukaGroundKnot(68.0, -4.0, 5.0), asukaGroundKnot(84.0, 7.0, 4.0), asukaGroundKnot(111.0, 6.0, 2.5),
                            asukaGroundKnot(143.0, 20.0, 3.0), asukaGroundKnot(181.0, 18.0, 1.5), asukaGroundKnot(214.0, 27.0, 0.0)], delay: 0.05)
]

// Coordinates of the exposed soles in the transparent 646 × 900 pose. Each boot loads a separate patch of floor.
private struct AsukaGroundSite {
    let sole: DashPoint
    let rifts: [AsukaGroundRift]
    let scale: Double
    let delay: Double
    let vertices: [DashPoint]
}

private let asukaGroundContact = DashPoint(x: 122.0, y: 854.0)
private let asukaGroundNear = AsukaGroundSite(
    sole: DashPoint(x: 228.0, y: 821.5), rifts: asukaGroundNearRifts, scale: 1.0, delay: 0.0,
    vertices: [
        DashPoint(x: 0.0, y: 0.0), DashPoint(x: -14.0, y: -5.0), DashPoint(x: -3.0, y: -12.0),
        DashPoint(x: 15.0, y: -8.0), DashPoint(x: 22.0, y: 1.0), DashPoint(x: 13.0, y: 9.0),
        DashPoint(x: -5.0, y: 12.0), DashPoint(x: -21.0, y: 5.0), DashPoint(x: -42.0, y: -10.0),
        DashPoint(x: -29.0, y: -21.0), DashPoint(x: 9.0, y: -34.0), DashPoint(x: 30.0, y: -26.0),
        DashPoint(x: 66.0, y: -13.0), DashPoint(x: 70.0, y: 6.0), DashPoint(x: 46.0, y: 23.0),
        DashPoint(x: 6.0, y: 31.0), DashPoint(x: -20.0, y: 23.0), DashPoint(x: -43.0, y: 13.0),
        DashPoint(x: -56.0, y: 1.0)
    ]
)

private let asukaGroundFar = AsukaGroundSite(
    sole: DashPoint(x: 371.5, y: 636.5), rifts: asukaGroundFarRifts, scale: 0.72, delay: 0.10,
    vertices: [
        DashPoint(x: 0.0, y: 0.0), DashPoint(x: -9.0, y: -7.0), DashPoint(x: 6.0, y: -9.0),
        DashPoint(x: 20.0, y: -4.0), DashPoint(x: 18.0, y: 5.0), DashPoint(x: 6.0, y: 13.0),
        DashPoint(x: -11.0, y: 9.0), DashPoint(x: -19.0, y: 1.0), DashPoint(x: -37.0, y: -14.0),
        DashPoint(x: -16.0, y: -24.0), DashPoint(x: 14.0, y: -20.0), DashPoint(x: 39.0, y: -15.0),
        DashPoint(x: 60.0, y: -2.0), DashPoint(x: 51.0, y: 12.0), DashPoint(x: 30.0, y: 24.0),
        DashPoint(x: -1.0, y: 29.0), DashPoint(x: -26.0, y: 18.0), DashPoint(x: -53.0, y: 8.0),
        DashPoint(x: -44.0, y: -4.0)
    ]
)

// Neighbours share corners before impact, so separating them exposes matching fracture faces.
private struct AsukaGroundPlate {
    let corners: [Int]
    let heave: Double
    let tone: Int
}

private let asukaGroundPlates = [
    AsukaGroundPlate(corners: [0, 1, 2, 3], heave: -8.0, tone: 0),
    AsukaGroundPlate(corners: [0, 3, 4, 5], heave: -5.4, tone: 1),
    AsukaGroundPlate(corners: [0, 5, 6, 7], heave: -10.0, tone: 0),
    AsukaGroundPlate(corners: [0, 7, 1], heave: -6.5, tone: 0),
    AsukaGroundPlate(corners: [1, 8, 9, 2], heave: 6.9, tone: 1),
    AsukaGroundPlate(corners: [2, 9, 10, 3], heave: 4.2, tone: 0),
    AsukaGroundPlate(corners: [3, 10, 11, 12, 4], heave: 14.0, tone: 2),
    AsukaGroundPlate(corners: [4, 12, 13, 5], heave: 5.6, tone: 1),
    AsukaGroundPlate(corners: [5, 13, 14, 15, 6], heave: 12.0, tone: 1),
    AsukaGroundPlate(corners: [6, 15, 16, 7], heave: 4.8, tone: 2),
    AsukaGroundPlate(corners: [7, 16, 17, 18, 1], heave: 7.7, tone: 1),
    AsukaGroundPlate(corners: [1, 18, 8], heave: 3.3, tone: 0)
]

struct AsukaGroundPaths {
    let hollow: DashPath
    let scarp: DashPath
    let scarpShade: DashPath
    let bed: DashPath
    let leftRiftBed: DashPath
    let shelves: DashPath
    let face: DashPath
    let side: DashPath
    let tops: [DashPath]
    let facets: DashPath
    let splits: DashPath
    let edge: DashPath
    let seam: DashPath
    let chips: DashPath
    let chipFaces: DashPath
}

private func asukaGroundPolygon(_ path: DashPath, _ points: [DashPoint]) {
    guard points.count >= 3 else { return }
    path.moveTo(points[0].x, points[0].y)
    for i in 1..<points.count {
        path.lineTo(points[i].x, points[i].y)
    }
    path.close()
}

// Clip the resting surface at the advancing pressure front so plates break out from the boot outwards.
private func asukaGroundFront(_ outline: [DashPoint], _ nx: Double, _ ny: Double, _ reach: Double) -> [DashPoint] {
    var result: [DashPoint] = []
    var last = outline[outline.count - 1]
    var from = last.x * nx + last.y * ny
    for point in outline {
        let to = point.x * nx + point.y * ny
        if (from <= reach) != (to <= reach) {
            result.append(lerpPoint(last, point, (reach - from) / (to - from)))
        }
        if to <= reach {
            result.append(point)
        }
        last = point
        from = to
    }
    return result
}

private func asukaGroundStone(_ paths: AsukaGroundPaths, _ site: AsukaGroundSite, _ plate: AsukaGroundPlate, _ age: Double, _ pressure: Double) {
    var outline: [DashPoint] = []
    var cx = 0.0
    var cy = 0.0
    var inner = 1000.0
    for i in 0..<plate.corners.count {
        let index = plate.corners[i]
        let v = site.vertices[index]
        outline.append(v)
        cx += v.x
        cy += v.y
        inner = dMin(inner, evaDistance(v.x, v.y * 1.7))
        let next = plate.corners[(i + 1) % plate.corners.count]
        let a = site.vertices[iMin(index, next)]
        let b = site.vertices[iMax(index, next)]
        let length = evaDistance(b.x - a.x, b.y - a.y)
        if length > 14.0 && (index < 8 || next < 8) {
            let mid = lerpPoint(a, b, 0.42)
            let offset = toDouble((index + next) % 5 - 2) * 1.25 / length
            outline.append(DashPoint(x: mid.x - (b.y - a.y) * offset, y: mid.y + (b.x - a.x) * offset))
        }
    }
    cx /= toDouble(plate.corners.count)
    cy /= toDouble(plate.corners.count)
    let distance = evaDistance(cx, cy * 1.7)
    let nx = cx / distance
    let ny = cy * 1.7 / distance
    let p = dClamp((age - inner / 245.0) / 0.40, 0.0, 1.0)
    guard p > 0.0 else { return }
    let surface = asukaGroundFront(outline, nx, ny * 1.7, age * 245.0)
    guard surface.count >= 3 else { return }
    let moved = p * (2.0 - p)
    let hop = 4.0 * p * (1.0 - p)
    let impulse = dAbs(plate.heave)
    let lift = plate.heave * (plate.heave < 0.0 ? 0.70 + 1.25 * pressure : 0.48 + 0.32 * pressure) * (moved + 0.22 * hop)
    let pushX = nx * (2.4 + impulse * 0.67) * moved
    let pushY = ny * (2.1 + impulse * 0.38) * moved
    let thickness = (2.8 + impulse * 0.70) * (0.70 + 0.80 * pressure) * moved
    var top: [DashPoint] = []
    var mobility: [Double] = []
    var topX = 0.0
    var topY = 0.0
    for v in surface {
        let loose = 1.0 - smoothstep((evaDistance(v.x, v.y * 1.78) - 20.0) / 54.0)
        let tilt = dClamp(0.57 - ((v.x - cx) * nx + (v.y - cy) * ny * 1.7) / 35.0, 0.10, 1.0)
        let point = DashPoint(x: v.x + pushX * loose, y: v.y + (pushY - lift * tilt) * loose)
        top.append(point)
        topX += point.x
        topY += point.y
        mobility.append(loose)
    }
    let center = DashPoint(x: topX / toDouble(top.count), y: topY / toDouble(top.count))
    asukaGroundPolygon(paths.tops[plate.tone], top)
    for i in 0..<top.count {
        let j = (i + 1) % top.count
        let a = top[i]
        let b = top[j]
        asukaGroundPolygon(paths.bed, [surface[i], surface[j], b, a])
        if b.x < a.x {
            let bottomA = DashPoint(x: a.x, y: a.y + thickness * mobility[i])
            let bottomB = DashPoint(x: b.x, y: b.y + thickness * mobility[j])
            let face = b.y < a.y ? paths.side : paths.face
            asukaGroundPolygon(face, [a, b, bottomB, bottomA])
            if a.x - b.x > 10.0 && plate.heave > 0.0 {
                // A fresh bevel follows the tilted plate all the way back onto the floor.
                let lead = lerpPoint(a, b, 0.07)
                let lip = lerpPoint(a, b, 0.73)
                let bevel = lerpPoint(lerpPoint(a, b, 0.27), center, 0.53 * moved)
                asukaGroundPolygon(paths.facets, [a, lip, bevel])
                let inset = dMin(0.42, 2.8 * moved / dMax(1.0, evaDistance(center.x - lead.x, center.y - lead.y)))
                asukaGroundPolygon(paths.edge, [lead, lip, lerpPoint(lip, center, inset * 0.32), lerpPoint(lead, center, inset)])
                if plate.heave >= 10.0 && a.x - b.x > 17.0 {
                    let root = lerpPoint(a, b, 0.35)
                    let elbow = lerpPoint(lerpPoint(a, b, 0.59), center, 0.57)
                    let tip = lerpPoint(center, top[(j + 1) % top.count], 0.40)
                    asukaGroundPolygon(paths.splits, [root, elbow, tip, DashPoint(x: elbow.x - 1.35 * moved, y: elbow.y), lerpPoint(a, b, 0.48)])
                }
            }
        }
    }
}

private func asukaGroundBranchDistance(_ site: AsukaGroundSite, _ root: DashPoint) -> Double {
    let side = root.x < 0.0 ? 1 : 0
    let trunk = site.rifts[side].stops
    var distance = 0.0
    for i in 1..<trunk.count {
        let a = trunk[i - 1].at
        if a == root {
            break
        }
        let b = trunk[i].at
        distance += evaDistance(b.x - a.x, b.y - a.y)
    }
    return distance
}

private func asukaGroundFault(_ paths: AsukaGroundPaths, _ fault: AsukaGroundRift, _ originDistance: Double, _ age: Double, _ pressure: Double) {
    let limit = dLerp(180.0, 640.0, pressure)
    let wave = dClamp((age - fault.delay) / 0.92, 0.0, 1.0)
    var reach = limit * dMin(1.0, 1.40 * wave * (2.0 - wave)) - originDistance
    let direction = fault.stops[1].at.x > fault.stops[0].at.x ? 1.0 : -1.0
    let bed = direction < 0.0 ? paths.leftRiftBed : paths.bed
    let depth = 0.65 + 0.80 * pressure
    for i in 1..<fault.stops.count {
        if reach <= 0.0 {
            break
        }
        let a = fault.stops[i - 1]
        let b = fault.stops[i]
        let length = evaDistance(b.at.x - a.at.x, b.at.y - a.at.y)
        let tip = lerpPoint(a.at, b.at, dMin(1.0, reach / length))
        let w0 = a.width * depth * smoothstep(reach / 32.0)
        let w1 = b.width * depth * smoothstep((reach - length) / 32.0)
        let lipA = DashPoint(x: a.at.x, y: a.at.y - 0.16 * w0)
        let lipB = DashPoint(x: tip.x, y: tip.y - 0.16 * w1)
        let shoulderA = DashPoint(x: a.at.x - direction * 0.50 * w0, y: a.at.y - 1.65 * w0)
        let shoulderB = DashPoint(x: tip.x - direction * 0.50 * w1, y: tip.y - 1.65 * w1)
        let bankA = DashPoint(x: a.at.x, y: a.at.y + 1.08 * w0)
        let bankB = DashPoint(x: tip.x, y: tip.y + 1.08 * w1)
        // A chipped corner cuts into one bank only. It stays in place as the front passes it.
        let biteAt = dMin(reach / length, 0.35 + 0.10 * toDouble(i % 4))
        let corner = lerpPoint(a.at, b.at, biteAt)
        let biteWidth = dLerp(a.width, b.width, biteAt) * depth * smoothstep((reach - length * biteAt) / 32.0)
        let bite = DashPoint(x: corner.x - direction * 0.22 * biteWidth, y: corner.y + (i % 3 == 1 ? 1.58 : 0.70) * biteWidth)
        let toeA = lerpPoint(lipA, bankA, 0.35)
        let toeB = lerpPoint(lipB, bankB, 0.35)
        asukaGroundPolygon(paths.shelves, [shoulderA, shoulderB, lipB, lipA])
        asukaGroundPolygon(bed, [lipA, lipB, bankB, bite, bankA])
        let lit = (b.at.y - a.at.y) * direction < 2.0
        asukaGroundPolygon(lit ? paths.face : paths.side, [lipA, lipB, toeB, toeA])
        if lit && a.width >= b.width && dAbs(tip.x - a.at.x) > 12.0 {
            let bevel = lerpPoint(shoulderA, lipA, 0.58)
            asukaGroundPolygon(paths.facets, [bevel, lerpPoint(lipA, lipB, 0.73), lipA])
            let glint = lerpPoint(lipA, lipB, 0.58)
            let thickness = dMin(2.8, 0.72 * (toeA.y - lipA.y))
            asukaGroundPolygon(paths.seam, [lipA, glint, DashPoint(x: glint.x, y: glint.y + 0.28 * thickness),
                                           DashPoint(x: lipA.x, y: lipA.y + thickness)])
        } else if direction < 0.0 && !lit {
            let bevel = lerpPoint(lipB, shoulderB, 0.36)
            asukaGroundPolygon(paths.facets, [lerpPoint(lipA, lipB, 0.42), lipB, bevel])
        }
        reach -= length
    }
}

// Small splinters shear off a shared corner, turn in flight and settle against their own ground shadow.
private func asukaGroundChip(_ paths: AsukaGroundPaths, _ source: DashPoint, _ age: Double, _ delay: Double,
                             _ dx: Double, _ dy: Double, _ height: Double, _ size: Double) {
    let p = dClamp((age - delay) / (0.40 + height * 0.009), 0.0, 1.0)
    guard p > 0.0 else { return }
    let x = source.x + dx * p
    let floor = source.y + dy * p
    let arc = 4.0 * p * (1.0 - p)
    let y = floor - height * arc
    let r = size * dClamp(p * 6.0, 0.0, 1.0)
    let angle = dx * 0.08 + p * 2.1
    let pitch = dLerp(0.78, 0.29, smoothstep((p - 0.64) / 0.36))
    let ux = dCos(angle) * r
    let uy = dSin(angle) * r * pitch
    let vx = -dSin(angle) * r * 0.69
    let vy = dCos(angle) * r * pitch * 0.69
    let a = DashPoint(x: x - ux, y: y - uy)
    let b = DashPoint(x: x + vx - 0.24 * ux, y: y + vy - 0.24 * uy)
    let tip = DashPoint(x: x + ux, y: y + uy)
    let back = DashPoint(x: x - vx + 0.16 * ux, y: y - vy + 0.16 * uy)
    let depth = r * 0.34
    let shadowX = x + arc * height * 0.20
    asukaGroundPolygon(paths.bed, [DashPoint(x: shadowX - r, y: floor + depth), DashPoint(x: shadowX + r * 0.9, y: floor + 0.6),
                                   DashPoint(x: shadowX + r * 1.4, y: floor + depth), DashPoint(x: shadowX, y: floor + depth + 1.4)])
    let corners = [a, b, tip, back]
    var top: [DashPoint] = []
    for i in 0..<corners.count {
        let heel = corners[i]
        let next = corners[(i + 1) % corners.count]
        let lip = DashPoint(x: heel.x, y: heel.y - depth)
        top.append(lip)
        if next.x > heel.x {
            asukaGroundPolygon(paths.chipFaces, [heel, lip, DashPoint(x: next.x, y: next.y - depth), next])
        }
    }
    asukaGroundPolygon(paths.chips, top)
}

// The back wall stays attached to the surrounding floor. Its lower edge sinks toward the tread.
private func asukaGroundBasin(_ paths: AsukaGroundPaths, _ site: AsukaGroundSite, _ age: Double, _ pressure: Double) {
    let p = smoothstep(age / 0.34)
    let depth = (5.0 + 24.0 * pressure) * p
    var rim: [DashPoint] = []
    var floor: [DashPoint] = []
    for i in 8..<site.vertices.count {
        let v = site.vertices[i]
        let x = v.x * 1.35 * p
        let y = v.y * 1.08 * p
        let back = smoothstep((12.0 - v.y) / 35.0)
        rim.append(DashPoint(x: x, y: y))
        floor.append(DashPoint(x: x * (1.0 - 0.12 * back), y: y + depth * back))
    }
    asukaGroundPolygon(paths.hollow, floor)
    for i in 0..<rim.count {
        let j = (i + 1) % rim.count
        asukaGroundPolygon(paths.scarp, [rim[i], rim[j], floor[j], floor[i]])
        let cutA = lerpPoint(rim[i], floor[i], 0.32 + 0.14 * toDouble(i % 3))
        let cutB = lerpPoint(rim[j], floor[j], 0.32 + 0.14 * toDouble(j % 3))
        asukaGroundPolygon(paths.scarpShade, [cutA, cutB, floor[j], floor[i]])
    }
}

private func asukaGroundDamage(_ site: AsukaGroundSite, _ age: Double, _ pressure: Double) -> AsukaGroundPaths {
    let paths = AsukaGroundPaths(hollow: DashPath(), scarp: DashPath(), scarpShade: DashPath(), bed: DashPath(), leftRiftBed: DashPath(),
                                 shelves: DashPath(), face: DashPath(), side: DashPath(), tops: [DashPath(), DashPath(), DashPath()],
                                 facets: DashPath(), splits: DashPath(), edge: DashPath(), seam: DashPath(), chips: DashPath(), chipFaces: DashPath())
    asukaGroundBasin(paths, site, age, pressure)
    for fault in site.rifts {
        asukaGroundFault(paths, fault, asukaGroundBranchDistance(site, fault.stops[0].at), age, pressure)
    }
    for plate in asukaGroundPlates {
        asukaGroundStone(paths, site, plate, age, pressure)
    }
    let hand = site.scale < 1.0 ? -1.0 : 1.0
    asukaGroundChip(paths, site.vertices[3], age, 0.03, 51.0, 9.0 * hand, 15.0, 7.0)
    asukaGroundChip(paths, site.vertices[7], age, 0.06, -43.0, 9.0, 11.0, 5.8)
    asukaGroundChip(paths, site.vertices[5], age, 0.11, 32.0 * hand, 15.0, 7.0, 3.3)
    asukaGroundChip(paths, site.vertices[12], age, 0.16, 27.0, 11.0, 9.0, 4.1)
    asukaGroundChip(paths, site.vertices[18], age, 0.14, -32.0, -4.0, 6.0, 3.2)
    return paths
}

private let asukaGroundSettledAge = 1.0

// A low, torn dust front runs ahead of the flying stone, then clears the open fissure.
private func asukaGroundDust(_ c: DashCanvas, _ age: Double, _ strength: Double) {
    let p = dClamp(age / 0.58, 0.0, 1.0)
    guard p > 0.0 && p < 1.0 else { return }
    let travel = 1.0 - (1.0 - p) * (1.0 - p)
    let alpha = dClamp(p * 9.0, 0.0, 1.0) * (1.0 - p) * strength
    for side in 0..<2 {
        let sign = side == 0 ? -1.0 : 1.0
        let x = (side == 0 ? 92.0 : 120.0) * travel
        c.save()
        c.scale(sx: sign, sy: 1.0)
        c.translate(dx: x, dy: 9.0 * travel)
        c.scale(sx: 0.35 + travel, sy: 0.16 + travel * 0.36)
        let cloud = DashPath()
        cloud.moveTo(-53.0, 3.0)
        cloud.quadTo(-37.0, 0.0, -28.0, -5.0)
        cloud.quadTo(-30.0, -10.0, -19.0, -9.0)
        cloud.quadTo(-13.0, -18.0, -6.0, -13.0)
        cloud.quadTo(-2.0, -11.0, -4.0, -8.0)
        cloud.quadTo(5.0, -10.0, 9.0, -4.0)
        cloud.lineTo(21.0, -2.0)
        cloud.quadTo(3.0, 3.0, -12.0, 0.0)
        cloud.close()
        c.fillPath(path: cloud, color: rgba(168.0, 152.0, 178.0, 0.47 * alpha))
        c.restore()
    }
}

private func asukaGroundAtBoot(_ c: DashCanvas, _ f: EVAFrame, _ pose: AsukaSpritePose,
                               _ site: AsukaGroundSite, _ fissures: AsukaGroundPaths?, _ elapsed: Double) {
    let t = elapsed - site.delay
    let contact = asukaSpritePoint(pose, site.sole.x, site.sole.y)
    let x = contact.x
    let y = contact.y
    let unit = pose.h * pose.unit / 400.0 * site.scale
    let sx = dMax(unit, f.stage.workRect.width * site.scale / 890.0)
    let sy = dMin(unit, (f.footerY - y) / 43.0)
    guard sx > 0.0 && sy > 0.0 else { return }
    c.save()
    c.translate(dx: x, dy: y)
    c.scale(sx: sx, sy: sy)
    let shadow = rgba(14.0, 10.0, 24.0)
    let spread = dClamp(t / 0.32, 0.0, 1.0)
    c.save()
    c.scale(sx: 1.0, sy: 0.38)
    c.drawRadialGradient(cx: 0.0, cy: 0.0, radius: 6.0 + 48.0 * spread,
                         colors: [withAlpha(shadow, 0.84), withAlpha(shadow, 0.62), withAlpha(shadow, 0.0)], locations: [0.0, 0.57, 1.0])
    c.restore()
    let age = t - 0.10
    if let paths = fissures {
        let strength = 0.32 + 0.66 * site.scale
        asukaGroundDust(c, age, strength)
        c.fillPath(path: paths.hollow, color: rgba(30.0, 23.0, 38.0, 0.90 * strength))
        c.fillPath(path: paths.scarp, color: rgba(102.0, 86.0, 117.0, strength))
        c.fillPath(path: paths.scarpShade, color: rgba(45.0, 35.0, 55.0, strength))
        c.fillPath(path: paths.shelves, color: rgba(99.0, 83.0, 111.0, 0.21 * strength))
        c.fillPath(path: paths.leftRiftBed, color: withAlpha(shadow, 0.62 * strength))
        c.fillPath(path: paths.bed, color: withAlpha(shadow, strength))
        c.fillPath(path: paths.face, color: rgba(86.0, 69.0, 101.0, strength))
        c.fillPath(path: paths.side, color: rgba(43.0, 33.0, 54.0, strength))
        let flash = 1.0 - smoothstep(age / 0.58)
        c.fillPath(path: paths.seam, color: rgba(189.0 + 24.0 * flash, 157.0 + 45.0 * flash, 211.0, strength))
        c.fillPath(path: paths.tops[0], color: rgba(54.0, 43.0, 65.0, strength))
        c.fillPath(path: paths.tops[1], color: rgba(105.0, 88.0, 120.0, strength))
        c.fillPath(path: paths.tops[2], color: rgba(145.0, 127.0, 161.0, strength))
        c.fillPath(path: paths.facets, color: rgba(156.0, 138.0, 171.0, 0.68 * strength))
        c.fillPath(path: paths.splits, color: rgba(34.0, 26.0, 42.0, strength))
        c.fillPath(path: paths.edge, color: rgba(213.0, 190.0, 224.0, strength))
        c.fillPath(path: paths.chipFaces, color: rgba(72.0, 51.0, 85.0, strength))
        c.fillPath(path: paths.chips, color: rgba(189.0, 168.0, 202.0, 0.73 * strength))
    }
    // The tread occludes the newly exposed stone even on the first visible frame.
    c.scale(sx: 1.0, sy: 0.22)
    c.drawRadialGradient(cx: -2.0, cy: -1.0, radius: 25.0 + 8.0 * spread,
                         colors: [rgba(11.0, 8.0, 16.0, 0.96), rgba(17.0, 12.0, 22.0, 0.80), rgba(17.0, 12.0, 22.0, 0.0)],
                         locations: [0.0, 0.38, 1.0])
    c.restore()
}

// The receding fault is shared by both soles. Its right bank breaks into tilted ledges.
private let asukaGroundFaultLine = [
    AsukaGroundKnot(at: asukaGroundNear.sole, width: 20.0), asukaGroundKnot(247.0, 800.0, 24.0),
    asukaGroundKnot(249.0, 784.0, 9.0), asukaGroundKnot(281.0, 767.0, 21.0),
    asukaGroundKnot(279.0, 755.0, 11.0), asukaGroundKnot(293.0, 732.0, 25.0),
    asukaGroundKnot(325.0, 718.0, 10.0), asukaGroundKnot(333.0, 696.0, 16.0),
    asukaGroundKnot(328.0, 690.0, 7.0), asukaGroundKnot(354.0, 677.0, 14.0),
    asukaGroundKnot(358.0, 660.0, 7.0), AsukaGroundKnot(at: asukaGroundFar.sole, width: 10.0)
]

struct AsukaGroundBridge {
    let shelf: DashPath
    let cut: DashPath
    let wall: DashPath
    let rim: DashPath
}

private func asukaGroundBridge(_ pose: AsukaSpritePose, _ elapsed: Double, _ pressure: Double) -> AsukaGroundBridge {
    let paths = AsukaGroundBridge(shelf: DashPath(), cut: DashPath(), wall: DashPath(), rim: DashPath())
    let last = asukaGroundFaultLine.count - 1
    let middle = last / 2
    for end in 0..<2 {
        let delay = end == 0 ? asukaGroundNear.delay : asukaGroundFar.delay
        var reach = (elapsed - 0.10 - delay) * 357.0
        let count = end == 0 ? middle : last - middle
        for i in 0..<count {
            if reach <= 0.0 {
                break
            }
            let index = end == 0 ? i : last - i
            let next = end == 0 ? index + 1 : index - 1
            let a = asukaGroundFaultLine[index]
            let b = asukaGroundFaultLine[next]
            let length = evaDistance(b.at.x - a.at.x, b.at.y - a.at.y)
            let tip = lerpPoint(a.at, b.at, dMin(1.0, reach / length))
            let w0 = a.width * (0.65 + 0.85 * pressure) * smoothstep(reach / 27.0)
            let w1 = b.width * (0.65 + 0.85 * pressure) * smoothstep((reach - length) / 27.0)
            let from = asukaSpritePoint(pose, a.at.x, a.at.y)
            let to = asukaSpritePoint(pose, tip.x, tip.y)
            let bankA = asukaSpritePoint(pose, a.at.x + w0, a.at.y + 0.20 * w0)
            let bankB = asukaSpritePoint(pose, tip.x + w1, tip.y + 0.20 * w1)
            let backA = asukaSpritePoint(pose, a.at.x + 2.50 * w0, a.at.y - 0.74 * w0)
            let backB = asukaSpritePoint(pose, tip.x + 2.50 * w1, tip.y - 0.74 * w1)
            asukaGroundPolygon(paths.shelf, [bankA, backA, backB, bankB])
            asukaGroundPolygon(paths.cut, [from, to, bankB, bankA])
            let wallA = lerpPoint(bankA, from, 0.40)
            let wallB = lerpPoint(bankB, to, 0.40)
            asukaGroundPolygon(paths.wall, [wallA, wallB, bankB, bankA])
            if dAbs(b.at.y - a.at.y) > dAbs(b.at.x - a.at.x) {
                asukaGroundPolygon(paths.rim, [bankA, lerpPoint(bankA, bankB, 0.73), lerpPoint(bankA, backA, 0.13)])
            }
            reach -= length
        }
    }
    return paths
}

private let asukaGroundArtboard = asukaSpriteRoot(DashRect(x: 0.0, y: 0.0, width: 646.0, height: 900.0), 646.0, 900.0, 0.0)

private struct EVAGroundFrame {
    let elapsed: Double
    let pressure: Double
    let near: AsukaGroundPaths?
    let far: AsukaGroundPaths?
    let bridge: AsukaGroundBridge
    let roarRelease: Double?
}

private func evaGroundFrame(_ elapsed: Double, _ pressure: Double, _ steady: Bool) -> EVAGroundFrame {
    // All twelve shards and the roar's refraction bands sample the same instant of impact.
    let quantized = toDouble(roundInt(pressure * 512.0)) / 512.0
    let settled = elapsed >= asukaGroundSettledAge + 0.10 + asukaGroundFar.delay
    let nearAge = elapsed - asukaGroundNear.delay - 0.10
    let farAge = elapsed - asukaGroundFar.delay - 0.10
    let near: AsukaGroundPaths? = nearAge > 0.0 ? asukaGroundDamage(asukaGroundNear, settled ? asukaGroundSettledAge : nearAge, quantized) : nil
    let far: AsukaGroundPaths? = farAge > 0.0 ? asukaGroundDamage(asukaGroundFar, settled ? asukaGroundSettledAge : farAge, quantized) : nil
    let bridge = asukaGroundBridge(asukaGroundArtboard, settled ? asukaGroundSettledAge : elapsed, quantized)
    let release = dRem(elapsed, asukaX1BreathPeriod) - asukaX1ReleaseAt
    let roarRelease: Double? = steady && release >= 0.0 && release < 1.45 ? release : nil
    return EVAGroundFrame(elapsed: elapsed, pressure: pressure, near: near, far: far, bridge: bridge, roarRelease: roarRelease)
}

private func asukaGroundFloor(_ c: DashCanvas, _ f: EVAFrame, _ pose: AsukaSpritePose) {
    let near = asukaSpritePoint(pose, asukaGroundNear.sole.x, asukaGroundNear.sole.y)
    let far = asukaSpritePoint(pose, asukaGroundFar.sole.x, asukaGroundFar.sole.y)
    let depth = dMax(60.0 * pose.unit, near.y - far.y)
    let horizon = far.y - depth * 0.95
    let floor = DashRect(x: f.stage.workRect.x, y: horizon, width: f.stage.workRect.width, height: f.footerY - horizon)
    guard floor.height > 0.0 else { return }
    c.fillLinearGradient(rect: floor, x1: 0.0, y1: horizon, x2: 0.0, y2: f.footerY,
                         colors: [rgba(44.0, 37.0, 54.0, 0.0), rgba(53.0, 45.0, 62.0, 0.18), rgba(56.0, 47.0, 63.0, 0.27), rgba(43.0, 36.0, 50.0, 0.34)],
                         locations: [0.0, 0.35, 0.69, 1.0])
    // Keep the mineral tone around the weight-bearing floor and let the backdrop show through on the left.
    c.save()
    c.clipRect(rect: floor)
    c.translate(dx: dLerp(far.x, floor.maxX, 0.32), dy: floor.maxY)
    c.scale(sx: floor.width * 0.67, sy: floor.height)
    c.drawRadialGradient(cx: 0.0, cy: 0.0, radius: 1.0,
                         colors: [rgba(56.0, 47.0, 63.0, 0.56), rgba(53.0, 44.0, 62.0, 0.36), rgba(51.0, 43.0, 59.0, 0.0)],
                         locations: [0.0, 0.55, 1.0])
    c.restore()
    // One cast shadow lies across the receding floor, touching both treads.
    let shade = DashPath()
    asukaGroundPolygon(shade, [DashPoint(x: near.x - depth * 0.22, y: near.y), DashPoint(x: far.x - depth * 0.21, y: far.y - depth * 0.06),
                               DashPoint(x: far.x + depth * 0.40, y: far.y - depth * 0.02), DashPoint(x: far.x + depth * 1.14, y: far.y + depth * 0.27),
                               DashPoint(x: far.x + depth * 0.79, y: far.y + depth * 0.48), DashPoint(x: near.x + depth * 1.16, y: near.y + depth * 0.14),
                               DashPoint(x: near.x + depth * 0.43, y: near.y + depth * 0.21)])
    c.save()
    c.clipPath(path: shade)
    c.fillLinearGradient(rect: floor, x1: near.x, y1: near.y, x2: far.x + depth, y2: near.y + depth * 0.25,
                         colors: [rgba(20.0, 15.0, 27.0, 0.66), rgba(23.0, 17.0, 31.0, 0.33), rgba(23.0, 17.0, 31.0, 0.0)])
    c.restore()
}

private func asukaGroundJoin(_ c: DashCanvas, _ pose: AsukaSpritePose, _ ground: EVAGroundFrame) {
    c.save()
    let paths: AsukaGroundBridge
    if pose.degrees == 0.0 {
        let origin = asukaSpritePoint(pose, 0.0, 0.0)
        c.translate(dx: origin.x, dy: origin.y)
        c.scale(sx: pose.unit, sy: pose.unit * pose.stretch)
        paths = ground.bridge
    } else {
        // The outgoing X2 shards rotate the two contacts with their piece of the floor.
        paths = asukaGroundBridge(pose, ground.elapsed, toDouble(roundInt(ground.pressure * 512.0)) / 512.0)
    }
    c.fillPath(path: paths.shelf, color: rgba(100.0, 82.0, 113.0, 0.28))
    c.fillPath(path: paths.cut, color: rgba(21.0, 14.0, 30.0))
    c.fillPath(path: paths.wall, color: rgba(94.0, 73.0, 111.0))
    c.fillPath(path: paths.rim, color: rgba(170.0, 146.0, 184.0, 0.86))
    c.restore()
}

private func evaGroundCracks(_ c: DashCanvas, _ f: EVAFrame, _ pose: AsukaSpritePose) {
    guard let ground = f.ground else { return }
    let elapsed = ground.elapsed
    asukaGroundFloor(c, f, pose)
    asukaGroundJoin(c, pose, ground)
    asukaGroundAtBoot(c, f, pose, asukaGroundFar, ground.far, elapsed)
    asukaGroundAtBoot(c, f, pose, asukaGroundNear, ground.near, elapsed)
}

private func asukaGroundTreadLip(_ c: DashCanvas, _ pose: AsukaSpritePose, _ site: AsukaGroundSite, _ elapsed: Double, _ pressure: Double) {
    let pressed = smoothstep((elapsed - 0.10 - site.delay) / 0.34)
    guard pressed > 0.0 else { return }
    let contact = asukaSpritePoint(pose, site.sole.x, site.sole.y)
    let depth = (2.5 + 6.0 * pressure) * pressed
    c.save()
    c.translate(dx: contact.x, dy: contact.y)
    c.scale(sx: pose.unit * site.scale, sy: pose.unit * site.scale)
    let lip = evaContour([-19.0, 2.0, -8.0, -0.32 * depth, -3.0, -depth, 5.0, -0.62 * depth,
                               9.0, -0.74 * depth, 21.0, 1.5, 10.0, 3.6, -7.0, 3.0])
    c.fillPath(path: lip, color: rgba(48.0, 37.0, 57.0, pressed))
    c.restore()
}

// Centers are fractions of the SVG viewBox. Halo radii are fractions of its height.

private struct EVALens {
    let x: Double
    let y: Double
    let radius: Double
}

private let evaUnit01Lenses = [
    EVALens(x: 221.6 / 646.0, y: 307.5 / 900.0, radius: 11.0 / 900.0),
    EVALens(x: 264.6 / 646.0, y: 302.8 / 900.0, radius: 9.0 / 900.0)
]

private let evaUnit02Lenses = [
    EVALens(x: 0.237, y: 0.337, radius: 0.011),
    EVALens(x: 0.254, y: 0.355, radius: 0.011),
    EVALens(x: 0.309, y: 0.318, radius: 0.016),
    EVALens(x: 0.331, y: 0.333, radius: 0.014)
]

private func asukaX1Quad(_ path: DashPath, _ a: DashPoint, _ b: DashPoint, _ c: DashPoint, _ d: DashPoint) {
    path.moveTo(a.x, a.y)
    path.lineTo(b.x, b.y)
    path.lineTo(c.x, c.y)
    path.lineTo(d.x, d.y)
    path.close()
}

private let asukaX1MouthRim = [
    DashPoint(x: 214.0, y: 326.6), DashPoint(x: 231.5, y: 330.9), DashPoint(x: 246.0, y: 335.0),
    DashPoint(x: 250.0, y: 336.2), DashPoint(x: 259.0, y: 329.5), DashPoint(x: 268.0, y: 322.0)
]

// The sockets, grinding faces and short cutting edges turn with their respective castings.
private func asukaX1Tooth(_ enamel: DashPath, _ shade: DashPath, _ pose: AsukaSpritePose,
                          _ x1: Double, _ y1: Double, _ x2: Double, _ y2: Double, _ tx: Double, _ ty: Double, _ cut: Double) {
    let left = asukaSpritePoint(pose, x1, y1)
    let right = asukaSpritePoint(pose, x2, y2)
    let depth = ty - 0.5 * (y1 + y2)
    let shoulder = asukaSpritePoint(pose, x2 - 0.35, y2 + 0.42 * depth)
    let bevel = asukaSpritePoint(pose, tx + 0.5 * cut, ty - 0.16 * depth)
    let edge = asukaSpritePoint(pose, tx - 0.5 * cut, ty)
    enamel.moveTo(left.x, left.y)
    enamel.lineTo(right.x, right.y)
    enamel.lineTo(shoulder.x, shoulder.y)
    enamel.lineTo(bevel.x, bevel.y)
    enamel.lineTo(edge.x, edge.y)
    enamel.close()
    asukaX1Quad(shade, lerpPoint(left, right, 0.55), right, shoulder, bevel)
}

// Both rims trace the bite seam in the SVG. The cheek intakes sit outside this opening.
private func asukaX1Throat(_ c: DashCanvas, _ face: AsukaX1FacePose, _ release: Double?) {
    // Steel guide rails bridge the ends of the bite under the fixed cheek intakes.
    let guides = DashPath()
    let guideBevels = DashPath()
    let walls = DashPath()
    for i in 0..<2 {
        let index = i == 0 ? 0 : asukaX1MouthRim.count - 1
        let p = asukaX1MouthRim[index]
        let hinge = i == 0 ? DashPoint(x: 208.1, y: 325.0) : DashPoint(x: 274.0, y: 317.6)
        let atSkull = asukaSpritePoint(face.head, hinge.x, hinge.y)
        let atJaw = asukaSpritePoint(face.jaw, hinge.x, hinge.y)
        let top = asukaSpritePoint(face.head, p.x, p.y)
        let bottom = asukaSpritePoint(face.jaw, p.x, p.y)
        asukaX1Quad(guides, atSkull, top, bottom, atJaw)
        asukaX1Quad(guideBevels, lerpPoint(atSkull, top, 0.21), lerpPoint(atSkull, top, 0.58),
                    lerpPoint(atJaw, bottom, 0.59), lerpPoint(atJaw, bottom, 0.30))
        let inset = i == 0 ? 6.0 : -4.5
        let upperWall = asukaSpritePoint(face.head, p.x + inset, p.y)
        let lowerWall = asukaSpritePoint(face.jaw, p.x + 0.45 * inset, p.y)
        asukaX1Quad(walls, top, bottom, lowerWall, lerpPoint(upperWall, lowerWall, 0.34))
    }
    c.fillPath(path: guides, color: rgba(30.0, 31.0, 40.0))
    c.fillPath(path: guideBevels, color: rgba(82.0, 86.0, 102.0))
    let throat = DashPath()
    for i in 0..<asukaX1MouthRim.count {
        let p = asukaX1MouthRim[i]
        let top = asukaSpritePoint(face.head, p.x, p.y)
        if i == 0 {
            throat.moveTo(top.x, top.y)
        } else {
            throat.lineTo(top.x, top.y)
        }
    }
    for i in 0..<asukaX1MouthRim.count {
        let p = asukaX1MouthRim[asukaX1MouthRim.count - 1 - i]
        let lip = asukaSpritePoint(face.jaw, p.x, p.y)
        throat.lineTo(lip.x, lip.y)
    }
    throat.close()
    c.fillPath(path: throat, color: rgba(10.0, 8.0, 18.0))
    c.save()
    c.clipPath(path: throat)
    c.fillPath(path: walls, color: rgba(36.0, 18.0, 34.0))
    if let air = release {
        if air >= 0.0 && air < 0.20 {
            let center = asukaX1MouthCenter(face)
            let glow = dSin(DASH_PI * air / 0.20)
            c.drawRadialGlow(cx: center.x, cy: center.y, radius: 10.0 * face.head.unit,
                             innerColor: rgba(80.0, 54.0, 106.0, 0.38 * glow), outerColor: rgba(36.0, 18.0, 34.0, 0.0))
        }
    }
    let upper = DashPath()
    let upperShade = DashPath()
    asukaX1Tooth(upper, upperShade, face.head, 215.0, 326.2, 223.0, 328.2, 220.8, 334.1, 3.5)
    asukaX1Tooth(upper, upperShade, face.head, 225.2, 328.8, 234.0, 331.0, 231.1, 339.0, 4.3)
    asukaX1Tooth(upper, upperShade, face.head, 236.7, 331.5, 243.8, 333.8, 241.0, 340.1, 3.7)
    asukaX1Tooth(upper, upperShade, face.head, 246.0, 334.5, 252.3, 333.8, 249.3, 341.2, 3.3)
    asukaX1Tooth(upper, upperShade, face.head, 254.0, 332.1, 260.0, 327.9, 256.4, 337.8, 3.4)
    asukaX1Tooth(upper, upperShade, face.head, 262.0, 326.4, 267.5, 321.5, 264.5, 332.0, 3.0)
    c.fillPath(path: upper, color: rgba(222.0, 224.0, 238.0))
    c.fillPath(path: upperShade, color: rgba(132.0, 141.0, 159.0))
    let lower = DashPath()
    let lowerShade = DashPath()
    asukaX1Tooth(lower, lowerShade, face.jaw, 216.0, 327.6, 224.4, 329.8, 221.3, 323.1, 3.6)
    asukaX1Tooth(lower, lowerShade, face.jaw, 227.5, 330.7, 236.2, 333.1, 231.6, 325.0, 4.1)
    asukaX1Tooth(lower, lowerShade, face.jaw, 239.1, 334.0, 247.5, 336.1, 243.3, 329.0, 3.8)
    asukaX1Tooth(lower, lowerShade, face.jaw, 250.4, 337.0, 258.0, 331.2, 254.1, 326.7, 3.2)
    asukaX1Tooth(lower, lowerShade, face.jaw, 260.8, 329.5, 267.1, 323.8, 264.4, 320.5, 2.8)
    c.fillPath(path: lower, color: rgba(176.0, 184.0, 212.0))
    c.fillPath(path: lowerShade, color: rgba(99.0, 110.0, 139.0))
    c.restore()
}

private let asukaX1BreathPeriod = 5.0
private let asukaX1ReleaseAt = 2.36

private struct AsukaX1FacePose {
    let head: AsukaSpritePose
    let jaw: AsukaSpritePose
    let opening: Double
}

private func asukaX1FacePose(_ body: AsukaSpritePose, _ phase: Double, _ sounding: Bool = true) -> AsukaX1FacePose {
    let release = phase - asukaX1ReleaseAt
    let raised = smoothstep((phase - 0.18) / 1.48) * (1.0 - smoothstep((release - 0.29) / 1.07))
    let recoil = smoothstep(release / 0.08) * (1.0 - smoothstep((release - 0.10) / 0.30))
    var voice = 0.0
    if sounding && release >= 0.0 && release < 0.38 {
        let decay = 1.0 - smoothstep(release / 0.38)
        voice = dSin(release * 2.0 * DASH_PI * 17.0) * decay
    }
    let lift = raised - 0.17 * recoil
    // The skull pitches from the nape, keeping the brow, bite and chin on the crouching body's axis.
    let head = asukaSpriteJoint(body, 232.5, 248.0, 0.65 * lift - 0.30 * recoil + 0.12 * voice, 1.0,
                                1.0 - 0.044 * lift, -0.35 * lift, -3.7 * lift + 0.65 * recoil)
    let opening = smoothstep((phase - 0.52) / 1.55) * (1.0 - smoothstep((release - 0.30) / 0.76))
    let jaw = asukaSpriteJoint(head, 269.5, 324.2, -1.25 * opening - 0.24 * voice, 1.0 - 0.035 * opening,
                               head.stretch * (1.0 - 0.07 * opening), 1.1 * opening, 20.0 * opening + 0.55 * recoil + 1.25 * voice)
    return AsukaX1FacePose(head: head, jaw: jaw, opening: opening)
}

private func asukaX1MouthCenter(_ face: AsukaX1FacePose) -> DashPoint {
    let center = asukaX1MouthRim[2]
    let top = asukaSpritePoint(face.head, center.x, center.y)
    let bottom = asukaSpritePoint(face.jaw, center.x, center.y)
    return lerpPoint(top, bottom, 0.5)
}

private func asukaX1MouthBurst(_ c: DashCanvas, _ face: AsukaX1FacePose, _ release: Double, _ energy: Double, _ g: AsukaStagePalette) {
    guard release < 0.30 else { return }
    let origin = asukaX1MouthCenter(face)
    c.save()
    c.translate(dx: origin.x, dy: origin.y)
    c.scale(sx: face.head.unit, sy: face.head.unit)
    if release < 0.20 {
        let flash = smoothstep(release / 0.018) * (1.0 - smoothstep((release - 0.025) / 0.175)) * energy
        c.drawRadialGradient(cx: 0.0, cy: 0.0, radius: 12.0 + 32.0 * evaQuart(release / 0.20),
                             colors: [rgba(252.0, 249.0, 255.0, 0.56 * flash), withAlpha(g.primary, 0.18 * flash), withAlpha(g.primary, 0.0)],
                             locations: [0.0, 0.36, 1.0])
    }
    for i in 0..<3 {
        let p = (release - 0.045 * toDouble(i)) / 0.21
        if p > 0.0 && p < 1.0 {
            let front = evaQuart(p)
            let air = smoothstep(p / 0.10) * (1.0 - smoothstep(p)) * energy
            c.save()
            c.translate(dx: -9.0 * front, dy: 4.5 * front)
            c.scale(sx: 1.04, sy: 0.42 + 0.37 * front)
            c.drawArc(cx: 0.0, cy: 0.0, radius: 8.0 + 59.0 * front, startDeg: 0.0, endDeg: 360.0,
                      color: rgba(238.0, 232.0, 255.0, 0.67 * air), lineWidth: 3.5 - 1.3 * p, cap: DashLineCap.round)
            c.restore()
        }
    }
    if release < 0.24 {
        let p = release / 0.24
        let front = evaQuart(p)
        let streaks = DashPath()
        for i in 0..<9 {
            let n = toDouble(i)
            let a = n * 2.0 * DASH_PI / 9.0 + 0.14 * dSin(n * 4.3)
            let x = dCos(a)
            let y = dSin(a) * 0.79
            let start = 10.0 + (36.0 + 5.0 * toDouble(i % 3)) * front
            let length = (18.0 + 6.0 * toDouble((i * 2) % 5)) * front
            evaStreak(streaks, start * x, start * y, length * x, length * y, 1.8 - 0.6 * p)
        }
        let air = smoothstep(p / 0.09) * (1.0 - smoothstep(p)) * energy
        c.fillPath(path: streaks, color: rgba(245.0, 241.0, 255.0, 0.60 * air))
    }
    c.restore()
}

private func asukaX1Face(_ c: DashCanvas, _ body: AsukaSpritePose, _ phase: Double, _ energy: Double,
                         _ g: AsukaStagePalette, _ roarRelease: Double?, _ nitro: Double) {
    let face = asukaX1FacePose(body, phase, roarRelease != nil)
    let pose = face.head
    let release = phase - asukaX1ReleaseAt
    if face.opening > 0.0 {
        asukaX1Throat(c, face, roarRelease)
    }
    asukaSpriteDraw(c, "eva_stage_x1_head", pose)
    asukaSpriteDraw(c, "eva_stage_x1_jaw", face.jaw)
    if let air = roarRelease {
        asukaX1MouthBurst(c, face, air, energy, g)
    }

    let focus = smoothstep((phase - 0.50) / 1.51) * (1.0 - smoothstep((release - 0.04) / 0.77))
    let flash = smoothstep(release / 0.06) * (1.0 - smoothstep((release - 0.09) / 0.31))
    let ignition = dLerp(0.64 * focus + 0.36 * flash, 1.0, nitro)
    let light = dLerp(0.34 + ignition * (0.43 + 0.23 * energy), 1.0, nitro)
    for i in 0..<evaUnit01Lenses.count {
        let lens = evaUnit01Lenses[i]
        let x = lens.x * pose.w
        let y = lens.y * pose.h
        let center = asukaSpritePoint(pose, x, y)
        asukaSpriteGlow(c, pose, x, y, lens.radius * pose.h * (1.0 + 0.55 * ignition + 0.65 * nitro), rgba(255.0, 200.0, 83.0), dLerp(0.82 * light, 1.0, nitro))
        let iris = DashPath()
        if i == 0 {
            asukaX1Quad(iris, asukaSpritePoint(pose, 213.2, 300.4), asukaSpritePoint(pose, 223.6, 306.6),
                        asukaSpritePoint(pose, 229.2, 312.5), asukaSpritePoint(pose, 219.4, 309.5))
        } else {
            asukaX1Quad(iris, asukaSpritePoint(pose, 261.0, 309.4), asukaSpritePoint(pose, 262.8, 302.5),
                        asukaSpritePoint(pose, 267.7, 296.0), asukaSpritePoint(pose, 266.0, 304.5))
        }
        c.fillPath(path: iris, color: rgba(255.0, 242.0, 184.0, light))
        let length = (i == 0 ? -1.0 : 0.71) * (4.0 + 25.0 * ignition)
        let tip = asukaSpritePoint(pose, x + length, y - length * 0.13)
        let flare = DashPath()
        evaStreak(flare, center.x, center.y, tip.x - center.x, tip.y - center.y, (0.55 + 0.95 * ignition) * pose.unit)
        c.fillPath(path: flare, color: rgba(255.0, 217.0, 126.0, light))
    }
}

private func asukaX1Pose(_ rect: DashRect, _ spin: Double) -> AsukaSpritePose {
    let base = asukaSpriteRoot(rect, 646.0, 900.0, 0.0)
    return asukaSpriteJoint(base, asukaGroundNear.sole.x, asukaGroundNear.sole.y, spin * 180.0 / DASH_PI)
}

private struct AsukaX1Pulse {
    let delay: Double
    let duration: Double
    let quartWeight: Double
    let quartSpan: Double
    let reach: Double
    let initialWidth: Double
    let finalWidth: Double
    let strength: Double
}

private let asukaX1Pulses = [
    AsukaX1Pulse(delay: 0.00, duration: 0.96, quartWeight: 0.72, quartSpan: 0.92, reach: 1.22, initialWidth: 34.0, finalWidth: 108.0, strength: 1.0),
    AsukaX1Pulse(delay: 0.12, duration: 0.98, quartWeight: 0.64, quartSpan: 1.00, reach: 1.20, initialWidth: 26.0, finalWidth: 84.0, strength: 0.78),
    AsukaX1Pulse(delay: 0.26, duration: 1.02, quartWeight: 0.55, quartSpan: 1.00, reach: 1.18, initialWidth: 20.0, finalWidth: 64.0, strength: 0.57),
    AsukaX1Pulse(delay: 0.42, duration: 1.03, quartWeight: 0.46, quartSpan: 1.00, reach: 1.16, initialWidth: 15.0, finalWidth: 46.0, strength: 0.40)
]

private let asukaX1WaveSamples = 48

private struct AsukaX1Wave {
    let index: Int
    let origin: DashPoint
    let progress: Double
    let maxRadius: Double
    let radius: Double
    let width: Double
    let crestRadius: Double
    let seamRadius: Double
    let pressure: Double
    let amplitude: Double
    let contour: [DashPoint]
}

private func asukaX1Camera(_ f: EVAFrame, _ mouth: DashPoint, _ release: Double, _ energy: Double) -> AsukaX1Projection? {
    guard release < 0.42 else { return nil }
    let center = DashPoint(x: f.screen.midX, y: f.screen.midY)
    let dx = center.x - mouth.x
    let dy = center.y - mouth.y
    let distance = dMax(1.0, evaDistance(dx, dy))
    let kick = smoothstep(release / 0.028) * (1.0 - smoothstep((release - 0.045) / 0.17))
    let decay = 1.0 - smoothstep(release / 0.42)
    let x = 0.88 * decay * dSin(release * 2.0 * DASH_PI * 13.0) + 0.43 * kick * dx / distance
    let y = 0.61 * decay * dSin(release * 2.0 * DASH_PI * 17.0) + 0.43 * kick * dy / distance
    let strength = mPx(f.ctx.metrics, 6.5) * dMin(1.0, energy) / dMax(1.0, evaDistance(x, y))
    let slam = smoothstep(release / 0.025) * (1.0 - smoothstep((release - 0.035) / 0.185))
    let at = DashPoint(x: center.x + strength * x, y: center.y + strength * y)
    return AsukaX1Projection(origin: center, at: at, scale: 1.0 + 0.018 * slam)
}

private func asukaX1Wave(_ f: EVAFrame, _ body: AsukaSpritePose, _ mouth: DashPoint, _ release: Double, _ index: Int, _ energy: Double) -> AsukaX1Wave? {
    let pulse = asukaX1Pulses[index]
    let p = (release - pulse.delay) / pulse.duration
    guard p > 0.0 && p < 1.0 else { return nil }
    let fade = smoothstep(p / 0.045) * (1.0 - smoothstep((p - 0.60) / 0.40))
    let amplitude = pulse.strength * fade * energy
    guard amplitude > 0.008 else { return nil }

    // Sample the jaws at launch. Each ring keeps its own center as the face recoils.
    var origin = asukaX1MouthCenter(asukaX1FacePose(body, asukaX1ReleaseAt + pulse.delay))
    if let launch = asukaX1Camera(f, mouth, pulse.delay, energy) {
        origin = DashPoint(x: launch.at.x + (origin.x - launch.origin.x) * launch.scale,
                           y: launch.at.y + (origin.y - launch.origin.y) * launch.scale)
    }
    let farX = dMax(origin.x - f.screen.minX, f.screen.maxX - origin.x)
    let farY = dMax(origin.y - f.screen.minY, f.screen.maxY - origin.y)
    let maxRadius = evaDistance(farX, farY)
    let travel = pulse.quartWeight * evaQuart(p * pulse.quartSpan) + (1.0 - pulse.quartWeight) * p
    let width = mPx(f.ctx.metrics, dLerp(pulse.initialWidth, pulse.finalWidth, p))
    let aspectX = dLerp(1.04, 1.0, travel)
    let aspectY = dLerp(0.94, 1.0, travel)
    let wobble = 1.7 * p + 1.13 * toDouble(index)
    var contour: [DashPoint] = []
    for i in 0..<asukaX1WaveSamples {
        let a = 2.0 * DASH_PI * toDouble(i) / toDouble(asukaX1WaveSamples)
        let ripple = 1.0 + 0.011 * dSin(5.0 * a + wobble) + 0.007 * dCos(8.0 * a - wobble * 1.3)
        contour.append(DashPoint(x: dCos(a) * ripple * aspectX, y: dSin(a) * ripple * aspectY))
    }
    let radius = maxRadius * pulse.reach * travel
    return AsukaX1Wave(index: index, origin: origin, progress: p, maxRadius: maxRadius, radius: radius, width: width,
                       crestRadius: radius + width * 0.33, seamRadius: radius - width * 0.24,
                       pressure: fade * energy, amplitude: amplitude, contour: contour)
}

private func asukaX1WavePath(_ wave: AsukaX1Wave, _ radius: Double, _ first: Int = 0, _ samples: Int = asukaX1WaveSamples) -> DashPath {
    let path = DashPath()
    let r = dMax(0.0, radius)
    for i in 0..<samples {
        let v = wave.contour[(first + i) % asukaX1WaveSamples]
        let x = wave.origin.x + r * v.x
        let y = wave.origin.y + r * v.y
        if i == 0 {
            path.moveTo(x, y)
        } else {
            path.lineTo(x, y)
        }
    }
    if samples == asukaX1WaveSamples {
        path.close()
    }
    return path
}

// Once all four glass corners lie inside the inner contour the annulus is offscreen.
private func asukaX1BandOnGlass(_ wave: AsukaX1Wave, _ glass: DashRect, _ inner: Double) -> Bool {
    var prev = wave.contour[asukaX1WaveSamples - 1]
    for v in wave.contour {
        let nx = v.y - prev.y
        let ny = prev.x - v.x
        let x = nx >= 0.0 ? glass.maxX : glass.minX
        let y = ny >= 0.0 ? glass.maxY : glass.minY
        if (x - wave.origin.x) * nx + (y - wave.origin.y) * ny >= inner * (prev.x * nx + prev.y * ny) {
            return true
        }
        prev = v
    }
    return false
}

private func asukaX1Refract(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ wave: AsukaX1Wave,
                            _ camera: AsukaX1Projection?, _ inner: Double, _ outer: Double, _ shift: Double, _ scaleLimit: Double) {
    let m = f.ctx.metrics
    // A fixed pixel shift lets the front cross small lettering at the far edge of the glass.
    let bandMid = dMax((inner + outer) * 0.5, mPx(m, 92.0))
    let delta = dClamp(mPx(m, shift) * wave.pressure / bandMid, -scaleLimit, scaleLimit)
    guard outer > 0.0 && dAbs(delta) > 0.001 && asukaX1BandOnGlass(wave, f.screen, inner) else { return }
    let ring = asukaX1WavePath(wave, outer)
    ring.addPath(asukaX1WavePath(wave, inner))
    let lens = AsukaX1Projection(origin: wave.origin, at: wave.origin, scale: 1.0 + delta)
    c.save()
    c.clipPath(path: ring, evenOdd: true)
    c.fillRect(rect: f.screen, color: evaBlack)
    evaScene(c, f, g, 1.0, camera: camera, refraction: lens)
    c.restore()
}

private func asukaX1Blast(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ wave: AsukaX1Wave, _ release: Double) {
    if release < 0.18 {
        let flash = smoothstep(release / 0.018) * (1.0 - smoothstep((release - 0.025) / 0.155))
        c.drawRadialGradient(cx: wave.origin.x, cy: wave.origin.y, radius: wave.maxRadius * 1.08,
                             colors: [rgba(252.0, 249.0, 255.0, 0.45 * flash), rgba(231.0, 226.0, 255.0, 0.23 * flash),
                                      withAlpha(g.primary, 0.13 * flash), withAlpha(g.primary, 0.04 * flash)],
                             locations: [0.0, 0.24, 0.70, 1.0])
    }
    guard wave.progress < 0.72 else { return }
    let needles = DashPath()
    for i in 0..<18 {
        let v = wave.contour[(i * asukaX1WaveSamples / 18 + i % 2) % asukaX1WaveSamples]
        let tip = wave.radius * (0.96 + 0.035 * toDouble(i % 4))
        let length = tip * (0.20 + 0.055 * toDouble((i * 3) % 5))
        evaStreak(needles, wave.origin.x + (tip - length) * v.x, wave.origin.y + (tip - length) * v.y,
                  length * v.x, length * v.y, mLine(f.ctx.metrics, 1.05 + 0.32 * toDouble(i % 3)))
    }
    let air = wave.amplitude * (1.0 - smoothstep((wave.progress - 0.32) / 0.40))
    c.fillPath(path: needles, color: rgba(240.0, 239.0, 255.0, 0.53 * air))
}

private func asukaX1BezelSlam(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ wave: AsukaX1Wave) {
    let peak = wave.index == 0 ? 0.53 : 0.64
    let beat = 1.0 - smoothstep(dAbs(wave.progress - peak) / (wave.progress < peak ? 0.10 : 0.17))
    let alpha = dMin(0.24, 0.24 * wave.amplitude * beat)
    guard alpha > 0.003 else { return }
    let ink = mixColor(g.primary, g.coreWhite, wave.index == 0 ? 0.72 : 0.42)
    let strip = mPx(f.ctx.metrics, 2.8)
    for i in 0..<7 {
        let n = toDouble(i)
        let inset = (n + 0.5) * strip
        let rim = evaFramePath(f.stage.workRect.insetBy(dx: inset, dy: inset))
        c.strokePath(path: rim, color: withAlpha(ink, alpha * (1.0 - smoothstep(n / 7.0))), lineWidth: strip)
    }
}

private func asukaX1Wavefront(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ wave: AsukaX1Wave) {
    let m = f.ctx.metrics
    let a = wave.amplitude
    let r = wave.crestRadius
    let crest = asukaX1WavePath(wave, r)
    let seam = asukaX1WavePath(wave, wave.seamRadius)
    c.strokePath(path: seam, color: rgba(223.0, 224.0, 246.0, 0.15 * a), lineWidth: wave.width * 0.52)
    if wave.index == 0 {
        c.strokePath(path: seam, color: rgba(240.0, 238.0, 255.0, 0.08 * a), lineWidth: wave.width * 0.18)
        c.strokePath(path: seam, color: rgba(240.0, 238.0, 255.0, 0.11 * a), lineWidth: mLine(m, 2.6))
    }
    c.strokePath(path: asukaX1WavePath(wave, r - mPx(m, 5.0)), color: withAlpha(g.primary, 0.42 * a), lineWidth: mLine(m, 2.2))
    c.strokePath(path: asukaX1WavePath(wave, r + mPx(m, 4.0)), color: withAlpha(g.secondary, 0.32 * a), lineWidth: mLine(m, 1.55))
    c.strokePath(path: crest, color: rgba(248.0, 245.0, 255.0, 0.78 * a), lineWidth: mLine(m, 2.8 - 0.95 * wave.progress))
    for i in 0..<7 {
        let start = (i * 7 + wave.index * 3) % asukaX1WaveSamples
        let v = wave.contour[start]
        let forward = dClamp((v.y - v.x) * 0.70, 0.0, 1.0)
        let radius = r - wave.width * (0.20 + 0.12 * toDouble(i % 3))
        let slip = asukaX1WavePath(wave, radius, start, 3 + i % 3)
        c.strokePath(path: slip, color: rgba(236.0, 237.0, 255.0, (0.22 + 0.30 * forward) * a), lineWidth: mLine(m, 1.9))
    }
    if wave.index < 2 && wave.progress >= 0.42 && wave.progress < 0.95 {
        asukaX1BezelSlam(c, f, g, wave)
    }
}

private func asukaX1ClipOutMap(_ c: DashCanvas, _ f: EVAFrame) {
    // The navigation widget clips its sliding tile to this physical rectangle.
    let glass = evaFramePath(f.screen)
    glass.addRect(evaNavViewportSlot(f).rect)
    c.clipPath(path: glass, evenOdd: true)
}

private func asukaX1RoarScene(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ release: Double) {
    let portrait = evaPortraitRect(f, g, 1.0)
    if portrait.height <= 0.0 {
        evaScene(c, f, g, 1.0)
        return
    }
    let energy = 0.40 + 0.65 * evaEnergy(f)
    let body = asukaX1Pose(portrait, 0.0)
    let mouth = asukaX1MouthCenter(asukaX1FacePose(body, asukaX1ReleaseAt))
    let camera = asukaX1Camera(f, mouth, release, energy)
    if camera != nil {
        c.fillRect(rect: f.screen, color: evaBlack)
    }
    evaScene(c, f, g, 1.0, camera: camera)
    var waves: [AsukaX1Wave] = []
    for i in 0..<asukaX1Pulses.count {
        if let wave = asukaX1Wave(f, body, mouth, release, i, energy) {
            waves.append(wave)
        }
    }
    guard waves.count > 0 else { return }
    c.save()
    c.clipRect(rect: f.screen)
    if f.mapMix > 0.015 {
        asukaX1ClipOutMap(c, f)
    }
    for wave in waves {
        let outer = wave.crestRadius
        let inner = outer - wave.width
        if wave.index == 0 {
            asukaX1Refract(c, f, g, wave, camera, wave.seamRadius, outer, 9.5, 0.085)
            asukaX1Refract(c, f, g, wave, camera, inner, wave.seamRadius, -4.5, 0.042)
        } else if wave.index == 1 {
            let surge = smoothstep((release - 0.14) / 0.035)
            asukaX1Refract(c, f, g, wave, camera, inner, outer, 6.8 * surge, 0.062)
        }
    }
    for wave in waves {
        if wave.index == 0 {
            asukaX1Blast(c, f, g, wave, release)
        }
        asukaX1Wavefront(c, f, g, wave)
    }
    c.restore()
}

private func evaArmor(_ c: DashCanvas, _ name: String, _ pose: AsukaSpritePose, _ nitro: Double) {
    asukaSpriteDraw(c, name, pose)
    c.clearShadow()
    if nitro > 0.0 {
        asukaSpriteDraw(c, name, pose, 0.28 * nitro, true)
    }
}

private func evaUnit01(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect, _ spin: Double, _ nitro: Double) {
    let pose = asukaX1Pose(rect, spin)
    evaLanceWings(c, f, g, pose)
    evaArmor(c, "eva_stage_x1", pose, nitro)
    let energy = evaEnergy(f)
    let pulse = dLerp(energy * (0.73 + 0.15 * dSin(f.ctx.now * 4.2)), 1.0, nitro)
    if nitro > 0.0 {
        asukaSpriteGlow(c, pose, 370.0, 92.0, 50.0, g.secondary, 0.75 * nitro)
        asukaSpriteGlow(c, pose, 79.0, 504.0, 40.0, g.secondary, 0.67 * nitro)
    }
    let elapsed = f.ground?.elapsed ?? 0.0
    let pressure = f.ground?.pressure ?? 0.0
    asukaGroundTreadLip(c, pose, asukaGroundFar, elapsed, pressure)
    asukaGroundTreadLip(c, pose, asukaGroundNear, elapsed, pressure)
    let phase = dRem(elapsed, asukaX1BreathPeriod)
    asukaX1Face(c, pose, phase, energy, g, f.ground?.roarRelease, nitro)
    evaWeaponLight(c, pose, false, pulse)
}

private func evaUnit02(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect, _ spin: Double, _ nitro: Double) {
    let t = f.ctx.now
    let energy = evaEnergy(f)
    let base = asukaSpriteRoot(rect, 670.0, 900.0, 0.0)
    let degrees = spin * 180.0 / DASH_PI
    let breath = 1.0 + 0.006 * dSin(t * 2.0 * DASH_PI / 3.40)
    // Two damped lateral beats inside a 160 ms window, at most once per 4.7 s.
    let window = dClamp(dRem(t, 4.7) / 0.16, 0.0, 1.0)
    let envelope = dSin(window * DASH_PI)
    let shake = mPx(f.ctx.metrics, 0.9) * smoothstep((energy - 0.85) / 0.12) * envelope * dSin(window * 4.0 * DASH_PI)
    let pose = asukaSpriteJoint(base, 335.0, 891.0, degrees, 1.0, breath, shake / base.unit)
    c.setShadow(blur: rect.height * (0.021 + 0.013 * nitro), color: withAlpha(g.primary, 0.82 + 0.18 * nitro))
    evaArmor(c, "eva_stage_x2", pose, nitro)
    let pulse = dLerp(energy * (0.73 + 0.15 * dSin(t * 6.2)), 1.0, nitro)
    let ink = evaGreen
    for i in 0..<evaUnit02Lenses.count {
        let lens = evaUnit02Lenses[i]
        let x = lens.x * pose.w
        let y = lens.y * pose.h
        asukaSpriteGlow(c, pose, x, y, lens.radius * pose.h * (1.32 + 1.10 * nitro), ink, pulse)
        if i == 0 {
            let length = pose.h * 0.094
            let start = asukaSpritePoint(pose, x, y)
            let end = asukaSpritePoint(pose, x - length, y + length * 0.20)
            let ray = DashPath()
            evaStreak(ray, start.x, start.y, end.x - start.x, end.y - start.y, length * pose.unit * 0.087)
            c.fillPath(path: ray, color: withAlpha(ink, 0.63 + 0.30 * pulse))
            c.fillCircle(cx: start.x, cy: start.y, radius: rect.height * 0.0041, color: g.coreWhite)
        }
    }
    evaWeaponLight(c, pose, true, pulse)
}

// Both spark axes originate on the painted blade and follow its axial breathing and rotation.
private func evaWeaponLight(_ c: DashCanvas, _ pose: AsukaSpritePose, _ beast: Bool, _ pulse: Double) {
    let x = beast ? 10.0 : 230.0
    let y = beast ? 544.0 : 8.0
    let length = pose.h * (beast ? 0.134 : 0.088) * (0.65 + 0.55 * pulse)
    let vx = (beast ? -0.978 : 0.39) * length
    let vy = (beast ? 0.209 : -0.92) * length
    let center = asukaSpritePoint(pose, x, y)
    let along = asukaSpritePoint(pose, x + vx, y + vy)
    let across = asukaSpritePoint(pose, x - vy, y + vx)
    let ax = along.x - center.x
    let ay = along.y - center.y
    let bx = across.x - center.x
    let by = across.y - center.y
    let color = beast ? rgba(255.0, 167.0, 52.0) : rgba(255.0, 77.0, 99.0)
    let size = length * pose.unit
    c.drawRadialGlow(cx: center.x, cy: center.y, radius: size * 0.68, innerColor: withAlpha(color, 0.86), outerColor: withAlpha(color, 0.0))
    let star = DashPath()
    let tail = beast ? 0.36 : 0.72
    evaStreak(star, center.x - ax * tail, center.y - ay * tail, ax * 1.45, ay * 1.45, size * 0.085)
    evaStreak(star, center.x - bx * 0.18, center.y - by * 0.18, bx * 0.56, by * 0.56, size * 0.055)
    c.fillPath(path: star, color: rgba(255.0, 244.0, 209.0))
    c.fillCircle(cx: center.x, cy: center.y, radius: size * 0.041, color: rgba(255.0, 248.0, 232.0))
}

// The honeycomb is fixed in cockpit space. Batch cells of similar intensity into eight cached paths.
private func evaHoneycomb() -> [DashPath] {
    var layers: [DashPath] = []
    while layers.count < 8 {
        layers.append(DashPath())
    }
    for col in -12...12 {
        for row in -11...11 {
            let x = toDouble(col) * 33.0
            let y = (toDouble(row) + (col % 2 == 0 ? 0.0 : 0.5)) * 38.105
            let falloff = dMax(0.0, 1.0 - evaDistance(x, y) / 375.0)
            if falloff > 0.0 {
                layers[iClamp(floorInt(8.0 * falloff * falloff), 0, 7)].addPath(evaPolygon(x, y, 22.0, 6, 0.0))
            }
        }
    }
    return layers
}

private let evaCells = evaHoneycomb()

// Authored in a 400-unit square anchored to the original pose. The stage hardware and portrait are drawn above it.
private struct EVAImpact {
    let field: DashPath
    let cuts: DashPath
    let cores: DashPath
}

private func evaStreak(_ p: DashPath, _ x: Double, _ y: Double, _ dx: Double, _ dy: Double, _ half: Double) {
    let k = half / dMax(1.0, evaDistance(dx, dy))
    let nx = -dy * k
    let ny = dx * k
    p.moveTo(x, y)
    p.lineTo(x + dx * 0.28 + nx, y + dy * 0.28 + ny)
    p.lineTo(x + dx, y + dy)
    p.lineTo(x + dx * 0.40 - nx * 0.57, y + dy * 0.40 - ny * 0.57)
    p.close()
}

private func evaLanceField() -> EVAImpact {
    let field = DashPath()
    field.moveTo(-214.0, 248.0)
    field.lineTo(-162.0, 87.0)
    field.lineTo(-170.0, 139.0)
    field.lineTo(-111.0, -45.0)
    field.lineTo(-127.0, -13.0)
    field.lineTo(-45.0, -266.0)
    field.lineTo(-73.0, -109.0)
    field.lineTo(-57.0, -128.0)
    field.lineTo(-117.0, 69.0)
    field.lineTo(-94.0, 38.0)
    field.lineTo(-153.0, 228.0)
    field.close()
    field.moveTo(-11.0, 217.0)
    field.lineTo(97.0, -36.0)
    field.lineTo(82.0, 27.0)
    field.lineTo(188.0, -217.0)
    field.lineTo(145.0, -73.0)
    field.lineTo(165.0, -100.0)
    field.lineTo(45.0, 157.0)
    field.lineTo(59.0, 105.0)
    field.close()
    evaStreak(field, -543.0, -235.0, 392.0, 176.0, 39.0)
    evaStreak(field, -479.0, -142.0, 302.0, 98.0, 17.0)
    evaStreak(field, -439.0, 239.0, 293.0, -124.0, 32.0)
    evaStreak(field, 491.0, -279.0, -352.0, 199.0, 48.0)
    evaStreak(field, 446.0, -155.0, -305.0, 106.0, 27.0)
    evaStreak(field, 399.0, 221.0, -209.0, -128.0, 19.0)
    let cuts = DashPath()
    evaStreak(cuts, -205.0, 209.0, 79.0, -241.0, 8.0)
    evaStreak(cuts, -111.0, -48.0, 62.0, -218.0, 6.0)
    evaStreak(cuts, 64.0, 59.0, 80.0, -189.0, 5.0)
    evaStreak(cuts, 150.0, -86.0, 60.0, -145.0, 3.0)
    evaStreak(cuts, -450.0, -189.0, 201.0, 84.0, 8.5)
    evaStreak(cuts, 429.0, -228.0, -175.0, 94.0, 10.0)
    evaStreak(cuts, -342.0, 200.0, 115.0, -51.0, 6.5)
    let cores = DashPath()
    evaStreak(cores, -186.0, 154.0, 37.0, -117.0, 2.3)
    evaStreak(cores, -87.0, -131.0, 25.0, -90.0, 2.1)
    evaStreak(cores, 108.0, -47.0, 29.0, -69.0, 1.8)
    return EVAImpact(field: field, cuts: cuts, cores: cores)
}

private func evaBladeField() -> EVAImpact {
    let field = DashPath()
    field.moveTo(-408.0, 103.0)
    field.quadTo(-177.0, -15.0, 12.0, -28.0)
    field.quadTo(176.0, -53.0, 338.0, -169.0)
    field.quadTo(246.0, -70.0, 145.0, -24.0)
    field.lineTo(202.0, -43.0)
    field.quadTo(102.0, 2.0, -28.0, 21.0)
    field.lineTo(28.0, 8.0)
    field.quadTo(-153.0, 38.0, -408.0, 103.0)
    field.close()
    field.moveTo(19.0, 219.0)
    field.lineTo(107.0, 55.0)
    field.lineTo(92.0, 97.0)
    field.lineTo(221.0, -155.0)
    field.lineTo(188.0, -63.0)
    field.lineTo(218.0, -98.0)
    field.lineTo(92.0, 141.0)
    field.lineTo(108.0, 91.0)
    field.close()
    evaStreak(field, -532.0, -94.0, 370.0, 93.0, 29.0)
    evaStreak(field, -499.0, -171.0, 318.0, 118.0, 13.0)
    evaStreak(field, -452.0, 233.0, 295.0, -115.0, 34.0)
    evaStreak(field, 483.0, -242.0, -280.0, 109.0, 32.0)
    evaStreak(field, 457.0, 167.0, -314.0, -106.0, 37.0)
    evaStreak(field, 456.0, 220.0, -268.0, -117.0, 13.0)
    let cuts = DashPath()
    cuts.moveTo(-337.0, 78.0)
    cuts.quadTo(-215.0, 29.0, -81.0, 10.0)
    cuts.quadTo(-199.0, 39.0, -337.0, 78.0)
    cuts.close()
    cuts.moveTo(102.0, -27.0)
    cuts.quadTo(214.0, -63.0, 287.0, -125.0)
    cuts.quadTo(203.0, -43.0, 102.0, -27.0)
    cuts.close()
    evaStreak(cuts, 70.0, 150.0, 76.0, -148.0, 6.5)
    evaStreak(cuts, 164.0, -44.0, 49.0, -101.0, 3.6)
    evaStreak(cuts, -470.0, -86.0, 181.0, 50.0, 7.0)
    evaStreak(cuts, -409.0, 211.0, 132.0, -52.0, 6.5)
    evaStreak(cuts, 402.0, 145.0, -163.0, -55.0, 9.0)
    let cores = DashPath()
    evaStreak(cores, -161.0, 28.0, -116.0, 35.0, 2.2)
    evaStreak(cores, 199.0, -63.0, 56.0, -36.0, 2.3)
    evaStreak(cores, 125.0, 44.0, 31.0, -60.0, 2.0)
    return EVAImpact(field: field, cuts: cuts, cores: cores)
}

private let evaLanceImpact = evaLanceField()
private let evaBladeImpact = evaBladeField()

private func evaCutMarks() -> DashPath {
    let path = DashPath()
    for i in 0..<4 {
        let step = toDouble(i) * 12.0
        path.moveTo(-476.0 + step, -208.0)
        path.lineTo(-402.0 + step, -121.0)
        path.moveTo(331.0 + step, -219.0)
        path.lineTo(283.0 + step, -90.0)
        path.moveTo(-350.0 + step, 223.0)
        path.lineTo(-304.0 + step, 124.0)
        path.moveTo(285.0 + step, 158.0)
        path.lineTo(333.0 + step, 82.0)
    }
    return path
}

private let evaImpactCuts = evaCutMarks()

private func evaEnergy(_ f: EVAFrame) -> Double {
    let fx = f.ctx.fx
    return 0.62 + 0.38 * dClamp(0.35 * fx.speedFrac + 0.65 * dMax(fx.loadOutFrac, fx.loadRegenFrac), 0.0, 1.0)
}

private func evaImpactField(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect) {
    guard rect.height > 0.0 else { return }
    let beast = g.kind == AsukaStage.X2
    let art = beast ? evaBladeImpact : evaLanceImpact
    let energy = evaEnergy(f)
    let bright = beast ? rgba(255.0, 61.0, 22.0) : rgba(155.0, 55.0, 255.0)
    let accent = beast ? rgba(255.0, 154.0, 35.0) : rgba(189.0, 255.0, 47.0)
    let unit = rect.height / 400.0
    c.save()
    c.translate(dx: rect.midX, dy: rect.midY)
    c.scale(sx: unit, sy: unit)
    c.save()
    c.clipPath(path: art.field)
    c.fillLinearGradient(rect: DashRect(x: -560.0, y: -292.0, width: 1100.0, height: 560.0),
                         x1: beast ? 294.0 : -167.0, y1: beast ? -152.0 : 190.0,
                         x2: beast ? -325.0 : 1.0, y2: beast ? 88.0 : -240.0,
                         colors: [withAlpha(bright, 0.69), withAlpha(g.bgGlow, 0.84), withAlpha(bright, 0.97), withAlpha(accent, energy)],
                         locations: [0.0, 0.37, 0.67, 1.0])
    c.strokePath(path: evaImpactCuts, color: withAlpha(evaBlack, 0.73), lineWidth: 4.2)
    c.restore()
    c.fillPath(path: art.cuts, color: withAlpha(accent, energy))
    c.fillPath(path: art.cores, color: withAlpha(g.coreWhite, 0.74))
    let sparks = DashPath()
    for i in 0..<13 {
        let phase = dRem(f.ctx.now * (beast ? 0.65 : 0.48) + toDouble(i) * 0.618, 1.0)
        let stretch = dSin(phase * DASH_PI) * energy
        let length = (23.0 + toDouble((i * 17) % 48)) * stretch
        let x = beast ? 320.0 - phase * 650.0 : -262.0 + toDouble((i * 67) % 388) + phase * 112.0
        let y = beast ? -152.0 + toDouble((i * 37) % 238) + phase * 118.0 : 242.0 - phase * 492.0
        evaStreak(sparks, x, y, beast ? -length : length * 0.29, beast ? length * 0.23 : -length,
                        (1.4 + toDouble(i % 3) * 1.1) * stretch)
    }
    c.fillPath(path: sparks, color: withAlpha(accent, 0.80))
    c.restore()
}

// Authored outlines use local engineering coordinates. Rotated hardware projects each
// vertex, so the same paths work on both canvases without a rotating graphics state.
private func evaContour(_ xy: [Double], _ closed: Bool = true, _ angle: Double = 0.0) -> DashPath {
    let path = DashPath()
    let cs = dCos(angle)
    let sn = dSin(angle)
    var i = 0
    while i + 1 < xy.count {
        let x = xy[i] * cs - xy[i + 1] * sn
        let y = xy[i] * sn + xy[i + 1] * cs
        if i == 0 {
            path.moveTo(x, y)
        } else {
            path.lineTo(x, y)
        }
        i += 2
    }
    if closed {
        path.close()
    }
    return path
}

private func evaFramePath(_ box: DashRect) -> DashPath {
    let path = DashPath()
    path.addRect(box)
    return path
}

// Two steel chords, transverse ties and diagonal braces follow the lean of the frame.
private func evaTruss(_ c: DashCanvas, _ x: Double, _ y: Double, _ endX: Double, _ endY: Double,
                            _ width: Double, _ bays: Int, _ ink: DashColor) {
    let face = evaContour([x, y, x + width, y, endX + width, endY, endX, endY])
    c.fillPath(path: face, color: withAlpha(evaBlack, 0.75))
    c.strokePath(path: face, color: withAlpha(ink, 0.60), lineWidth: 1.6)
    let web = DashPath()
    for i in 0..<bays {
        let u = toDouble(i) / toDouble(bays)
        let v = toDouble(i + 1) / toDouble(bays)
        let left = dLerp(x, endX, u)
        let next = dLerp(x, endX, v)
        let row = dLerp(y, endY, u)
        web.moveTo(left, row)
        web.lineTo(left + width, row)
        web.lineTo(next, dLerp(y, endY, v))
    }
    c.strokePath(path: web, color: withAlpha(ink, 0.48), lineWidth: 1.3)
}

private let evaJaw = evaContour([0.0, -10.0, 17.0, -10.0, 29.0, -18.0, 40.0, -13.0, 26.0, -2.0, 17.0, -3.0,
                                             17.0, 3.0, 26.0, 2.0, 40.0, 13.0, 29.0, 18.0, 17.0, 10.0, 0.0, 10.0])
private func evaJawAt(_ c: DashCanvas, _ x: Double, _ y: Double, _ direction: Double, _ travel: Double,
                            _ frame: DashColor, _ pin: DashColor) {
    c.save()
    c.translate(dx: x, dy: y)
    c.scale(sx: direction, sy: 1.0)
    c.fillRect(rect: DashRect(x: -12.0, y: -5.0, width: 18.0 + travel, height: 10.0), color: withAlpha(frame, 0.58))
    c.translate(dx: travel, dy: 0.0)
    c.fillPath(path: evaJaw, color: mixColor(evaBlack, frame, 0.22))
    c.strokePath(path: evaJaw, color: withAlpha(frame, 0.83), lineWidth: 1.5)
    c.fillCircle(cx: 12.0, cy: 0.0, radius: 3.0, color: pin)
    c.restore()
}

private func evaMoonHangar(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ focus: Double) {
    let t = f.ctx.now
    let pulse = 0.5 + 0.5 * dSin(t * 0.83)
    let frost = mixColor(g.primary, g.coreWhite, 0.49)
    let cy = 140.0
    let radius = 130.0
    c.save()
    c.translate(dx: focus, dy: 0.0)
    c.drawRadialGradient(cx: 0.0, cy: cy, radius: radius,
                         colors: [withAlpha(g.primary, 0.11), withAlpha(frost, 0.18 + 0.07 * pulse), withAlpha(frost, 0.36), withAlpha(frost, 0.0)],
                         locations: [0.0, 0.78, 0.986, 1.0])
    c.drawArc(cx: 0.0, cy: cy, radius: radius, startDeg: 0.0, endDeg: 360.0, color: withAlpha(frost, 0.79), lineWidth: 1.6, cap: DashLineCap.butt)
    c.drawArc(cx: 0.0, cy: cy, radius: 102.0, startDeg: 0.0, endDeg: 360.0, color: withAlpha(frost, 0.28), lineWidth: 1.3, cap: DashLineCap.butt)
    let telemetryPhase = 9.0 * f.ctx.fx.speedFrac - 4.0 * f.ctx.fx.loadRegenFrac
    let phase = dRem(t * 4.5 + telemetryPhase, 360.0)
    for side in 0..<2 {
        let start = phase + 180.0 * toDouble(side)
        c.drawArc(cx: 0.0, cy: cy, radius: 139.0, startDeg: start, endDeg: start + 63.0,
                  color: withAlpha(g.secondary, 0.74), lineWidth: 2.0, cap: DashLineCap.butt)
        c.drawArc(cx: 0.0, cy: cy, radius: 123.0, startDeg: -start + 14.0, endDeg: -start + 65.0,
                  color: withAlpha(frost, 0.65), lineWidth: 1.5, cap: DashLineCap.butt)
    }
    let iris = DashPath()
    for i in 0..<6 {
        let a = (dRem(t * 1.08 + telemetryPhase * 0.24, 360.0) + 60.0 * toDouble(i)) * DASH_PI / 180.0
        iris.moveTo(119.0 * dCos(a), cy + 119.0 * dSin(a))
        iris.lineTo(91.0 * dCos(a + 0.31), cy + 91.0 * dSin(a + 0.31))
        iris.lineTo(57.0 * dCos(a + 0.52), cy + 57.0 * dSin(a + 0.52))
    }
    c.strokePath(path: iris, color: withAlpha(frost, 0.28), lineWidth: 1.4)
    c.restore()
    for side in 0..<2 {
        let sign = side == 0 ? -1.0 : 1.0
        let x = sign * 146.0
        evaTruss(c, x - 9.0, 6.0, x - 9.0, 352.0, 18.0, 18, frost)
        evaJawAt(c, x, side == 0 ? 106.0 : 169.0, -sign, 3.0 * pulse + 2.0 * f.ctx.fx.loadOutFrac, frost, g.secondary)
    }
}

private let evaTankDuct = evaContour([155.0, 26.0, 140.0, 46.0, 140.0, 174.0, 124.0, 193.0, 124.0, 271.0], false)
private let evaTankShoulder = evaContour([21.0, 174.0, 48.0, 123.0, 98.0, 71.0, 114.0, 138.0,
                                                      91.0, 213.0, 64.0, 228.0, 77.0, 165.0, 53.0, 179.0], false)

private func evaLCLChamber(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette) {
    let t = f.ctx.now
    let regen = smoothstep((f.ctx.fx.loadRegenFrac - 0.05) / 0.80)
    let flow = mixColor(g.primary, evaGreen, regen)
    let glass = DashRect(x: -123.0, y: 14.0, width: 246.0, height: 331.0)
    c.fillLinearGradient(rect: glass, x1: glass.minX, y1: 0.0, x2: glass.maxX, y2: 0.0,
                         colors: [withAlpha(g.primary, 0.24), withAlpha(g.bgGlow, 0.12), withAlpha(g.primary, 0.07), withAlpha(g.primary, 0.24)],
                         locations: [0.0, 0.16, 0.77, 1.0])
    c.save()
    c.clipRect(rect: glass)
    let drift = (6.0 + 3.0 * f.ctx.fx.speedFrac) * dSin(t * 0.44 + 0.25 * f.ctx.fx.loadOutFrac)
    for i in 0..<4 {
        let x = -197.0 + toDouble(i) * 86.0 + drift
        c.fillPath(path: evaContour([x, 13.0, x + 20.0, 13.0, x + 120.0, 347.0, x + 83.0, 347.0]),
                   color: withAlpha(g.secondary, 0.075 + 0.025 * dSin(t * 0.63 + toDouble(i))))
    }
    for i in 0..<2 {
        let water = DashPath()
        let y = 45.0 + 8.0 * toDouble(i) + 3.0 * dSin(t * 0.70)
        water.moveTo(-124.0, y)
        water.quadTo(-46.0, y + 11.0, 1.0, y + 3.0)
        water.quadTo(75.0, y - 9.0, 124.0, y + 2.0)
        c.strokePath(path: water, color: withAlpha(flow, 0.32 - toDouble(i) * 0.14), lineWidth: 1.5)
    }
    for i in 0..<6 {
        let seed = toDouble(i)
        let rise = dRem(t * 0.082 + seed * 0.618, 1.0)
        let x = (i % 2 == 0 ? -95.0 : 97.0) + 7.0 * dSin(rise * 2.0 * DASH_PI + seed)
        let y = glass.maxY - glass.height * rise
        c.drawArc(cx: x, cy: y, radius: 4.0 + toDouble((i * 3) % 7), startDeg: 0.0, endDeg: 360.0,
                  color: withAlpha(g.secondary, (0.45 + 0.22 * regen) * dSin(rise * DASH_PI)), lineWidth: 1.5, cap: DashLineCap.butt)
    }
    c.restore()
    for side in 0..<2 {
        c.save()
        c.scale(sx: side == 0 ? -1.0 : 1.0, sy: 1.0)
        c.strokePath(path: evaTankShoulder, color: withAlpha(g.primary, 0.26), lineWidth: 1.6)
        c.fillRect(rect: DashRect(x: 120.5, y: 15.0, width: 3.0, height: 329.0), color: withAlpha(g.primary, 0.71))
        c.strokePath(path: evaTankDuct, color: mixColor(evaBlack, g.primary, 0.29), lineWidth: 6.5, join: DashLineJoin.bevel)
        c.strokePath(path: evaTankDuct, color: withAlpha(flow, 0.59 + 0.39 * regen), lineWidth: 2.2, join: DashLineJoin.bevel)
        for i in 0..<3 {
            c.fillRect(rect: DashRect(x: 135.0, y: 85.0 + toDouble(i) * 22.0, width: 10.0, height: 5.5), color: withAlpha(flow, 0.86))
        }
        let ticks = DashPath()
        for i in 0..<20 {
            let y = 42.0 + toDouble(i) * 14.8
            ticks.moveTo(119.0, y)
            ticks.lineTo(i % 4 == 0 ? 109.0 : 114.0, y)
        }
        c.strokePath(path: ticks, color: withAlpha(flow, 0.34 + 0.65 * regen), lineWidth: 1.45)
        if regen > 0.0 {
            let y = 53.0 + 111.0 * dRem(t * 0.55 + toDouble(side) * 0.5, 1.0)
            c.fillRect(rect: DashRect(x: 138.0, y: y, width: 4.0, height: 12.0), color: withAlpha(evaGreen, regen))
        }
        c.restore()
    }
    for i in 0..<2 {
        let y = i == 0 ? 5.0 : 344.0
        let flange = DashRect(x: -133.0, y: y, width: 266.0, height: 10.0)
        c.fillRect(rect: flange, color: mixColor(evaBlack, g.primary, 0.20))
        c.strokePath(path: evaFramePath(flange), color: withAlpha(g.primary, 0.83), lineWidth: 1.7)
        for bolt in 0..<7 {
            c.fillRect(rect: DashRect(x: -125.0 + toDouble(bolt) * 41.0, y: y + 3.0, width: 5.0, height: 4.0), color: g.secondary)
        }
    }
}

private let evaJetPauldron = evaContour([78.0, 40.0, 131.0, 9.0, 148.0, 47.0, 132.0, 220.0, 103.0, 307.0,
                                                      65.0, 332.0, 82.0, 239.0, 67.0, 145.0])
private let evaJetIntake = evaContour([98.0, 51.0, 124.0, 32.0, 115.0, 151.0, 93.0, 141.0])
private let evaJetSeams = evaContour([72.0, 160.0, 107.0, 172.0, 138.0, 144.0, 115.0, 178.0, 81.0, 196.0], false)
private let evaJetEye = evaContour([79.0, 143.0, 104.0, 123.0, 98.0, 138.0])
private let evaHorn = evaContour([-61.0, 76.0, -54.0, 38.0, -29.0, -6.0, -38.0, 36.0, -31.0, 52.0])
private let evaCrown = evaContour([-79.0, 154.0, -93.0, 113.0, -74.0, 60.0, -54.0, 38.0, -31.0, 52.0, 2.0, 45.0,
                                              57.0, 62.0, 78.0, 101.0, 81.0, 138.0, 42.0, 194.0, -19.0, 211.0], false)

private func evaJetBlueprint(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ focus: Double) {
    let out = f.ctx.fx.loadOutFrac
    let flash = 0.47 + out * (0.36 + 0.17 * dSin(f.ctx.now * 6.4))
    c.save()
    c.translate(dx: focus, dy: 0.0)
    c.fillPath(path: evaHorn, color: withAlpha(g.primary, 0.13))
    c.strokePath(path: evaHorn, color: withAlpha(g.primary, 0.79), lineWidth: 1.6)
    c.strokePath(path: evaCrown, color: withAlpha(g.primary, 0.72), lineWidth: 2.0)
    c.restore()
    for side in 0..<2 {
        c.save()
        c.scale(sx: side == 0 ? -1.0 : 1.0, sy: 1.0)
        c.fillPath(path: evaJetPauldron, color: withAlpha(g.primary, 0.11))
        c.strokePath(path: evaJetPauldron, color: withAlpha(g.primary, 0.85), lineWidth: 2.1)
        c.strokePath(path: evaJetSeams, color: withAlpha(g.primary, 0.66), lineWidth: 1.35)
        let vents = DashPath()
        for i in 0..<3 {
            let y = 207.0 + toDouble(i) * 13.0
            let x = 129.0 - toDouble(i) * 2.0
            vents.moveTo(x, y)
            vents.lineTo(x - 26.0, y + 12.0)
        }
        c.strokePath(path: vents, color: withAlpha(g.primary, 0.44), lineWidth: 1.6)
        c.fillPath(path: evaJetIntake, color: withAlpha(g.secondary, flash * 0.20))
        c.strokePath(path: evaJetIntake, color: withAlpha(g.secondary, flash), lineWidth: 1.7)
        c.save()
        c.translate(dx: side == 0 ? -focus : focus, dy: 0.0)
        c.drawRadialGlow(cx: 94.0, cy: 134.0, radius: 13.0, innerColor: withAlpha(g.secondary, flash * 0.34), outerColor: withAlpha(g.secondary, 0.0))
        c.fillPath(path: evaJetEye, color: withAlpha(g.secondary, flash))
        c.strokePath(path: evaContour([92.0, 134.0, 145.0, 100.0], false), color: withAlpha(g.secondary, flash * 0.70), lineWidth: 1.5)
        c.restore()
        let guide = DashPath()
        for i in 0..<5 {
            let y = 199.0 + (toDouble(i) + 1.0 - f.ctx.fx.railPulsePhase) * 23.0
            let x = 163.0 - (y - 192.0) * 0.32
            guide.moveTo(x - 6.0, y + 3.0)
            guide.lineTo(x, y - 4.0)
            guide.lineTo(x + 3.0, y + 6.0)
        }
        c.strokePath(path: guide, color: withAlpha(g.primary, 0.52 + 0.24 * f.ctx.fx.speedFrac), lineWidth: 2.0)
        evaJawAt(c, 150.0, 190.0, -1.0, 9.0 - 7.0 * out, g.primary, g.secondary)
        c.restore()
    }
}

private func evaBrokenRacks(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette) {
    let sway = 1.7 * dSin(f.ctx.now * 2.7) * evaEnergy(f)
    evaTruss(c, -153.0 + sway, 43.0, -113.0, 336.0, 16.0, 14, g.primary)
    evaTruss(c, 138.0 - sway, 53.0, 100.0, 342.0, 16.0, 13, g.primary)
    evaJawAt(c, -143.0, 151.0 - sway, 1.0, 9.0, g.primary, g.danger)
    evaJawAt(c, 139.0, 181.0 + sway, -1.0, 6.0, g.primary, g.danger)
    let broken = evaContour([-96.0, 143.0, -86.0, 137.0, -81.0, 139.0, -87.0, 146.0,
                                   -84.0, 149.0, -91.0, 152.0])
    c.fillPath(path: broken, color: withAlpha(g.secondary, 0.75))
}

// Both layers emerge from the painted pauldrons. The lock graduations follow the
// painted spear from its tip to the near hand, using the same sole pivot as the body.
private func evaLanceWings(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ pose: AsukaSpritePose) {
    let light = evaEnergy(f) * (0.76 + 0.19 * dSin(f.ctx.now * 2.4))
    c.save()
    c.clipRect(rect: f.portraitLane)
    for side in 0..<2 {
        let sign = side == 0 ? -1.0 : 1.0
        let shoulder = asukaSpritePoint(pose, side == 0 ? 196.0 : 396.0, side == 0 ? 362.0 : 291.0)
        let u = pose.unit
        c.save()
        c.translate(dx: shoulder.x, dy: shoulder.y)
        c.scale(sx: sign * u, sy: u)
        let reach = side == 0 ? 285.0 : 358.0
        let lift = side == 0 ? 244.0 : 212.0
        let wing = evaContour([0.0, 0.0, 76.0, -126.0, reach, -lift, reach - 48.0, -lift + 58.0, 133.0, -42.0, 67.0, -45.0])
        c.fillPath(path: wing, color: withAlpha(g.primary, light * 0.38))
        c.strokePath(path: wing, color: withAlpha(g.secondary, light), lineWidth: 4.3)
        let blade = evaContour([14.0, 21.0, 113.0, -36.0, reach - 12.0, -lift + 89.0, 164.0, -19.0, 99.0, -14.0])
        c.fillPath(path: blade, color: withAlpha(g.secondary, light * 0.45))
        c.strokePath(path: blade, color: withAlpha(g.primary, light), lineWidth: 3.5)
        c.restore()
    }
    let ruler = DashPath()
    for i in 0..<22 {
        let u = toDouble(i) / 21.0
        let x = dLerp(211.0, 50.0, u)
        let y = dLerp(20.0, 762.0, u)
        let tick = i % 5 == 0 ? 18.0 : 8.0
        let a = asukaSpritePoint(pose, x, y)
        let b = asukaSpritePoint(pose, x - tick, y - tick * 0.217)
        ruler.moveTo(a.x, a.y)
        ruler.lineTo(b.x, b.y)
    }
    c.strokePath(path: ruler, color: withAlpha(g.danger, 0.69), lineWidth: mLine(f.ctx.metrics, 1.5))
    c.restore()
}

// Each ejected pin has a steel piston, a bevelled case, three vents and a green latch.

private struct AsukaHydraulicPin {
    let x: Double
    let y: Double
    let angle: Double
    let rod: DashPath
    let shell: DashPath
    let bevel: DashPath
    let vents: DashPath
    let latch: DashPath
    let exhaust: DashPath
}

private func evaPin(_ x: Double, _ y: Double, _ angle: Double) -> AsukaHydraulicPin {
    let vents = DashPath()
    for i in 0..<3 {
        let dx = 5.0 + 3.8 * toDouble(i)
        vents.addPath(evaContour([dx, -3.5, dx + 2.0, -3.5, dx - 0.5, 3.5, dx - 2.5, 3.5], true, angle))
    }
    return AsukaHydraulicPin(x: x, y: y, angle: angle,
                             rod: evaContour([-30.0, -2.8, -9.0, -2.8, -9.0, 2.8, -30.0, 2.8], true, angle),
                             shell: evaContour([-12.0, -6.0, 15.0, -6.0, 19.0, -2.0, 19.0, 5.5, -10.0, 5.5, -14.0, 1.0], true, angle),
                             bevel: evaContour([-12.0, -6.0, 15.0, -6.0, 12.0, -3.0, -10.0, -3.0], true, angle), vents: vents,
                             latch: evaContour([-8.0, -2.0, 0.0, -2.0, 0.0, 3.0, -8.0, 3.0], true, angle),
                             exhaust: evaContour([-60.0, -7.0, -29.0, -2.6, -29.0, 2.6, -48.0, 4.0], true, angle))
}

private let evaPins = [evaPin(-114.0, 34.0, -0.52), evaPin(127.0, 29.0, 0.44),
                             evaPin(-128.0, 239.0, -0.26), evaPin(137.0, 97.0, 0.28),
                             evaPin(126.0, 294.0, -0.43)]

private func evaBeastRestraints(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette) {
    let t = f.ctx.now
    let energy = evaEnergy(f)
    evaTruss(c, -152.0, 21.0, -130.0, 106.0, 12.0, 6, g.primary)
    evaTruss(c, 141.0, 220.0, 104.0, 348.0, 15.0, 7, g.primary)
    for i in 0..<evaPins.count {
        let pin = evaPins[i]
        let beat = dSin(t * 3.8 + toDouble(i) * 2.1)
        let drift = (3.8 * beat + 0.65 * dSin(t * 29.0 + toDouble(i))) * energy
        c.save()
        c.translate(dx: pin.x + drift * dCos(pin.angle), dy: pin.y + drift * dSin(pin.angle))
        c.fillPath(path: pin.exhaust, color: withAlpha(g.primary, 0.16 + 0.07 * beat))
        c.fillPath(path: pin.rod, color: mixColor(evaAmber, evaBlack, 0.41))
        c.fillPath(path: pin.shell, color: rgba(54.0, 27.0, 28.0))
        c.strokePath(path: pin.shell, color: g.danger, lineWidth: 1.8)
        c.fillPath(path: pin.bevel, color: withAlpha(g.coreWhite, 0.57))
        c.fillPath(path: pin.vents, color: withAlpha(evaAmber, 0.87))
        c.fillPath(path: pin.latch, color: g.secondary)
        c.restore()
    }
    for i in 0..<4 {
        let sign = i % 2 == 0 ? -1.0 : 1.0
        let y = 96.0 + 56.0 * toDouble(i)
        let arc = DashPath()
        for j in 0...6 {
            let step = toDouble(j)
            let zig = (j % 2 == 0 ? -1.0 : 1.0) * (7.0 + 3.6 * dSin(t * 25.0 + step + toDouble(i)))
            let x = sign * (151.0 - 13.0 * step)
            let py = y + step * 2.6 + zig
            if j == 0 {
                arc.moveTo(x, py)
            } else {
                arc.lineTo(x, py)
            }
        }
        let flash = energy * (0.68 + 0.29 * dSin(t * 29.0 + 2.3 * toDouble(i)))
        c.strokePath(path: arc, color: withAlpha(g.secondary, flash * 0.31), lineWidth: 5.3, join: DashLineJoin.bevel)
        c.strokePath(path: arc, color: withAlpha(g.secondary, flash), lineWidth: 2.2)
    }
}

private func evaStageHardware(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ portrait: DashRect) {
    // D's original reticle stays on its original full-screen background plane.
    guard g.kind != AsukaStage.D && portrait.height > 0.0 else { return }
    let lane = f.portraitLane
    let bottom = dMin(f.footerY, lane.maxY)
    let unit = dMin(lane.width / 320.0, (bottom - lane.minY) / 360.0)
    guard unit > 0.0 else { return }
    c.save()
    c.clipRect(rect: lane)
    let cx = dClamp(portrait.midX, lane.minX + 160.0 * unit, lane.maxX - 160.0 * unit)
    c.translate(dx: cx, dy: (lane.minY + bottom - 360.0 * unit) * 0.5)
    c.scale(sx: unit, sy: unit)
    let focus = dClamp((portrait.midX - cx) / unit + 5.0, -26.0, 27.0)
    switch g.kind {
    case AsukaStage.A: evaMoonHangar(c, f, g, focus)
    case AsukaStage.E: evaLCLChamber(c, f, g)
    case AsukaStage.S: evaJetBlueprint(c, f, g, focus)
    case AsukaStage.X1: evaBrokenRacks(c, f, g)
    default: evaBeastRestraints(c, f, g)
    }
    c.restore()
}

private func evaBackdrop(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ rect: DashRect, _ lite: Bool) {
    let centerX = rect.midX
    let mech = g.kind == AsukaStage.X1 || g.kind == AsukaStage.X2
    let m = f.ctx.metrics
    let t = f.ctx.now
    let w = f.screen.width
    let h = f.screen.height
    let sport = g.kind == AsukaStage.S
    let alert = sport || g.kind == AsukaStage.X2
    c.fillRect(rect: f.screen, color: evaBlack)
    if sport {
        let pulse = 0.60 + 0.08 * dSin(t * 2.8)
        c.drawRadialGradient(cx: centerX, cy: f.heroY, radius: mPx(m, 455.0),
                             colors: [withAlpha(g.bgGlow, pulse), withAlpha(g.bgGlow, pulse * 0.35), withAlpha(evaBlack, 0.0)],
                             locations: [0.0, 0.52, 1.0])
    } else {
        c.drawRadialGradient(cx: centerX, cy: f.heroY, radius: mPx(m, 470.0),
                             colors: [withAlpha(g.bgGlow, 0.72 + 0.08 * dSin(t * 2.8)), withAlpha(g.bgGlow, 0.42), withAlpha(g.bgGlow, 0.0)],
                             locations: [0.0, 0.48, 1.0])
    }
    if alert {
        let edge = mWx(m, 145.0)
        let edgeAlpha = sport ? 0.14 + 0.04 * dSin(t * 6.5) : 0.20 + 0.08 * dSin(t * 4.0)
        let glow = withAlpha(g.danger, edgeAlpha)
        let clear = withAlpha(g.danger, 0.0)
        c.fillLinearGradient(rect: DashRect(x: 0.0, y: 0.0, width: edge, height: h),
                             x1: 0.0, y1: 0.0, x2: edge, y2: 0.0, colors: [glow, clear])
        c.fillLinearGradient(rect: DashRect(x: w - edge, y: 0.0, width: edge, height: h),
                             x1: w - edge, y1: 0.0, x2: w, y2: 0.0, colors: [clear, glow])
    }
    if lite {
        return
    }
    let grid = DashPath()
    let step = mPx(m, 32.0)
    var x = 0.0
    while x <= w {
        grid.moveTo(x, 0.0)
        grid.lineTo(x, h)
        x += step
    }
    var y = 0.0
    while y <= h {
        grid.moveTo(0.0, y)
        grid.lineTo(w, y)
        y += step
    }
    let gridAlpha = (0.048 + 0.02 * dSin(t * 1.3)) * (g.kind == AsukaStage.D ? 1.0 : 0.35)
    c.strokePath(path: grid, color: withAlpha(g.secondary, gridAlpha), lineWidth: mPx(m, 0.85))
    if mech {
        evaImpactField(c, f, g, rect)
    } else if sport {
        for i in 0..<3 {
            let span = w + h
            let bx = dRem(t * mPx(m, 14.0) + (f.ctx.fx.warpPhase + toDouble(i)) * span / 3.0, span) - h * 0.55
            let bw = mPx(m, 38.0)
            c.drawLine(x1: bx, y1: h, x2: bx + h * 0.62, y2: 0.0, color: withAlpha(g.primary, 0.085), width: bw)
        }
    }
    if g.kind == AsukaStage.D {
        c.save()
        c.translate(dx: centerX, dy: f.heroY)
        c.scale(sx: m.geomScale, sy: m.geomScale)
        for i in 0..<8 {
            c.strokePath(path: evaCells[i], color: withAlpha(g.primary, 0.032 + toDouble(i) * 0.026), lineWidth: 0.92)
        }
        evaReticle(c, g, t, m)
        c.restore()
    }
    if mech {
        let deckLeft = f.deck.midX < f.pocket.midX
        let leftEnd = (deckLeft ? f.deck.maxX : f.pocket.maxX) + mWx(m, 27.0)
        let rightStart = (deckLeft ? f.pocket.minX : f.deck.minX) - mWx(m, 27.0)
        let ink = withAlpha(evaBlack, 0.70)
        let middle = withAlpha(evaBlack, 0.45)
        let clear = withAlpha(evaBlack, 0.0)
        c.fillLinearGradient(rect: DashRect(x: 0.0, y: 0.0, width: leftEnd, height: h),
                             x1: 0.0, y1: 0.0, x2: leftEnd, y2: 0.0, colors: [ink, middle, clear], locations: [0.0, 0.60, 1.0])
        c.fillLinearGradient(rect: DashRect(x: rightStart, y: 0.0, width: w - rightStart, height: h),
                             x1: rightStart, y1: 0.0, x2: w, y2: 0.0, colors: [clear, middle, ink], locations: [0.0, 0.38, 1.0])
    }
    if g.kind == AsukaStage.A || g.kind == AsukaStage.E {
        let line = mLine(m, g.kind == AsukaStage.A ? 1.4 : 2.6)
        for edge in 0..<2 {
            let y = edge == 0 ? 0.0 : h - line
            let track = DashRect(x: 0.0, y: y, width: w, height: line)
            if g.kind == AsukaStage.A {
                c.fillRect(rect: track, color: withAlpha(g.primary, 0.64 + 0.10 * dSin(t * 0.8)))
            } else {
                let pitch = mWx(m, 34.0)
                var x = -pitch + dRem(t * mWx(m, 8.0), pitch)
                if edge == 1 {
                    x = -pitch - x
                }
                c.fillRect(rect: track, color: withAlpha(g.primary, 0.22))
                while x < w {
                    c.fillRect(rect: DashRect(x: x, y: y, width: pitch * 0.74, height: line), color: withAlpha(g.primary, 0.84))
                    x += pitch
                }
            }
        }
        return
    }
    let rail = mHy(m, mech ? 9.5 : (alert ? 7.0 : 5.5))
    let rate = g.kind == AsukaStage.X2 ? 76.0 : (alert ? 48.0 : 22.0)
    let scroll = mWx(m, t * rate)
    evaStripe(c, DashRect(x: 0.0, y: 0.0, width: w, height: rail), withAlpha(g.primary, 0.88), mWx(m, 18.0), scroll)
    evaStripe(c, DashRect(x: 0.0, y: h - rail, width: w, height: rail), withAlpha(g.primary, 0.90), mWx(m, 18.0), -scroll)
    if mech {
        let accent = g.kind == AsukaStage.X2 ? g.danger : g.secondary
        let corner = w * 0.24
        evaStripe(c, DashRect(x: 0.0, y: 0.0, width: corner, height: rail), accent, mWx(m, 18.0), scroll)
        evaStripe(c, DashRect(x: w - corner, y: h - rail, width: corner, height: rail), accent, mWx(m, 18.0), -scroll)
    }
}

private func evaReticle(_ c: DashCanvas, _ g: AsukaStagePalette, _ t: Double, _ m: DashScaleMetrics) {
    let rot = dRem(t * 0.50, 2.0 * DASH_PI)
    let sweep = dRem(t * (0.50 * 2.2 + 0.55), 2.0 * DASH_PI)
    for i in 0..<18 {
        let a = sweep - toDouble(i) * 0.048
        let tri = DashPath()
        tri.moveTo(0.0, 0.0)
        tri.lineTo(176.0 * dCos(a), 176.0 * dSin(a))
        tri.lineTo(176.0 * dCos(a - 0.049), 176.0 * dSin(a - 0.049))
        tri.close()
        c.fillPath(path: tri, color: withAlpha(g.secondary, 0.14 * (1.0 - toDouble(i) / 18.0)))
    }
    c.drawLine(x1: 0.0, y1: 0.0, x2: 180.0 * dCos(sweep), y2: 180.0 * dSin(sweep),
               color: withAlpha(g.secondary, 0.59), width: mLine(m, 1.6) / m.geomScale)
    let ticks = DashPath()
    for i in 0..<72 {
        let a = rot + toDouble(i) * DASH_PI / 36.0
        let r = i % 6 == 0 ? 173.0 : 181.0
        ticks.moveTo(r * dCos(a), r * dSin(a))
        ticks.lineTo(186.0 * dCos(a), 186.0 * dSin(a))
    }
    c.strokePath(path: ticks, color: withAlpha(g.primary, 0.64), lineWidth: mLine(m, 1.6) / m.geomScale)
    for i in 0..<4 {
        let angle = -rot * 0.65 * 180.0 / DASH_PI + 90.0 * toDouble(i)
        c.drawArc(cx: 0.0, cy: 0.0, radius: 196.0, startDeg: angle, endDeg: angle + 52.0,
                  color: withAlpha(g.primary, 0.22), lineWidth: 10.0, cap: DashLineCap.butt)
        c.drawArc(cx: 0.0, cy: 0.0, radius: 196.0, startDeg: angle, endDeg: angle + 52.0,
                  color: withAlpha(g.primary, 0.86), lineWidth: 4.4, cap: DashLineCap.butt)
    }
    let outer = evaPolygon(0.0, 0.0, 168.0, 8, rot + DASH_PI / 8.0)
    c.strokePath(path: outer, color: withAlpha(g.primary, 0.30), lineWidth: 11.5)
    c.strokePath(path: outer, color: withAlpha(g.primary, 0.98), lineWidth: 3.8)
    c.strokePath(path: outer, color: withAlpha(g.coreWhite, 0.92), lineWidth: 1.65)
    let innerOct = evaPolygon(0.0, 0.0, 150.0, 8, -rot * 0.73)
    c.strokePath(path: innerOct, color: withAlpha(g.secondary, 0.22), lineWidth: 6.0)
    c.strokePath(path: innerOct, color: withAlpha(g.secondary, 0.86), lineWidth: 2.3)
}

private func evaSignalColor(_ g: AsukaStagePalette, _ frac: Double) -> DashColor {
    return frac > 0.78 ? g.danger : (frac > 0.44 ? g.primary : g.secondary)
}

// Glass reservoirs share a continuous fluid surface. The last bright edge always
// ends at the signal value, including the empty and fully charged endpoints.
private func evaReservoir(_ c: DashCanvas, _ m: DashScaleMetrics, _ box: DashRect, _ fraction: Double,
                                _ ink: DashColor, _ surface: DashColor, _ ticks: Int, _ bevel: Double, _ alpha: Double, _ tickDepth: Double = 0.48) {
    let x = box.x
    let y = box.y
    let end = box.maxX
    let base = box.maxY
    let tube = evaContour([x + bevel, y, end - bevel, y, end, y + bevel, end, base - bevel,
                                end - bevel, base, x + bevel, base, x, base - bevel, x, y + bevel])
    c.fillPath(path: tube, color: withAlpha(ink, 0.10 * alpha))
    c.save()
    c.clipPath(path: tube)
    let line = mLine(m, 1.5)
    let fluid = box.insetBy(dx: line * 1.6, dy: line * 1.6)
    let w = dMax(0.0, fluid.width * dClamp(fraction, 0.0, 1.0))
    if w > 0.0 && fluid.height > 0.0 {
        let fill = DashRect(x: fluid.x, y: fluid.y, width: w, height: fluid.height)
        c.fillLinearGradient(rect: fill, x1: fill.x, y1: fill.midY, x2: fill.maxX, y2: fill.midY,
                             colors: [withAlpha(ink, 0.42 * alpha), withAlpha(ink, 0.90 * alpha), withAlpha(surface, alpha)], locations: [0.0, 0.84, 1.0])
    }
    let scale = DashPath()
    for i in 0..<ticks {
        let tx = x + box.width * toDouble(i + 1) / toDouble(ticks + 1)
        scale.moveTo(tx, y + line)
        scale.lineTo(tx, y + box.height * tickDepth)
    }
    c.strokePath(path: scale, color: withAlpha(surface, 0.74 * alpha), lineWidth: line)
    c.restore()
    c.strokePath(path: tube, color: withAlpha(ink, 0.76 * alpha), lineWidth: line)
}

private func evaDiamond(_ x: Double, _ y: Double, _ rx: Double, _ ry: Double) -> DashPath {
    return evaContour([x - rx, y, x, y - ry, x + rx, y, x, y + ry])
}

private func evaHeaderTrack(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect,
                                  _ sync: Double, _ alpha: Double) {
    let m = f.ctx.metrics
    let line = mLine(m, 1.5)
    let y = box.y
    let h = box.height
    if g.kind == AsukaStage.A {
        let scale = DashPath()
        scale.moveTo(box.x, box.maxY)
        scale.lineTo(box.maxX, box.maxY)
        for i in 0...24 {
            let tx = box.x + toDouble(i) * box.width / 24.0
            scale.moveTo(tx, box.maxY)
            scale.lineTo(tx, box.maxY - h * (i % 6 == 0 ? 0.82 : 0.38))
        }
        c.strokePath(path: scale, color: withAlpha(g.primary, 0.83 * alpha), lineWidth: line)
        let radius = h * 0.39
        c.fillPath(path: evaDiamond(box.x + radius + sync * (box.width - 2.0 * radius), box.maxY, radius, radius),
                   color: withAlpha(g.secondary, alpha))
        return
    }
    if g.kind == AsukaStage.E {
        evaReservoir(c, m, box, sync, g.primary, g.coreWhite, 0, h * 0.35, alpha)
        return
    }
    let step = box.width / 18.0
    for i in 0..<18 {
        let x = box.x + toDouble(i) * step
        let frac = toDouble(i) / 18.0
        let lit = i < roundInt(sync * 18.0)
        let tile: DashPath
        let color: DashColor
        if g.kind == AsukaStage.S {
            tile = evaContour([x, y, x + step * 0.55, y, x + step * 0.95, y + h * 0.48, x + step * 0.54, y + h,
                                     x, y + h, x + step * 0.39, y + h * 0.48])
            color = i < 9 ? g.primary : (i < 15 ? g.secondary : g.danger)
        } else if g.kind == AsukaStage.X1 {
            let top = y - (i >= 14 ? h * (0.16 + 0.12 * toDouble(i - 14)) : 0.0)
            tile = evaContour([x, y + h, x + step * 0.45, top, x + step * 0.97, top, x + step * 0.54, y + h])
            color = i >= 14 ? g.secondary : (i >= 10 ? g.danger : g.primary)
        } else if g.kind == AsukaStage.X2 {
            let tooth = h * (0.60 + 0.19 * toDouble((i * 5) % 4))
            tile = evaContour([x, y + h, x + step * 0.54, y + h - tooth, x + step * 0.98, y + h - tooth,
                                     x + step * 0.66, y + h * 0.74, x + step * 0.43, y + h * 0.67, x + step * 0.37, y + h])
            color = i < 9 ? g.primary : (i < 15 ? g.danger : g.secondary)
        } else {
            tile = evaContour([x + step * 0.26, y, x + step * 0.94, y, x + step * 0.68, y + h, x, y + h])
            color = evaSignalColor(g, frac)
        }
        let idle = g.kind == AsukaStage.D ? withAlpha(g.primary, 0.16 * alpha) : withAlpha(color, 0.18 * alpha)
        c.fillPath(path: tile, color: lit ? withAlpha(color, 0.96 * alpha) : idle)
    }
}

private func evaOpticalArc(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ x: Double, _ y: Double, _ r: Double) {
    let m = f.ctx.metrics
    let line = mLine(m, 1.55)
    for rail in 0..<2 {
        c.drawArc(cx: x, cy: y, radius: r * (rail == 0 ? 1.0 : 0.925), startDeg: 138.0, endDeg: 222.0,
                  color: withAlpha(g.primary, rail == 0 ? 0.88 : 0.48), lineWidth: line, cap: DashLineCap.butt)
    }
    let ticks = DashPath()
    for i in 0...24 {
        let angle = (138.0 + 84.0 * toDouble(i) / 24.0) * DASH_PI / 180.0
        let inner = r * (i % 6 == 0 ? 0.87 : 0.925)
        ticks.moveTo(x + r * dCos(angle), y + r * dSin(angle))
        ticks.lineTo(x + inner * dCos(angle), y + inner * dSin(angle))
    }
    c.strokePath(path: ticks, color: withAlpha(g.primary, 0.72), lineWidth: line)
    let a = (180.0 + 42.0 * (f.ctx.fx.loadOutFrac - f.ctx.fx.loadRegenFrac)) * DASH_PI / 180.0
    let size = dMax(line * 2.5, r * 0.044)
    c.fillPath(path: evaDiamond(x + r * dCos(a), y + r * dSin(a), size, size), color: g.secondary)
}

private func evaFluidColumn(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect) {
    let m = f.ctx.metrics
    let line = mLine(m, 1.6)
    let tube = box.insetBy(dx: box.width * 0.23, dy: box.height * 0.085)
    c.fillRect(rect: tube, color: withAlpha(g.primary, 0.10))
    c.strokePath(path: evaFramePath(tube), color: withAlpha(g.primary, 0.82), lineWidth: line)
    let inside = tube.insetBy(dx: line * 1.4, dy: line)
    for half in 0..<2 {
        let regen = half == 1
        let ink = regen ? evaGreen : g.primary
        let h = inside.height * 0.5 * (regen ? f.ctx.fx.loadRegenFrac : f.ctx.fx.loadOutFrac)
        if h > 0.0 {
            let liquid = DashRect(x: inside.x, y: regen ? inside.midY : inside.midY - h, width: inside.width, height: h)
            let meniscus = regen ? liquid.maxY : liquid.minY
            c.fillLinearGradient(rect: liquid, x1: liquid.x, y1: inside.midY, x2: liquid.x, y2: meniscus,
                                 colors: [withAlpha(ink, 0.47), ink, g.coreWhite], locations: [0.0, 0.90, 1.0])
            c.save()
            c.clipRect(rect: liquid)
            for i in 0..<3 {
                let u = dRem(f.ctx.now * 0.43 + toDouble(i) * 0.38, 1.0)
                let bubbleY = regen ? liquid.y + h * u : liquid.maxY - h * u
                c.fillCircle(cx: liquid.x + liquid.width * (0.27 + 0.22 * toDouble(i)), cy: bubbleY,
                             radius: dMax(0.8, liquid.width * 0.09), color: withAlpha(g.coreWhite, 0.84))
            }
            c.restore()
        }
        let capY = regen ? tube.maxY : tube.minY
        c.fillRect(rect: DashRect(x: box.x + line, y: capY - line, width: box.width - 2.0 * line, height: 2.0 * line), color: ink)
    }
    let scale = DashPath()
    for i in 1..<10 {
        let y = tube.y + tube.height * toDouble(i) / 10.0
        scale.moveTo(i == 5 ? box.x : tube.maxX, y)
        scale.lineTo(i == 5 ? box.maxX : tube.maxX + box.width * 0.14, y)
    }
    c.strokePath(path: scale, color: withAlpha(g.secondary, 0.87), lineWidth: line)
    let pt = dMin(mSp(m, 10.0), box.height * 0.13)
    evaLabel(c, "OUT", box.midX, tube.minY - pt * 0.85, pt, g.primary, DashTextAlign.center)
    evaLabel(c, "RGN", box.midX, tube.maxY + pt * 0.85, pt, evaGreen, DashTextAlign.center)
}

private func evaPowerLadder(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect) {
    let fx = f.ctx.fx
    let regen = fx.loadRegenFrac > fx.loadOutFrac
    let load = dMax(fx.loadOutFrac, fx.loadRegenFrac)
    let jet = g.kind == AsukaStage.S
    let wing = g.kind == AsukaStage.X1
    let steps = jet ? 14 : 17
    let pitch = box.height / toDouble(steps)
    let width = box.width
    let ridge = DashPath()
    for i in 0..<steps {
        let u = toDouble(i) / toDouble(steps - 1)
        let y = box.maxY - (toDouble(i) + 1.0) * pitch
        let color = regen ? evaGreen : (u < 0.64 ? g.primary : (wing ? g.secondary : (jet ? g.secondary : g.danger)))
        let lit = (regen ? steps - 1 - i : i) < roundInt(load * toDouble(steps))
        let ink = withAlpha(color, lit ? 0.98 : 0.26)
        if jet {
            let w = width * (i % 3 == 0 ? 0.67 : 0.42)
            c.fillRect(rect: DashRect(x: box.x, y: y + pitch * 0.18, width: w, height: pitch * 0.52), color: ink)
        } else if wing {
            let x = box.x + width * (0.12 + 0.41 * dAbs(2.0 * u - 1.0))
            let band = evaContour([x, y + pitch * 0.75, x + width * 0.09, y, x + width * 0.60, y, x + width * 0.48, y + pitch * 0.75])
            c.fillPath(path: band, color: ink)
            if i == 0 {
                ridge.moveTo(x - width * 0.12, y)
            } else {
                ridge.lineTo(x - width * 0.12, y)
            }
        } else {
            let x = box.x + width * (0.04 + 0.09 * toDouble((i * 5) % 4))
            let reach = width * (0.60 + 0.13 * toDouble((i * 7) % 3))
            let slash = evaContour([x, y + pitch * 0.86, x + reach * 0.18, y + pitch * 0.26, x + reach, y - pitch * 0.22,
                                        x + reach * 0.71, y + pitch * 0.47, x + reach * 0.32, y + pitch * 0.69])
            c.fillPath(path: slash, color: ink)
        }
    }
    if jet {
        let y = box.maxY - (regen ? 1.0 - load : load) * (box.height - pitch) - pitch * 0.5
        let x = box.x + width * 0.70
        c.fillPath(path: evaContour([x, y - pitch * 0.48, x + width * 0.24, y, x, y + pitch * 0.48]), color: regen ? evaGreen : g.secondary)
    } else if wing {
        c.strokePath(path: ridge, color: withAlpha(g.secondary, 0.84), lineWidth: mLine(f.ctx.metrics, 1.6))
    }
}

private func evaJetBrackets(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ left: Double, _ right: Double,
                                  _ top: Double, _ bottom: Double) {
    let inset = dMin((bottom - top) * 0.11, mPx(f.ctx.metrics, 9.0))
    let brackets = evaContour([left + inset, top, left, top + inset, left, bottom - inset, left + inset, bottom], false)
    brackets.addPath(evaContour([right - inset, top, right, top + inset, right, bottom - inset, right - inset, bottom], false))
    c.strokePath(path: brackets, color: withAlpha(g.primary, 0.89), lineWidth: mLine(f.ctx.metrics, 2.2))
    let ticks = DashPath()
    for i in 1..<6 {
        let y = top + (bottom - top) * toDouble(i) / 6.0
        ticks.moveTo(right - inset * 0.52, y)
        ticks.lineTo(right, y)
    }
    c.strokePath(path: ticks, color: g.secondary, lineWidth: mLine(f.ctx.metrics, 1.5))
}

private func evaHeader(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ sync: Double) {
    let m = f.ctx.metrics
    let alpha = g.kind == AsukaStage.D ? 1.0 - f.mapMix : 1.0 - smoothstep(f.mapMix / 0.32)
    guard alpha > 0.05 else { return }
    let barY = box.y + mHy(m, 10.0)
    let titleY = box.y + mHy(m, 44.0)
    let step = box.width * 0.0535
    let bar = DashRect(x: box.x, y: barY, width: step * 18.0, height: mHy(m, 16.0))
    evaHeaderTrack(c, f, g, bar, sync, alpha)
    let mark = DashRect(x: box.x, y: titleY - mHy(m, 8.0), width: box.width * 0.142, height: mHy(m, 16.0))
    if g.kind == AsukaStage.A {
        c.fillPath(path: evaDiamond(mark.midX, mark.midY, mark.height * 0.23, mark.height * 0.23), color: withAlpha(g.secondary, alpha))
    } else if g.kind == AsukaStage.E {
        let wave = DashPath()
        for i in 0..<2 {
            let y = mark.midY + mark.height * (toDouble(i) - 0.5) * 0.36
            wave.moveTo(mark.x + mark.width * 0.19, y)
            wave.quadTo(mark.midX, y - mark.height * 0.42, mark.midX, y)
            wave.quadTo(mark.midX + mark.width * 0.13, y + mark.height * 0.26, mark.maxX - mark.width * 0.10, y)
        }
        c.strokePath(path: wave, color: withAlpha(g.primary, alpha), lineWidth: mLine(m, 1.9))
    } else {
        evaStripe(c, mark, withAlpha(g.primary, 0.96 * alpha), mWx(m, 9.0), mWx(m, f.ctx.now * 24.0))
    }
    let titleSize = dMin(mSp(m, 19.0), box.width * 0.072)
    // Keep the upright Mincho terminals and open counters legible at instrument size.
    c.save()
    c.translate(dx: box.x + box.width * 0.175, dy: titleY - titleSize * 0.5)
    c.scale(sx: titleSize / 96.0, sy: titleSize / 96.0)
    c.fillPath(path: g.nameplate, color: withAlpha(g.primary, alpha))
    c.restore()
    evaLabel(c, "// \(g.engTag)", box.x + box.width * 0.56, titleY, dMin(mSp(m, 17.5), box.width * 0.064),
                   withAlpha(g.secondary, alpha))
}

private func evaDriveDeck(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ lite: Bool) {
    let m = f.ctx.metrics
    let fx = f.ctx.fx
    let sync = dClamp(g.syncBase * 0.78 + 0.18 * fx.speedFrac + 0.19 * fx.loadOutFrac, 0.0, 1.0)
    if lite {
        let barY = box.y + mHy(m, 18.0)
        c.drawLine(x1: box.x, y1: barY, x2: box.x + box.width * sync, y2: barY, color: g.primary, width: mLine(m, 2.4))
    } else {
        evaHeader(c, f, g, box, sync)
    }
    let scale = dMin(box.width / 270.0, f.deck.height / 370.0)
    let arcR = 152.0 * scale * dLerp(1.0, 0.59, f.mapMix)
    let arcX = box.x + box.width * dLerp(162.0 / 270.0, 0.44, f.mapMix)
    let arcY = box.y + box.height * 0.438
    let cx = box.x + box.width * dLerp(158.0 / 270.0, 0.54, f.mapMix)
    let speed = fmt0(dMax(0.0, f.ctx.s.speedKmh))
    let base = strLen(speed) >= 3 ? 104.0 : 124.0
    let cy = arcY - mHy(m, 16.0) * (1.0 - f.mapMix)
    let wide = strLen(speed) >= 3 ? 0.96 : 1.08
    let gaugeW = box.width * dLerp(0.145, 0.10, f.mapMix)
    let gaugeH = dMin(176.0 * scale * dLerp(1.0, 0.59, f.mapMix), box.height * 0.79)
    let gauge = DashRect(x: box.x + box.width * 0.035, y: arcY - gaugeH * 0.5, width: gaugeW, height: gaugeH)
    let edge = mLine(m, 2.4)
    let bracketL = gauge.maxX + edge
    let bracketR = box.maxX - edge
    var pt = dMin(mSp(m, base), dMin(box.height * 0.64, box.width / (0.72 * toDouble(strLen(speed)))))
    if !lite {
        if g.kind == AsukaStage.A {
            evaOpticalArc(c, f, g, arcX, arcY, arcR)
        } else if g.kind == AsukaStage.D {
            evaLoadArc(c, f, g, arcX, arcY, arcR)
        } else if g.kind == AsukaStage.E {
            evaFluidColumn(c, f, g, gauge)
        } else {
            evaPowerLadder(c, f, g, gauge)
        }
    }
    if g.kind == AsukaStage.S {
        let room = 2.0 * (dMin(cx - bracketL, bracketR - cx) - 3.0 * edge)
        pt = dMin(pt, room / (0.68 * wide * toDouble(strLen(speed))))
    }
    let readY = dMin(box.maxY - mHy(m, 16.0), cy + pt * 0.62)
    if !lite && g.kind == AsukaStage.S {
        let bracketTop = dMax(box.y + edge, cy - pt * 0.52)
        let bracketBottom = dMin(box.maxY - edge, readY + mSp(m, 15.0))
        evaJetBrackets(c, f, g, bracketL, bracketR, bracketTop, bracketBottom)
    }
    c.save()
    c.translate(dx: cx, dy: cy)
    c.scale(sx: wide, sy: 1.0)
    if !lite {
        c.drawText(text: "88", x: 0.0, y: 0.0, size: pt, weight: DashFontWeight.heavy, color: withAlpha(g.primary, 0.08),
                   align: DashTextAlign.center, monoDigits: true)
        if g.kind == AsukaStage.S || g.kind == AsukaStage.X1 || g.kind == AsukaStage.X2 {
            let shift = mPx(m, 3.2)
            c.drawText(text: speed, x: -shift, y: 0.0, size: pt, weight: DashFontWeight.heavy, color: withAlpha(g.danger, 0.62),
                       align: DashTextAlign.center, monoDigits: true)
            c.drawText(text: speed, x: shift, y: 0.0, size: pt, weight: DashFontWeight.heavy, color: withAlpha(g.secondary, 0.55),
                       align: DashTextAlign.center, monoDigits: true)
        }
    }
    c.drawText(text: speed, x: 0.0, y: 0.0, size: pt, weight: DashFontWeight.heavy, color: g.coreWhite,
               align: DashTextAlign.center, monoDigits: true, glowColor: withAlpha(g.primary, 0.78))
    c.restore()
    evaLoadText(c, f, g, cx, readY, lite)
    if !lite && f.mapMix < 0.12 {
        evaAuxiliary(c, f, g, box, sync, 1.0 - f.mapMix / 0.12)
    }
}

private func evaLoadArc(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ x: Double, _ y: Double, _ outer: Double) {
    let fx = f.ctx.fx
    let regen = fx.loadRegenFrac > fx.loadOutFrac
    let lit = roundInt(dMax(fx.loadOutFrac, fx.loadRegenFrac) * 24.0)
    c.drawArc(cx: x, cy: y, radius: outer * 158.0 / 152.0, startDeg: 134.5, endDeg: 225.5,
              color: withAlpha(g.primary, 0.40), lineWidth: mLine(f.ctx.metrics, 1.5), cap: DashLineCap.butt)
    let inner = outer * 129.0 / 152.0
    for i in 0..<24 {
        let a = 2.35 + 1.58 * toDouble(i) / 24.0 + 0.008
        let b = a + 1.58 / 24.0 - 0.016
        let p = DashPath()
        p.moveTo(x + outer * dCos(a), y + outer * dSin(a))
        p.lineTo(x + outer * dCos(b), y + outer * dSin(b))
        p.lineTo(x + inner * dCos(b), y + inner * dSin(b))
        p.lineTo(x + inner * dCos(a), y + inner * dSin(a))
        p.close()
        let color = regen ? evaGreen : evaSignalColor(g, toDouble(i) / 24.0)
        let on = regen ? 23 - i < lit : i < lit
        c.fillPath(path: p, color: on ? withAlpha(color, 0.96) : withAlpha(g.primary, 0.18))
    }
}

private func evaReadoutShade(_ c: DashCanvas, _ x: Double, _ y: Double, _ rx: Double, _ ry: Double) {
    guard rx > 0.0 && ry > 0.0 else { return }
    c.save()
    c.translate(dx: x, dy: y)
    c.scale(sx: rx, sy: ry)
    c.drawRadialGradient(cx: 0.0, cy: 0.0, radius: 1.0,
                         colors: [withAlpha(evaBlack, 0.28), withAlpha(evaBlack, 0.10), withAlpha(evaBlack, 0.0)],
                         locations: [0.0, 0.48, 1.0])
    c.restore()
}

private func evaLoadText(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ center: Double, _ y: Double, _ lite: Bool) {
    let m = f.ctx.metrics
    let mix = f.ctx.fx.powerMix
    let beast = g.kind == AsukaStage.X2
    let watts = f.ctx.s.vehiclePowerWatts ?? f.ctx.fx.lastValidPowerWatts
    let value = mix >= 0.5 ? "\(fmt0(watts))W" : "\(fmtSigned2(f.ctx.s.longitudinalG))G"
    let pt = mSp(m, 23.0)
    let gap = mPx(m, 12.0)
    // Reserve a signed, four-digit wattage even when the current sample is short.
    let tail = pt * 0.68 * toDouble(iMax(6, strLen(value)))
    let safeEnd = f.deck.maxX - mPx(m, g.kind == AsukaStage.S ? 16.0 : 4.0)
    let x = g.kind == AsukaStage.D ? center : dMin(center, safeEnd - gap - tail)
    if !lite && (beast || g.kind == AsukaStage.X1) {
        evaReadoutShade(c, x + mWx(m, 26.0), y, dMin(f.deck.width * 0.54, mWx(m, 139.0)), mHy(m, 26.0))
    }
    evaLabel(c, "km/h", x - gap, y, mSp(m, 21.0), g.coreWhite, DashTextAlign.right)
    if lite {
        return
    }
    let regen = f.ctx.fx.loadRegenFrac > f.ctx.fx.loadOutFrac
    let outputInk = g.kind == AsukaStage.S || g.kind == AsukaStage.X1 ? g.secondary : g.primary
    let accent = regen ? evaGreen : (beast ? rgba(255.0, 203.0, 126.0) : outputInk)
    let r = mPx(m, 7.0)
    if regen {
        c.drawArc(cx: x, cy: y, radius: r, startDeg: -60.0, endDeg: 246.0, color: accent, lineWidth: mLine(m, 2.2), cap: DashLineCap.round)
        c.drawLine(x1: x - r * 0.45, y1: y - r, x2: x - r * 0.85, y2: y - r * 0.48, color: accent, width: mLine(m, 2.1))
    } else {
        let bolt = DashPath()
        bolt.moveTo(x + r * 0.75, y - r * 1.45)
        bolt.lineTo(x - r, y + r * 0.12)
        bolt.lineTo(x - r * 0.06, y + r * 0.12)
        bolt.lineTo(x - r * 0.42, y + r * 1.45)
        bolt.lineTo(x + r, y - r * 0.20)
        bolt.lineTo(x + r * 0.14, y - r * 0.20)
        bolt.close()
        c.fillPath(path: bolt, color: accent)
    }
    evaLabel(c, value, x + gap, y, pt, withAlpha(accent, dAbs(2.0 * mix - 1.0)))
}

private func evaNeuralTrace(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ alpha: Double) {
    let pulse = dRem(f.ctx.now * 0.16, 1.0) * 1.32 - 0.16
    let x = box.x + box.width * pulse
    let y = box.midY
    let w = box.width * 0.13
    let h = box.height * (0.30 + 0.12 * f.ctx.fx.loadOutFrac)
    let trace = evaContour([box.x - w * 3.0, y, x - w, y, x - w * 0.45, y, x - w * 0.15, y - h,
                                 x + w * 0.11, y + h * 0.84, x + w * 0.39, y - h * 0.39, x + w * 0.70, y,
                                 box.maxX + w * 3.0, y], false)
    c.save()
    c.clipRect(rect: box)
    c.strokePath(path: trace, color: withAlpha(g.secondary, 0.92 * alpha), lineWidth: mLine(f.ctx.metrics, 1.7))
    c.fillCircle(cx: x + w * 0.70, cy: y, radius: mPx(f.ctx.metrics, 2.9), color: withAlpha(g.coreWhite, alpha))
    c.restore()
}

private func evaOscilloscope(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ alpha: Double) {
    let jet = g.kind == AsukaStage.S
    let beast = g.kind == AsukaStage.X2
    let m = f.ctx.metrics
    let load = dMax(f.ctx.fx.loadOutFrac, f.ctx.fx.loadRegenFrac)
    if jet {
        let grid = DashPath()
        for i in 1..<6 {
            let x = box.x + toDouble(i) * box.width / 6.0
            grid.moveTo(x, box.y)
            grid.lineTo(x, box.maxY)
        }
        grid.moveTo(box.x, box.midY)
        grid.lineTo(box.maxX, box.midY)
        c.strokePath(path: grid, color: withAlpha(g.primary, 0.30 * alpha), lineWidth: mLine(m, 1.4))
    } else if beast {
        let limits = DashPath()
        for i in 0..<2 {
            let y = box.midY + (i == 0 ? -0.34 : 0.34) * box.height
            limits.moveTo(box.x, y)
            limits.lineTo(box.maxX, y)
        }
        c.strokePath(path: limits, color: withAlpha(g.primary, 0.70 * alpha), lineWidth: mLine(m, 1.5), dash: [mPx(m, 8.0), mPx(m, 4.0)])
    }
    let wave = DashPath()
    let echo = DashPath()
    let phase = f.ctx.now * (beast ? 7.0 : (jet ? 3.0 : 0.91))
    for i in 0...96 {
        let u = toDouble(i) / 96.0
        let x = box.x + box.width * u
        let env = dSin(u * DASH_PI) * box.height
        let tri = 2.0 * dAbs(dRem(26.0 * u + phase, 2.0) - 1.0) - 1.0
        let a = u * DASH_PI * (jet ? 5.0 : 3.1)
        let depth = jet ? 0.42 : 0.23
        let y = box.midY + env * (beast ? (0.40 + 0.12 * load) * tri : depth * dSin(a - phase))
        let y2 = box.midY + env * (beast ? -0.34 * tri : depth * 0.88 * dSin(a - phase + (jet ? 0.75 : 1.9)))
        if i == 0 {
            wave.moveTo(x, y)
            echo.moveTo(x, y2)
        } else {
            wave.lineTo(x, y)
            echo.lineTo(x, y2)
        }
    }
    c.strokePath(path: echo, color: withAlpha(beast ? g.primary : g.secondary, alpha * 0.90), lineWidth: mLine(m, 1.9))
    c.strokePath(path: wave, color: withAlpha(beast ? g.secondary : g.primary, alpha), lineWidth: mLine(m, beast ? 2.5 : 2.2))
}

private func evaAuxiliary(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ sync: Double, _ alpha: Double) {
    if g.kind == AsukaStage.D {
        evaSpectrum(c, f, g, box, sync, alpha)
        return
    }
    let x = box.x + box.width * 0.025
    let w = box.width * 0.93
    let area = DashRect(x: x, y: box.y + box.height * 0.716, width: w, height: box.height * 0.166)
    let percent = fmt1(sync * 100.0)
    let caption: String
    if g.kind == AsukaStage.X1 {
        let load = dMax(f.ctx.fx.loadOutFrac, f.ctx.fx.loadRegenFrac)
        let pitch = area.width / 18.0
        for i in 0..<18 {
            let wave = 0.5 + 0.5 * dSin(f.ctx.now * 6.5 + toDouble(i) * 0.72)
            let h = area.height * (0.22 + 0.65 * wave) * (0.65 + 0.35 * load)
            let start = area.x + toDouble(i) * pitch
            let top = start + h * 0.24
            let spike = evaContour([start, area.maxY, top, area.maxY - h, top + pitch * 0.47, area.maxY - h * 0.91, start + pitch * 0.68, area.maxY])
            c.fillPath(path: spike, color: withAlpha(i % 4 == 0 || wave > 0.85 ? g.secondary : g.primary, 0.96 * alpha))
        }
        caption = "SYNC \(percent)% // AWAKENING"
    } else if g.kind == AsukaStage.A {
        evaNeuralTrace(c, f, g, area, alpha)
        caption = "SYNC \(percent)% // SILENT STANDBY"
    } else {
        evaOscilloscope(c, f, g, area, alpha)
        if g.kind == AsukaStage.E {
            caption = f.ctx.fx.loadRegenFrac > 0.05 ? "LCL // REGEN FLOW" : "LCL // ECO FLOW"
        } else if g.kind == AsukaStage.S {
            caption = "A10 HARMONIC SYNC \(percent)%"
        } else {
            caption = "LIMITER OFF // BEAST OVERDRIVE"
        }
    }
    let ink = g.kind == AsukaStage.X1 || g.kind == AsukaStage.X2 ? g.secondary : g.primary
    evaLabel(c, caption, area.midX, box.y + box.height * 0.935, mSp(f.ctx.metrics, 12.5), withAlpha(ink, 0.90 * alpha), DashTextAlign.center)
}

private func evaBatteryTrack(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ pct: Int) {
    let frac = dClamp(toDouble(pct) / 100.0, 0.0, 1.0)
    if g.kind == AsukaStage.A || g.kind == AsukaStage.E {
        let eco = g.kind == AsukaStage.E
        let glass = eco ? box : box.insetBy(dx: 0.0, dy: box.height * 0.12)
        evaReservoir(c, f.ctx.metrics, glass, frac, g.primary, eco ? evaGreen : g.secondary, eco ? 5 : 8, eco ? 0.0 : glass.height * 0.16, 1.0, eco ? 0.86 : 0.48)
        return
    }
    let count = g.kind == AsukaStage.S ? 12 : (g.kind == AsukaStage.X1 ? 14 : 10)
    let cut = g.kind == AsukaStage.X1 ? 0.0 : (g.kind == AsukaStage.S ? box.height : dMin(box.height, box.width / toDouble(count) * 0.46))
    let step = (box.width - cut) / toDouble(count)
    for i in 0..<count {
        let x = box.x + step * toDouble(i)
        let tile: DashPath
        let color: DashColor
        if g.kind == AsukaStage.X1 {
            tile = evaDiamond(x + step * 0.50, box.midY, step * 0.46, dMin(step * 0.46, box.height * 0.50))
            color = i < 3 ? g.danger : (i < 9 ? g.primary : g.secondary)
        } else {
            let width = step * 0.78
            tile = evaContour([x, box.maxY, x + cut, box.y, x + width + cut, box.y, x + width, box.maxY])
            if g.kind == AsukaStage.X2 {
                color = i < 5 ? g.primary : (i < 8 ? g.danger : g.secondary)
            } else {
                color = i < 3 ? g.danger : (i < count - 3 ? g.primary : g.secondary)
            }
        }
        c.fillPath(path: tile, color: withAlpha(color, i < roundInt(frac * toDouble(count)) ? 0.96 : 0.20))
    }
}

private func evaScope(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ alpha: Double) {
    let phase = f.ctx.now * 6.5
    let wave = DashPath()
    let echo = DashPath()
    for i in 0...80 {
        let u = toDouble(i) / 80.0
        let env = dSin(u * DASH_PI) * box.height * 0.48
        let x = box.x + u * box.width
        let y = box.midY + env * dSin(u * DASH_PI * 6.0 - phase)
        let y2 = box.midY + env * 0.72 * dCos(u * DASH_PI * 6.0 * 0.76 + phase * 0.8)
        if i == 0 {
            wave.moveTo(x, y)
            echo.moveTo(x, y2)
        } else {
            wave.lineTo(x, y)
            echo.lineTo(x, y2)
        }
    }
    c.drawLine(x1: box.minX, y1: box.midY, x2: box.maxX, y2: box.midY, color: withAlpha(g.primary, 0.24 * alpha), width: mLine(f.ctx.metrics, 1.4))
    c.strokePath(path: echo, color: withAlpha(g.danger, 0.28 * alpha), lineWidth: mLine(f.ctx.metrics, 4.4))
    c.strokePath(path: echo, color: withAlpha(g.danger, 0.90 * alpha), lineWidth: mLine(f.ctx.metrics, 2.0))
    c.strokePath(path: wave, color: withAlpha(g.secondary, 0.28 * alpha), lineWidth: mLine(f.ctx.metrics, 4.6))
    c.strokePath(path: wave, color: withAlpha(g.secondary, alpha), lineWidth: mLine(f.ctx.metrics, 2.2))
}

private func evaSpectrum(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette, _ box: DashRect, _ sync: Double, _ alpha: Double) {
    let x = box.x + box.width * 0.02
    let w = box.width * 0.94
    let h = box.height
    let load = dMax(f.ctx.fx.loadOutFrac, f.ctx.fx.loadRegenFrac)
    let intensity = 0.50 + 0.24 * f.ctx.fx.speedFrac + 0.26 * load
    for i in 0..<18 {
        let wave = 0.5 + 0.5 * dSin(f.ctx.now * 6.5 + toDouble(i) * 0.72)
        let height = h * 0.098 * (0.24 + 0.76 * wave) * intensity
        let p = DashRect(x: x + toDouble(i) * w / 18.0, y: box.y + h * 0.785 - height, width: w / 18.0 * 0.76, height: height)
        let color = wave > 0.62 ? g.danger : (i % 4 == 0 ? g.secondary : g.primary)
        c.fillRect(rect: p, color: withAlpha(color, 0.95 * alpha))
    }
    evaScope(c, f, g, DashRect(x: x, y: box.y + h * 0.804, width: w, height: h * 0.094), alpha)
    evaLabel(c, "SYNC \(fmt1(sync * 100.0))% // PLUG ACTIVE", x + w * 0.5, box.y + h * 0.935, mSp(f.ctx.metrics, 12.5),
                   withAlpha(g.primary, 0.88 * alpha), DashTextAlign.center)
}

// Match the factory TPMS pressure and thermal thresholds used by the shared tire widget.
private func evaTireLevel(_ pressure: Double?, _ temp: Double?) -> Int {
    let p = pressure ?? 2.4
    let heat = temp ?? 25.0
    if p < 1.55 || p > 3.35 || heat >= 62.0 {
        return 2
    }
    if p < 1.85 || p > 3.10 || heat >= 52.0 {
        return 1
    }
    return 0
}

private func evaPocket(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette) {
    let ctx = f.ctx
    let m = ctx.metrics
    let box = f.pocket
    let nav = ctx.effectiveNav
    if g.kind == AsukaStage.X1 || g.kind == AsukaStage.X2 {
        if ctx.signals.isNavActive || ctx.signals.hasVehicleBattery || ctx.battery.voltageText != nil {
            evaReadoutShade(c, box.midX, box.midY, box.width * 0.73, box.height * 0.77)
        }
    }
    if (m.isCompactScreen || nav.simpleMode) && ctx.signals.isNavActive {
        let scale = dMin(box.width * 0.17, box.height * 0.30)
        drawNavTurnGlyph(canvas: c, cx: box.x + scale, cy: box.midY, scale: scale / 11.0, maneuver: nav.maneuver, color: g.secondary)
        let distance = nav.maneuver == NavigationManeuver.arrive ? nav.remainingDistanceMeters : nav.nextTurnDistanceMeters
        if distance > 0.0 {
            let value = distance >= 1000.0 ? "\(fmt1(distance / 1000.0)) km" : "\(fmt0(distance)) m"
            evaLabel(c, value, box.maxX, box.midY, dMin(mSp(m, 34.0), box.width * 0.17), g.coreWhite, DashTextAlign.right)
        }
        if let voltage = ctx.battery.voltageText {
            evaLabel(c, voltage, box.maxX, box.y + box.height * 0.85, mSp(m, 18.0), g.primary, DashTextAlign.right)
        }
        return
    }
    guard ctx.signals.hasVehicleBattery || ctx.battery.voltageText != nil else { return }
    let x = box.maxX
    let h = box.height
    evaLabel(c, g.powerBadge, x, box.y + h * 0.065, dMin(mSp(m, 15.0), box.width * 0.078), g.primary, DashTextAlign.right)
    let hasPct = ctx.battery.percent != nil
    let main = hasPct ? ctx.battery.percentText : (ctx.battery.voltageText ?? "")
    let pt = dMin(dMin(mSp(m, 72.0), h * 0.58), box.width / (0.64 * toDouble(iMax(1, strLen(main)))))
    c.save()
    c.translate(dx: x, dy: box.y + h * 0.41)
    c.scale(sx: 0.90, sy: 1.04)
    c.drawText(text: main, x: 0.0, y: 0.0, size: pt, weight: DashFontWeight.heavy, color: g.coreWhite,
               align: DashTextAlign.right, monoDigits: true, glowColor: withAlpha(g.primary, 0.80))
    c.restore()
    let detailY = box.y + h * 0.74
    let detailPt = dMin(mSp(m, 21.5), box.width * 0.114)
    var rangeEnd = x
    if hasPct {
        if let voltage = ctx.battery.voltageText {
            evaLabel(c, voltage, x, detailY, detailPt, g.secondary, DashTextAlign.right)
            rangeEnd -= detailPt * (0.65 * toDouble(strLen(voltage)) + 0.5)
        }
    }
    if let km = ctx.s.vehicleRangeKm {
        if km >= 0.0 {
            evaLabel(c, "\(fmt0(km)) km", rangeEnd, detailY, detailPt, g.primary, DashTextAlign.right)
        }
    }
    if let pct = ctx.battery.percent {
        if g.kind != AsukaStage.D {
            let track = DashRect(x: box.x + box.width * 0.03, y: box.y + h * 0.885, width: box.width * 0.97, height: h * 0.105)
            evaBatteryTrack(c, f, g, track, pct)
            return
        }
        let step = box.width * 0.0485
        let start = x - 20.0 * step
        for i in 0..<20 {
            let color = i < 4 ? g.danger : (i < 13 ? g.primary : g.secondary)
            c.fillRect(rect: DashRect(x: start + step * toDouble(i), y: box.y + h * 0.885, width: step * 0.76, height: h * 0.105),
                       color: i < roundInt(toDouble(pct) / 5.0) ? withAlpha(color, 0.96) : withAlpha(g.primary, 0.16))
        }
    }
}

// Reserve only the actual wheel fields. Single-wheel and temperature-only packets keep their own identity.
private func evaWheel(_ c: DashCanvas, _ m: DashScaleMetrics, _ label: String, _ p: Double?, _ temp: Double?,
                            _ x: Double, _ y: Double, _ stacked: Bool, _ g: AsukaStagePalette) -> Double {
    guard p != nil || temp != nil else { return x }
    let level = evaTireLevel(p, temp)
    let color = level == 2 ? evaRed : (level == 1 ? evaAmber : evaGreen)
    let pt = dClamp(mSp(m, 18.0), 16.5, 18.5)
    let py = stacked && temp != nil ? y - mHy(m, 8.0) : y
    c.fillCircle(cx: x + mPx(m, 3.5), cy: py, radius: mPx(m, 3.5), color: color)
    let tagX = x + mWx(m, 11.0)
    evaLabel(c, label, tagX, py, mSp(m, 16.5), g.primary)
    var end = tagX + mSp(m, 13.5)
    if let pressure = p {
        evaLabel(c, fmt1(pressure), end, py, pt, level > 0 ? color : g.coreWhite)
        end += pt * 1.74
    }
    if let degrees = temp {
        let txt = "\(fmt0(degrees))°C"
        let size = mSp(m, 16.5)
        let tx = stacked ? tagX : end + mWx(m, 4.0)
        evaLabel(c, txt, tx, stacked ? y + mHy(m, 14.0) : y, size, level > 0 ? color : withAlpha(g.coreWhite, 0.78))
        end = dMax(end, tx + toDouble(strLen(txt)) * size * 0.62)
    }
    return end + mWx(m, 12.0)
}

// Fixed 24-unit artwork, shared by all six stages at their native footer size.
private func evaWeatherPath(_ kind: String) -> DashPath {
    let p = DashPath()
    if kind == "晴" {
        p.addRoundedRect(DashRect(x: -4.3, y: -4.3, width: 8.6, height: 8.6), 4.3)
        for i in 0..<8 {
            let a = toDouble(i) * DASH_PI / 4.0
            p.moveTo(7.4 * dCos(a), 7.4 * dSin(a))
            p.lineTo(10.0 * dCos(a), 10.0 * dSin(a))
        }
    } else if kind == "风" {
        p.moveTo(-9.5, -2.0)
        p.lineTo(2.0, -2.0)
        p.quadTo(11.0, -2.0, 7.0, -7.0)
        p.quadTo(4.0, -10.0, 2.0, -6.4)
        p.moveTo(-7.0, 2.5)
        p.lineTo(4.0, 2.5)
        p.quadTo(11.0, 2.5, 7.0, 7.0)
        p.quadTo(5.0, 9.0, 3.0, 7.0)
    } else if kind == "气温" {
        p.moveTo(-2.5, 1.5)
        p.lineTo(-2.5, -6.5)
        p.quadTo(-2.5, -11.0, 1.2, -9.0)
        p.quadTo(2.5, -8.2, 2.5, -6.5)
        p.lineTo(2.5, 1.5)
        p.quadTo(8.0, 9.5, 0.0, 9.5)
        p.quadTo(-8.0, 9.5, -2.5, 1.5)
        p.close()
        p.moveTo(0.0, -2.0)
        p.lineTo(0.0, 5.5)
    } else {
        let base = (kind == "阴" || kind == "多云") ? 5.5 : 1.5
        p.moveTo(-5.8, base)
        p.quadTo(-12.0, base - 0.2, -9.0, base - 5.0)
        p.quadTo(-7.8, base - 7.0, -5.2, base - 6.2)
        p.quadTo(-2.5, base - 13.8, 3.0, base - 10.0)
        p.quadTo(5.0, base - 8.6, 5.1, base - 6.3)
        p.quadTo(10.0, base - 6.5, 10.0, base - 2.8)
        p.quadTo(9.8, base, 6.1, base)
        p.close()
        if kind == "多云" {
            p.moveTo(2.8, -6.7)
            p.quadTo(8.0, -12.2, 10.0, -5.4)
        } else if kind == "雷" {
            p.moveTo(1.7, 3.2)
            p.lineTo(-2.5, 6.8)
            p.lineTo(1.1, 6.8)
            p.lineTo(-1.8, 10.2)
        } else if kind == "雪" {
            for i in 0..<3 {
                let a = DASH_PI * (0.5 + toDouble(i) / 3.0)
                p.moveTo(-3.4 * dCos(a), 7.0 - 3.4 * dSin(a))
                p.lineTo(3.4 * dCos(a), 7.0 + 3.4 * dSin(a))
            }
        } else if kind == "雨" {
            for i in 0..<3 {
                let x = -4.5 + 5.0 * toDouble(i)
                p.moveTo(x, 4.5)
                p.lineTo(x - 2.0, 8.8)
            }
        } else if kind == "雾" {
            p.moveTo(-7.8, 5.0)
            p.lineTo(5.3, 5.0)
            p.moveTo(-4.7, 9.0)
            p.lineTo(8.3, 9.0)
        }
    }
    return p
}

private struct AsukaWeatherGlyph {
    let terms: [String]
    let path: DashPath
}

// Match compound Amap conditions in precipitation order, e.g. 雷阵雨 and 雨夹雪.
private let evaWeatherGlyphs = [
    AsukaWeatherGlyph(terms: ["雷"], path: evaWeatherPath("雷")),
    AsukaWeatherGlyph(terms: ["雪", "冰雹", "冰粒"], path: evaWeatherPath("雪")),
    AsukaWeatherGlyph(terms: ["雨"], path: evaWeatherPath("雨")),
    AsukaWeatherGlyph(terms: ["雾", "霾", "沙", "尘"], path: evaWeatherPath("雾")),
    AsukaWeatherGlyph(terms: ["多云", "少云", "晴间云"], path: evaWeatherPath("多云")),
    AsukaWeatherGlyph(terms: ["阴", "云"], path: evaWeatherPath("阴")),
    AsukaWeatherGlyph(terms: ["晴"], path: evaWeatherPath("晴")),
    AsukaWeatherGlyph(terms: ["风", "飓", "龙卷"], path: evaWeatherPath("风"))
]
private let evaThermometer = evaWeatherPath("气温")

func evaWeatherIcon(_ condition: String) -> DashPath {
    for glyph in evaWeatherGlyphs {
        for term in glyph.terms {
            if condition.contains(term) {
                return glyph.path
            }
        }
    }
    return evaThermometer
}

private func evaFooter(_ c: DashCanvas, _ f: EVAFrame, _ g: AsukaStagePalette) {
    let ctx = f.ctx
    let m = ctx.metrics
    let panel43 = ctx.screen.id == "4.3inch"
    let work = f.stage.workRect
    let top = f.footerY
    let h = work.maxY - top - mHy(m, 6.5)
    let rect = DashRect(x: work.minX, y: top, width: work.width, height: h)
    c.fillRect(rect: rect, color: panel43 ? evaBlack : rgba(4.0, 5.0, 8.0, 0.90))
    c.drawLine(x1: rect.minX, y1: top, x2: rect.maxX, y2: top, color: withAlpha(g.primary, 0.28), width: mLine(m, 4.8))
    c.drawLine(x1: rect.minX, y1: top, x2: rect.maxX, y2: top, color: g.primary, width: mLine(m, 2.0))
    if g.kind == AsukaStage.X1 || g.kind == AsukaStage.X2 {
        let beast = g.kind == AsukaStage.X2
        let accent = beast ? g.danger : g.secondary
        let track = DashRect(x: rect.minX, y: top - mHy(m, 2.5), width: rect.width, height: mHy(m, 4.0))
        let sweep = dRem(ctx.now * (beast ? 0.43 : 0.31), 1.0)
        let cx = rect.minX + (beast ? 1.0 - sweep : sweep) * rect.width
        let reach = rect.width * 0.16
        c.fillLinearGradient(rect: track, x1: cx - reach, y1: top, x2: cx + reach, y2: top,
                             colors: [withAlpha(accent, 0.0), accent, g.coreWhite, withAlpha(accent, 0.0)], locations: [0.0, 0.47, 0.52, 1.0])
    }
    if g.kind != AsukaStage.A && g.kind != AsukaStage.E {
        let cap = mWx(m, 16.0)
        evaStripe(c, DashRect(x: work.minX, y: top + 2.0, width: cap, height: h - 2.0), withAlpha(g.primary, 0.84), mPx(m, 11.0), mPx(m, ctx.now * 25.0))
        if !panel43 {
            evaStripe(c, DashRect(x: work.maxX - cap, y: top + 2.0, width: cap, height: h - 2.0), withAlpha(g.primary, 0.84), mPx(m, 11.0), -mPx(m, ctx.now * 25.0))
        }
    }
    var left = work.minX + mWx(m, 26.0)
    var right = work.maxX - mWx(m, 26.0)
    if let fk = ctx.screen.floatingKeepout {
        if fk.maxY > top && fk.minY < work.maxY {
            if fk.midX > work.midX {
                right = fk.minX - mWx(m, 9.0)
            } else {
                left = fk.maxX + mWx(m, 9.0)
            }
        }
    }
    let y = top + h * 0.51
    let tight = m.isCompactScreen || (right - left) / m.geomScale < 715.0
    let clockPt = mSp(m, 22.0)
    evaLabel(c, snapshotClockText(ctx.s), left, y, clockPt, g.coreWhite)
    var x = left + clockPt * 2.79 + mWx(m, 10.0)
    let divider = withAlpha(g.primary, 0.55)
    c.drawLine(x1: x, y1: y - mHy(m, 10.0), x2: x, y2: y + mHy(m, 10.0), color: divider, width: mLine(m, 1.5))
    x += mWx(m, 10.0)
    let trip = "\(fmt1(ctx.s.displayedTripDistanceKm)) km"
    let tires = ctx.s.tirePressure
    let showTires = hasPriorityTirePressure(ctx) && tires.hasSamples
    let tripUnits = 0.56 * toDouble(strLen(trip))
    let frontX = 117.0
    let reserveFront = panel43 && showTires && (tires.frontPressureBar != nil || tires.frontTemperatureC != nil)
    let tripPt = reserveFront ? dMin(mSp(m, 19.5), (frontX - x - 5.0) / tripUnits) : mSp(m, 19.5)
    let tagPt = mSp(m, 16.5)
    if tight {
        evaLabel(c, "TRIP", x, y - mHy(m, 12.0), tagPt * 0.85, g.primary)
        evaLabel(c, trip, x, y + mHy(m, 10.0), tripPt, g.coreWhite)
    } else {
        evaLabel(c, "TRIP", x, y, tagPt, g.primary)
        x += tagPt * 2.68
        evaLabel(c, trip, x, y, tripPt, g.coreWhite)
    }
    x += tripPt * tripUnits + mWx(m, 13.0)
    if showTires {
        // The 480×272 panel overlays ABS/lock at x≈165–217, TCS at 272–295
        // and lamps from 379 to the right edge. Keep readings in the gaps.
        if panel43 {
            x = frontX
        } else {
            c.drawLine(x1: x, y1: y - mHy(m, 10.0), x2: x, y2: y + mHy(m, 10.0), color: divider, width: mLine(m, 1.5))
            x += mWx(m, 10.0)
        }
        x = evaWheel(c, m, "F", tires.frontPressureBar, tires.frontTemperatureC, x, y, tight, g)
        x = evaWheel(c, m, "R", tires.rearPressureBar, tires.rearTemperatureC, panel43 ? 224.0 : x, y, tight, g)
    }
    let room = right - x
    guard room > 0.0 else { return }
    let status = panel43 ? (g.compactFooterStatus ?? g.footerStatus) : g.footerStatus
    let statusUnits = 0.63 * toDouble(strLen(status))
    let statusPt = dMin(mSp(m, 16.5), room / statusUnits)
    var statusY = y
    let weather = ctx.s.weather
    if weather.hasData {
        var temperature = ""
        if let degrees = weather.temperatureC {
            temperature = "\(fmt0(degrees))°C"
        }
        let units = temperature.isEmpty ? 1.20 : 1.43 + 0.72 * toDouble(strLen(temperature))
        let weatherPt = dMin(mSp(m, 21.0), h * 0.44)
        let gap = mWx(m, 10.0)
        var start = x + gap
        var weatherY = y
        var size = weatherPt
        if panel43 {
            // Bias weather left, keeping wide negative temperatures clear of TCS.
            size = dMin(weatherPt, 66.0 / units)
            start = dMax(302.0, 332.0 - size * units * 0.5)
        } else if room >= weatherPt * units + statusPt * statusUnits + 2.0 * gap {
            c.drawLine(x1: x, y1: y - mHy(m, 10.0), x2: x, y2: y + mHy(m, 10.0), color: divider, width: mLine(m, 1.5))
        } else {
            size = dMin(weatherPt, room / units)
            start = right - size * units
            weatherY = top + h * 0.32
            statusY = top + h * 0.75
        }
        c.save()
        c.translate(dx: start + size * 0.60, dy: weatherY)
        c.scale(sx: size / 20.0, sy: size / 20.0)
        c.strokePath(path: evaWeatherIcon(weather.conditionText), color: g.coreWhite, lineWidth: 2.1, cap: DashLineCap.round, join: DashLineJoin.round)
        c.restore()
        if !temperature.isEmpty {
            evaLabel(c, temperature, start + size * 1.43, weatherY, size, g.coreWhite)
        }
    }
    let ink = panel43 ? withAlpha(g.secondary, 0.35) : g.secondary
    evaLabel(c, status, right, statusY, statusPt, ink, DashTextAlign.right)
}

private struct EVAShift {
    let frame: EVAFrame
    let old: AsukaStagePalette
    let new: AsukaStagePalette
    let p: Double
    let hud: Double
}

private func evaQuart(_ x: Double) -> Double {
    let u = 1.0 - dClamp(x, 0.0, 1.0)
    return 1.0 - u * u * u * u
}

private func evaCubic(_ x: Double) -> Double {
    let t = dClamp(x, 0.0, 1.0)
    let u = 1.0 - t
    return t < 0.5 ? 4.0 * t * t * t : 1.0 - 4.0 * u * u * u
}

private func renderAsukaGearTransition(_ c: DashCanvas, _ f: EVAFrame, _ old: AsukaStagePalette, _ new: AsukaStagePalette, _ p: Double) {
    var hud = 0.32
    if p < 0.22 {
        let u = 1.0 - p / 0.22
        hud += 0.68 * u * u * u
    } else if p > 0.68 {
        hud += 0.68 * evaCubic((p - 0.68) / 0.32)
    }
    let shift = EVAShift(frame: f, old: old, new: new, p: p, hud: hud)
    switch new.kind {
    case AsukaStage.A: evaBlastDoors(c, shift)
    case AsukaStage.E: evaLCLWave(c, shift)
    case AsukaStage.D: evaHexCascade(c, shift)
    case AsukaStage.S: evaCombatGlitch(c, shift)
    case AsukaStage.X1: evaOctWarpPortal(c, shift)
    case AsukaStage.X2: evaXSlashShatter(c, shift)
    }
}

private func evaShiftTitle(_ c: DashCanvas, _ s: EVAShift, _ label: String, _ start: Double, _ end: Double) {
    let a = dClamp(dMin((s.p - start) / 0.16, (end - s.p) / 0.20), 0.0, 1.0)
    guard a > 0.01 else { return }
    let f = s.frame
    let m = f.ctx.metrics
    let x = f.screen.midX
    let y = f.screen.midY
    let glyphSize = mSp(m, 96.0)
    let phase = dClamp((s.p - start) / (end - start), 0.0, 1.0)
    let echoAlpha = 0.68 * a * (1.0 - smoothstep(phase))
    c.save()
    c.clipOutKeepouts()
    c.drawRadialGlow(cx: x, cy: y, radius: mPx(m, 180.0), innerColor: withAlpha(evaBlack, 0.84 * a), outerColor: withAlpha(evaBlack, 0.0))
    evaLabel(c, label, x, y - mHy(m, 62.0), mSp(m, 19.0), withAlpha(s.new.primary, a), DashTextAlign.center)
    if echoAlpha > 0.01 {
        let reach = glyphSize * (strLen(s.new.code) > 1 ? 1.02 : 0.78)
        let offset = reach * phase * (2.0 - phase)
        let strokePercent = 100.0 * mLine(m, 2.4) / glyphSize
        for side in 0..<2 {
            let ink = side == 0 ? s.old.primary : s.new.primary
            c.drawText(text: s.new.code, x: side == 0 ? x - offset : x + offset, y: y, size: glyphSize,
                       weight: DashFontWeight.heavy, color: withAlpha(ink, 0.0), align: DashTextAlign.center, monoDigits: true,
                       strokeColor: withAlpha(ink, echoAlpha), strokeWidthPercent: strokePercent)
        }
    }
    c.drawText(text: s.new.code, x: x, y: y, size: glyphSize, weight: DashFontWeight.heavy,
               color: withAlpha(s.new.coreWhite, a), align: DashTextAlign.center, monoDigits: true, glowColor: withAlpha(s.new.primary, 0.85 * a))
    evaLabel(c, s.new.kanjiTitle, x, y + mHy(m, 62.0), mSp(m, 18.5), withAlpha(s.new.coreWhite, a), DashTextAlign.center)
    c.restore()
}

private func evaBlastDoors(_ c: DashCanvas, _ s: EVAShift) {
    let f = s.frame
    let m = f.ctx.metrics
    let p = s.p
    let cover = p < 0.44 ? evaQuart(p / 0.36) : 1.0 - evaQuart((p - 0.44) / 0.56)
    evaScene(c, f, p >= 0.40 ? s.new : s.old, s.hud)
    let h = (f.screen.midY + mHy(m, 6.0)) * cover
    let seam = mHy(m, 12.0)
    for i in 0..<2 {
        let y = i == 0 ? 0.0 : f.screen.height - h
        let edge = i == 0 ? h : y
        let plate = DashRect(x: 0.0, y: y, width: f.screen.width, height: h)
        c.save()
        c.clipRect(rect: plate)
        c.fillLinearGradient(rect: plate, x1: 0.0, y1: y, x2: 0.0, y2: y + h, colors: [rgba(8.0, 12.0, 18.0), rgba(30.0, 36.0, 43.0)])
        let stripeY = i == 0 ? edge - seam : edge
        evaStripe(c, DashRect(x: 0.0, y: stripeY, width: f.screen.width, height: seam),
                        s.new.primary, mPx(m, 22.0), mWx(m, f.ctx.now * (i == 0 ? 60.0 : -60.0)))
        c.restore()
        c.drawLine(x1: 0.0, y1: edge, x2: f.screen.width, y2: edge, color: s.new.coreWhite, width: mLine(m, 2.6))
    }
    if p >= 0.30 && p < 0.52 {
        let flash = dMax(0.0, 1.0 - dAbs(p - 0.41) / 0.11)
        c.drawLine(x1: 0.0, y1: f.screen.midY, x2: f.screen.width, y2: f.screen.midY, color: withAlpha(s.new.coreWhite, flash),
                   width: mLine(m, 8.0 * flash))
    }
    evaShiftTitle(c, s, "REI // UNIT-00 ONLINE", 0.02, 0.78)
}

private func evaLCLWave(_ c: DashCanvas, _ s: EVAShift) {
    let f = s.frame
    let m = f.ctx.metrics
    let screen = f.screen
    let t = f.ctx.now
    let fill = evaCubic(s.p / 0.84)
    let baseY = screen.height * (1.08 - 1.18 * fill)
    let foam = DashPath()
    let liquid = DashPath()
    liquid.moveTo(0.0, screen.maxY + mHy(m, 16.0))
    for i in 0...64 {
        let u = toDouble(i) / 64.0
        let x = u * screen.width
        let y = baseY + mHy(m, 18.0 * dSin(4.5 * DASH_PI * u + 10.0 * t) + 7.0 * dCos(8.0 * DASH_PI * u - 14.0 * t))
        liquid.lineTo(x, y)
        if i == 0 {
            foam.moveTo(x, y)
        } else {
            foam.lineTo(x, y)
        }
    }
    liquid.lineTo(screen.maxX, screen.maxY + mHy(m, 16.0))
    liquid.close()
    evaScene(c, f, s.old, s.hud)
    c.save()
    c.clipPath(path: liquid)
    evaScene(c, f, s.new, s.hud)
    let band = DashRect(x: 0.0, y: baseY - mHy(m, 20.0), width: screen.width, height: mHy(m, 115.0))
    c.fillLinearGradient(rect: band, x1: 0.0, y1: band.y, x2: 0.0, y2: band.maxY,
                         colors: [withAlpha(s.new.primary, 0.55), withAlpha(s.new.secondary, 0.18), withAlpha(s.new.primary, 0.0)], locations: [0.0, 0.35, 1.0])
    c.restore()
    let a = dClamp((1.0 - s.p) / 0.22, 0.0, 1.0)
    c.strokePath(path: foam, color: withAlpha(s.new.primary, 0.32 * a), lineWidth: mLine(m, 7.5))
    c.strokePath(path: foam, color: withAlpha(s.new.coreWhite, a), lineWidth: mLine(m, 3.2))
    for i in 0..<36 {
        let u = hashUnit(i, 71)
        let x = u * screen.width + mWx(m, 3.0 * dSin(t * 4.0 + toDouble(i)))
        let y = baseY + mHy(m, 100.0 * hashUnit(i, 17) - dRem(s.p * 130.0 + hashUnit(i, 29) * 60.0, 120.0))
        let r = mPx(m, 3.5 + 8.5 * hashUnit(i, 43))
        c.drawArc(cx: x, cy: y, radius: r, startDeg: 0.0, endDeg: 360.0, color: withAlpha(s.new.secondary, 0.74 * a),
                  lineWidth: mLine(m, 1.6), cap: DashLineCap.round)
        c.fillCircle(cx: x - r * 0.32, cy: y - r * 0.36, radius: r * 0.15, color: withAlpha(s.new.coreWhite, a))
    }
    evaShiftTitle(c, s, "UNIT-00 // LCL ECO", 0.04, 0.80)
}

private struct EVAHexEdge {
    let path: DashPath
    let glow: Double
}

private func evaHexCascade(_ c: DashCanvas, _ s: EVAShift) {
    let f = s.frame
    let m = f.ctx.metrics
    let w = f.screen.width
    let r = mPx(m, 34.0)
    let dx = 1.5 * r
    let dy = 1.732050808 * r
    let cols = ceilInt(w / dx) + 1
    let rows = ceilInt(f.screen.height / dy) + 1
    let waveX = dLerp(-mPx(m, 120.0), w + mPx(m, 240.0), dClamp(s.p / 0.82, 0.0, 1.0))
    let mask = DashPath()
    var frontier: [EVAHexEdge] = []
    for col in -1...cols {
        for row in -1...rows {
            let x = toDouble(col) * dx
            let y = (toDouble(row) + (col % 2 == 0 ? 0.0 : 0.5)) * dy
            let tileP = dClamp((waveX - x - (y - f.screen.midY) * 0.16) / mPx(m, 135.0), 0.0, 1.0)
            if tileP > 0.01 {
                let u = 1.0 - tileP
                mask.addPath(evaPolygon(x, y, r * (1.0 - u * u * u) * 1.04, 6, 0.0))
                if tileP < 0.96 {
                    frontier.append(EVAHexEdge(path: evaPolygon(x, y, r, 6, 0.0), glow: dSin(DASH_PI * tileP)))
                }
            }
        }
    }
    evaScene(c, f, s.old, s.hud)
    c.save()
    c.clipPath(path: mask, evenOdd: false)
    evaScene(c, f, s.new, s.hud)
    c.restore()
    for edge in frontier {
        c.fillPath(path: edge.path, color: withAlpha(s.new.primary, 0.34 * edge.glow))
        c.strokePath(path: edge.path, color: withAlpha(s.new.coreWhite, edge.glow), lineWidth: mLine(m, 2.2))
    }
    evaShiftTitle(c, s, "SYNCHRO MATRIX // EVA-02", 0.04, 0.86)
}

private func evaCombatGlitch(_ c: DashCanvas, _ s: EVAShift) {
    let f = s.frame
    let m = f.ctx.metrics
    let w = f.screen.width
    let h = f.screen.height / 8.0
    let stripHeight = h + 0.5
    let settled = DashPath()
    let leftMask = DashPath()
    let rightMask = DashPath()
    let edges = DashPath()
    var settledCount = 0
    var leftWidthSum = 0.0
    var leftDriftSum = 0.0
    var rightWidthSum = 0.0
    var rightDriftSum = 0.0
    for i in 0..<8 {
        let bp = evaQuart((s.p - toDouble((i * 3) % 7) * 0.045) / 0.50)
        let fromLeft = i % 2 == 0
        let box = DashRect(x: fromLeft ? 0.0 : w * (1.0 - bp), y: h * toDouble(i), width: w * bp, height: stripHeight)
        if bp >= 1.0 {
            settled.addRect(box)
            settledCount += 1
        } else if bp > 0.005 {
            if fromLeft {
                leftMask.addRect(box)
                leftWidthSum += bp
                leftDriftSum += bp * (1.0 - bp)
            } else {
                rightMask.addRect(box)
                rightWidthSum += bp
                rightDriftSum += bp * (1.0 - bp)
            }
            let edge = fromLeft ? box.maxX : box.minX
            edges.moveTo(edge, box.y)
            edges.lineTo(edge, box.maxY)
        }
    }
    if settledCount < 8 {
        evaScene(c, f, s.old, s.hud)
    }
    if leftWidthSum > 0.0 {
        let shift = -mWx(m, 28.0 * leftDriftSum / leftWidthSum)
        c.save()
        c.clipPath(path: leftMask)
        evaScene(c, f, s.new, s.hud, 1.0, shift, 0.0, 0.0, lite: true)
        c.restore()
    }
    if rightWidthSum > 0.0 {
        let shift = mWx(m, 28.0 * rightDriftSum / rightWidthSum)
        c.save()
        c.clipPath(path: rightMask)
        evaScene(c, f, s.new, s.hud, 1.0, shift, 0.0, 0.0, lite: true)
        c.restore()
    }
    if settledCount > 0 {
        c.save()
        c.clipPath(path: settled)
        evaScene(c, f, s.new, s.hud)
        c.restore()
    }
    c.strokePath(path: edges, color: s.new.coreWhite, lineWidth: mLine(m, 4.0), cap: DashLineCap.round)
    let fade = dClamp((1.0 - s.p) / 0.35, 0.0, 1.0)
    let flash = fade * (0.76 + 0.24 * dSin(f.ctx.now * 28.0))
    for i in 0..<2 {
        let y = mHy(m, i == 0 ? 56.0 : 380.0)
        let bh = mHy(m, 32.0)
        c.fillRect(rect: DashRect(x: 0.0, y: y, width: w, height: bh), color: rgba(5.0, 12.0, 26.0, 0.92 * fade))
        let scroll = mWx(m, f.ctx.now * (i == 0 ? 90.0 : -90.0))
        let sh = mHy(m, 7.0)
        evaStripe(c, DashRect(x: 0.0, y: y, width: w, height: sh), withAlpha(s.new.primary, flash), mWx(m, 18.0), scroll)
        evaStripe(c, DashRect(x: 0.0, y: y + bh - sh, width: w, height: sh), withAlpha(s.new.primary, flash), mWx(m, 18.0), -scroll)
        c.save()
        c.clipOutKeepouts()
        evaLabel(c, "EVA-01 // 加速 // PILOT IKARI", f.screen.midX, y + bh * 0.5,
                       mSp(m, 16.5), withAlpha(s.new.primary, flash), DashTextAlign.center)
        c.restore()
    }
    evaShiftTitle(c, s, "SHINJI // COMBAT SYNC", 0.01, 0.76)
}

private func evaOctWarpPortal(_ c: DashCanvas, _ s: EVAShift) {
    let f = s.frame
    let v = evaQuart(s.p / 0.80)
    let r = v * evaDistance(f.screen.width, f.screen.height) * 0.62
    let angle = (1.0 - v) * 1.15 + DASH_PI / 8.0
    let x = f.screen.midX
    let y = f.screen.midY
    evaScene(c, f, s.old, s.hud)
    if r > 0.0 {
        c.save()
        c.clipPath(path: evaPolygon(x, y, r, 8, angle))
        evaScene(c, f, s.new, s.hud)
        c.restore()
    }
    let fade = dClamp((1.0 - s.p) / 0.28, 0.0, 1.0)
    for k in 0..<5 {
        let ring = evaPolygon(x, y, r * (1.0 - 0.14 * toDouble(k)), 8, angle + 0.12 * toDouble(k))
        let ink = k % 2 == 0 ? s.new.primary : s.new.secondary
        let a = fade * (1.0 - toDouble(k) * 0.16)
        c.strokePath(path: ring, color: withAlpha(ink, 0.30 * a), lineWidth: mLine(f.ctx.metrics, 8.0))
        c.strokePath(path: ring, color: withAlpha(k == 0 ? s.new.coreWhite : ink, a), lineWidth: mLine(f.ctx.metrics, k == 0 ? 4.0 : 2.2))
    }
    evaShiftTitle(c, s, "EVA-01 // AWAKENING", 0.02, asukaX1PortalTitleEnd)
}

private func evaXSlashShatter(_ c: DashCanvas, _ s: EVAShift) {
    let f = s.frame
    let m = f.ctx.metrics
    let p = s.p
    let t = f.ctx.now
    let explode = evaQuart((p - 0.20) / 0.68)
    let shake = p > 0.16 && p < 0.72 ? mPx(m, 7.0) * (1.0 - (p - 0.16) / 0.56) : 0.0
    let dx = shake * dSin(t * 110.0)
    let dy = shake * dCos(t * 128.0)
    c.fillRect(rect: f.screen, color: evaBlack)
    if p <= 0.20 {
        evaScene(c, f, s.old, s.hud, 1.0, dx, dy)
    } else {
        evaScene(c, f, s.new, s.hud, 1.12 - 0.12 * explode, dx, dy)
        if p < 0.86 {
            evaShards(c, s, explode, dx, dy)
        }
    }
    if p < 0.45 {
        let alpha = dClamp((0.45 - p) / 0.23, 0.0, 1.0)
        for i in 0..<2 {
            let progress = dClamp((p - toDouble(i) * 0.06) / (i == 0 ? 0.26 : 0.22), 0.0, 1.0)
            let u = 1.0 - progress
            let len = 1.0 - u * u * u
            let x = i == 0 ? dx : f.screen.maxX + dx
            let ex = x + (i == 0 ? 1.0 : -1.0) * f.screen.width * len
            let ey = dy + f.screen.height * len
            let col = i == 0 ? s.new.secondary : s.new.primary
            c.drawLine(x1: x, y1: dy, x2: ex, y2: ey, color: withAlpha(col, alpha), width: mLine(m, 14.0 * alpha))
            c.drawLine(x1: x, y1: dy, x2: ex, y2: ey, color: withAlpha(s.new.coreWhite, alpha), width: mLine(m, 4.5 * alpha))
        }
    }
    if p >= 0.18 && p < 0.28 {
        let flash = 1.0 - dAbs(p - 0.23) / 0.05
        c.fillRect(rect: f.screen, color: rgba(230.0, 255.0, 245.0, 0.58 * flash))
    }
    if p > 0.16 && p < 0.88 {
        let a = dSin((p - 0.16) / 0.72 * DASH_PI)
        for i in 0..<8 {
            let bolt = DashPath()
            bolt.moveTo(f.screen.midX + dx, f.screen.midY + dy)
            for j in 1...4 {
                let angle = toDouble(i) * DASH_PI / 4.0 + 0.18 + 0.22 * dSin(t * 55.0 + toDouble(i * 9 + j * 5))
                let r = mPx(m, toDouble(j) * 105.0 * explode)
                bolt.lineTo(f.screen.midX + dx + r * dCos(angle), f.screen.midY + dy + r * dSin(angle) * 0.72)
            }
            c.strokePath(path: bolt, color: withAlpha(s.new.secondary, a), lineWidth: mLine(m, 3.2))
            c.strokePath(path: bolt, color: withAlpha(s.new.coreWhite, a), lineWidth: mLine(m, 1.4))
        }
    }
    evaShiftTitle(c, s, "BACK DOOR // CODE: 777", 0.14, 0.86)
}

private func evaShards(_ c: DashCanvas, _ s: EVAShift, _ explode: Double, _ dx: Double, _ dy: Double) {
    let f = s.frame
    let m = f.ctx.metrics
    let radius = evaDistance(f.screen.width, f.screen.height)
    let fade = dClamp((0.86 - s.p) / 0.41, 0.0, 1.0)
    // Twelve fragments keep independent trajectories and rims while sharing two lite passes.
    let evenMask = DashPath()
    let oddMask = DashPath()
    let rims = [DashPath(), DashPath()]
    var hasEven = false
    var hasOdd = false
    for i in 0..<12 {
        let a = toDouble(i) * DASH_PI / 6.0 - 0.20
        let mid = a + DASH_PI / 12.0
        let spin = explode * (i % 2 == 0 ? 1.0 : -1.0) * (0.28 + 0.10 * toDouble(i % 4))
        let dist = explode * mPx(m, 360.0 + 140.0 * toDouble(i % 3))
        let ox = dx + dist * dCos(mid)
        let oy = dy + dist * dSin(mid)
        let x = f.screen.midX + ox
        let y = f.screen.midY + oy
        let bx = x + radius * dCos(a + spin)
        let by = y + radius * dSin(a + spin)
        let ex = x + radius * dCos(a + DASH_PI / 6.0 + spin)
        let ey = y + radius * dSin(a + DASH_PI / 6.0 + spin)
        if dMax(x, dMax(bx, ex)) < 0.0 || dMin(x, dMin(bx, ex)) > f.screen.width || dMax(y, dMax(by, ey)) < 0.0 || dMin(y, dMin(by, ey)) > f.screen.height {
            continue
        }
        let shard = DashPath()
        shard.moveTo(x, y)
        shard.lineTo(bx, by)
        shard.lineTo(ex, ey)
        shard.close()
        if i % 2 == 0 {
            evenMask.addPath(shard)
            rims[0].addPath(shard)
            hasEven = true
        } else {
            oddMask.addPath(shard)
            rims[1].addPath(shard)
            hasOdd = true
        }
    }
    let origin = DashPoint(x: f.screen.midX, y: f.screen.midY)
    let at = DashPoint(x: origin.x + dx, y: origin.y + dy)
    if hasEven {
        let lens = AsukaX1Projection(origin: origin, at: at, scale: 1.0 + 0.24 * explode)
        c.save()
        c.clipPath(path: evenMask)
        evaScene(c, f, s.old, s.hud, 1.0, 0.0, 0.0, 0.26 * explode, camera: lens, lite: true)
        c.restore()
    }
    if hasOdd {
        let lens = AsukaX1Projection(origin: origin, at: at, scale: 1.0 + 0.36 * explode)
        c.save()
        c.clipPath(path: oddMask)
        evaScene(c, f, s.old, s.hud, 1.0, 0.0, 0.0, -0.26 * explode, camera: lens, lite: true)
        c.restore()
    }
    c.strokePath(path: rims[0], color: withAlpha(s.new.secondary, 0.90 * fade), lineWidth: mLine(m, 2.2))
    c.strokePath(path: rims[1], color: withAlpha(s.new.primary, 0.90 * fade), lineWidth: mLine(m, 2.2))
}

// Fixed Mincho outlines give the status plates the same metrics on both platforms.
private func evaNameplateA() -> DashPath {
    return evaOutlines(0, [
        "1176,12 1192,12 1192,16 1212,16 1212,20 1240,24 1240,28 1248,28 1248,40 1244,40 1244,44 1232,44 1232,48 1224,52 1224,60 1220,60 1216,76 1208,80 1204,96 1196,100 1196,108 1188,112 1188,120 1180,124 1180,132 1176,132 1172,140 1200,140 1200,136 1268,136 1268,128 1264,128 1260,112 1252,108 1252,100 1248,100 1248,96 1240,92 1240,84 1232,80 1232,72 1236,72 1236,68 1244,68 1244,72 1252,72 1256,80 1264,80 1264,84 1272,84 1276,92 1284,92 1292,104 1300,104 1300,108 1304,108 1304,112 1308,112 1308,116 1312,116 1312,120 1324,128 1324,136 1328,136 1328,144 1332,144 1332,176 1328,176 1328,184 1324,184 1324,188 1320,188 1312,200 1296,200 1296,196 1292,196 1292,184 1288,184 1288,172 1284,172 1284,160 1280,160 1280,156 1276,156 1276,160 1260,160 1260,164 1244,164 1244,168 1228,168 1228,172 1212,172 1212,176 1192,176 1192,180 1172,180 1172,184 1152,184 1152,188 1140,188 1140,196 1148,196 1148,200 1156,200 1156,204 1164,204 1164,208 1172,208 1172,212 1180,212 1180,216 1260,216 1260,208 1264,208 1264,204 1268,204 1276,192 1284,192 1284,196 1292,196 1300,208 1308,208 1308,212 1320,220 1320,232 1308,240 1308,376 1300,376 1300,380 1264,380 1264,376 1260,376 1260,352 1180,352 1180,372 1176,372 1176,376 1168,376 1168,380 1136,380 1136,376 1128,372 1128,340 1132,340 1132,208 1128,208 1128,200 1120,196 1120,184 1116,184 1116,164 1112,164 1112,180 1108,180 1104,216 1100,216 1100,228 1096,228 1096,240 1092,240 1092,252 1088,252 1088,260 1084,260 1084,264 1088,264 1088,268 1096,268 1096,272 1100,272 1100,276 1104,276 1104,280 1108,280 1108,284 1120,292 1120,324 1116,324 1116,332 1112,332 1104,344 1088,344 1088,340 1084,340 1084,332 1080,332 1080,324 1076,324 1076,316 1072,316 1072,308 1068,308 1068,300 1064,300 1064,304 1052,312 1052,320 1048,320 1048,324 1044,324 1044,328 1040,328 1040,332 1036,332 1036,336 1032,336 1032,340 1028,340 1020,352 1012,352 1004,364 996,364 992,372 984,372 980,380 972,380 972,376 968,376 972,360 976,360 976,356 980,356 980,352 984,352 984,348 988,348 988,344 992,344 992,340 1004,332 1004,324 1008,324 1008,320 1012,320 1012,312 1020,308 1020,300 1024,300 1024,292 1028,292 1028,284 1032,284 1032,276 1036,276 1036,268 1040,268 1040,264 1036,264 1036,260 1024,252 1024,260 1020,260 1020,272 1016,272 1016,276 980,276 980,272 972,268 972,264 976,264 976,244 980,244 980,232 984,232 984,216 988,216 992,180 996,180 996,160 1000,160 1004,120 980,120 980,124 972,124 972,112 968,112 968,104 972,104 972,100 984,100 984,104 1008,104 1008,96 1012,96 1012,68 1016,68 1016,28 1020,28 1020,16 1072,20 1072,24 1080,24 1080,40 1064,44 1064,68 1060,68 1060,92 1056,92 1056,104 1072,104 1072,100 1076,100 1076,96 1080,96 1088,84 1096,84 1096,88 1104,88 1108,96 1116,96 1116,100 1128,108 1128,124 1120,124 1120,128 1116,128 1116,140 1144,140 1144,136 1148,136 1148,124 1152,124 1152,112 1156,112 1156,100 1160,100 1164,72 1168,72 1168,52 1172,52 1172,28 1176,28",
        "1600,16 1612,16 1612,20 1620,20 1628,32 1636,32 1640,40 1648,40 1648,44 1652,44 1652,60 1612,60 1612,64 1596,64 1596,68 1576,68 1576,96 1600,96 1600,92 1604,92 1604,88 1608,88 1608,84 1612,84 1620,72 1632,72 1632,76 1636,76 1636,80 1644,80 1644,84 1648,84 1656,96 1664,96 1664,100 1668,100 1668,108 1664,108 1664,112 1648,112 1648,116 1680,116 1680,20 1704,20 1704,24 1736,24 1736,28 1744,28 1744,40 1740,40 1736,48 1728,48 1728,116 1752,116 1752,112 1756,112 1756,108 1760,108 1760,104 1772,96 1772,100 1780,100 1784,108 1792,108 1792,112 1800,112 1800,116 1808,120 1808,136 1804,136 1804,140 1796,140 1792,272 1788,272 1788,300 1784,300 1784,324 1780,324 1780,336 1776,336 1776,344 1772,344 1772,352 1768,352 1764,360 1756,360 1756,364 1748,364 1748,368 1736,368 1736,372 1708,372 1708,352 1704,352 1704,344 1700,344 1700,340 1692,340 1692,336 1684,336 1684,332 1672,332 1672,328 1664,324 1664,328 1660,328 1660,332 1656,332 1656,336 1652,336 1644,348 1636,348 1636,352 1632,352 1632,356 1624,356 1620,364 1612,364 1612,368 1604,368 1604,372 1596,372 1596,376 1588,376 1588,380 1576,380 1572,372 1576,372 1584,360 1592,360 1592,356 1596,356 1596,352 1600,352 1600,348 1604,348 1604,344 1608,344 1608,340 1620,332 1620,328 1608,328 1608,332 1580,336 1580,340 1568,340 1568,344 1552,344 1552,348 1536,348 1536,352 1524,352 1524,356 1508,356 1508,360 1480,364 1480,368 1476,368 1476,376 1472,376 1472,380 1464,380 1464,376 1456,372 1456,360 1452,360 1452,348 1448,348 1444,320 1528,316 1528,292 1460,292 1460,296 1456,296 1456,292 1452,292 1452,284 1448,284 1448,276 1452,276 1452,272 1460,272 1460,276 1528,276 1528,248 1508,248 1508,256 1504,256 1500,264 1464,264 1464,260 1460,260 1460,112 1448,112 1444,96 1448,96 1448,92 1456,92 1456,96 1528,96 1528,76 1504,76 1504,80 1448,80 1448,68 1456,68 1456,64 1476,64 1476,60 1492,60 1492,56 1508,56 1508,52 1524,52 1524,48 1536,48 1536,44 1548,44 1548,40 1556,40 1556,36 1568,36 1568,32 1576,32 1576,28 1584,28 1584,24 1592,24 1592,20 1600,20",
        "236,8 300,24 300,36 296,36 296,40 284,40 276,56 296,56 296,52 300,52 300,48 304,48 312,36 324,36 332,48 340,48 348,60 356,60 356,64 360,64 360,80 352,80 352,84 340,84 340,88 336,88 328,100 320,100 320,104 316,104 316,108 312,108 304,120 320,120 328,108 336,108 336,104 344,100 348,108 356,108 360,116 368,116 368,120 380,128 380,136 368,144 368,168 372,168 372,160 384,160 384,168 392,172 392,180 400,184 400,192 404,192 404,196 400,196 400,200 368,200 368,284 364,284 364,288 356,288 356,292 328,292 328,288 320,288 320,264 296,264 296,352 292,352 292,360 288,360 284,368 276,368 276,372 264,372 264,376 236,376 232,348 228,348 228,344 220,344 220,340 196,336 196,332 192,332 192,352 188,352 188,360 184,360 180,368 172,368 172,372 160,372 160,376 136,376 136,372 132,372 132,352 128,352 120,340 108,340 108,336 100,336 100,324 144,328 144,288 96,288 96,368 92,368 92,376 56,380 56,376 48,376 48,368 44,368 44,352 48,352 48,160 36,160 36,164 32,164 32,160 28,160 28,140 36,140 36,144 96,144 96,116 52,116 52,120 44,116 44,96 52,96 52,100 96,100 96,72 44,72 44,76 36,76 36,72 32,72 32,56 96,56 96,24 92,24 92,12 132,12 132,16 152,16 152,20 156,20 156,32 152,32 152,36 144,36 144,56 156,56 156,52 160,52 160,48 164,48 164,44 168,44 168,40 180,32 180,36 188,36 188,40 192,40 192,44 196,44 196,48 200,48 200,52 204,52 204,56 208,56 216,68 212,68 212,72 144,72 144,100 156,100 156,92 160,92 168,80 176,80 176,84 184,84 184,88 188,88 188,92 192,92 192,96 204,104 204,100 208,100 208,92 212,92 212,84 216,84 216,76 220,76 220,64 224,64 224,52 228,52 228,36 232,36 232,16 236,16",
        "652,8 660,8 660,12 700,12 700,16 716,16 716,20 720,20 720,32 704,40 704,64 768,64 768,60 772,60 772,56 776,56 776,52 780,52 780,48 784,48 784,44 788,44 796,32 804,32 804,36 808,36 808,40 816,40 824,52 832,52 832,56 836,56 836,60 848,68 848,80 756,80 756,84 768,84 768,88 780,88 780,92 788,92 796,104 792,104 788,112 772,112 772,116 768,116 768,120 764,120 764,124 760,124 760,128 748,136 748,144 744,144 744,148 740,148 732,160 784,160 784,156 788,156 788,152 792,152 792,148 804,140 804,132 808,132 808,128 820,128 828,140 836,140 836,144 840,144 848,156 856,156 856,160 864,164 864,176 520,176 520,180 504,180 504,172 500,172 500,156 516,156 516,160 604,160 604,156 600,156 600,124 596,124 596,108 592,108 592,100 588,100 584,84 580,84 580,80 528,80 528,84 524,84 516,64 520,64 520,60 536,60 536,64 652,64 652,20 648,20 648,12 652,12",
        "560,184 584,188 584,192 592,192 592,196 608,200 612,208 744,208 744,204 756,196 756,188 760,188 760,184 772,184 772,188 776,188 776,192 784,192 792,204 800,204 800,208 808,212 808,224 796,232 796,368 792,368 788,376 748,376 748,372 744,372 744,352 616,352 616,356 612,356 612,372 608,372 608,376 564,376 564,372 560,372 560,332 564,332 564,208 560,208",
        "1744,212 1748,212 1748,132 1728,132 1728,136 1724,136 1724,184 1720,184 1720,212 1716,212 1716,232 1712,232 1712,244 1708,244 1708,260 1704,260 1704,268 1700,268 1700,276 1696,276 1696,284 1692,284 1692,292 1688,292 1688,300 1680,304 1680,312 1676,312 1676,316 1688,316 1688,320 1732,320 1732,312 1736,312 1736,292 1740,292 1740,264 1744,264",
        "604,84 612,84 616,92 624,92 624,96 628,96 628,100 632,100 632,104 636,104 636,108 648,116 652,140 648,140 648,148 644,148 644,156 640,156 640,160 700,160 700,148 704,148 704,140 708,140 708,128 712,128 712,120 716,120 716,108 720,108 724,80 604,80",
        "288,76 292,76 292,72 264,72 264,76 256,80 256,88 252,88 252,92 248,92 248,96 244,96 244,100 240,100 240,104 236,104 236,108 232,108 224,120 272,120 272,116 276,116 276,104 280,104 280,96 284,96 284,84 288,84",
        "1068,136 1072,136 1072,120 1052,120 1048,156 1044,156 1044,176 1040,176 1040,196 1036,196 1036,212 1032,212 1032,236 1040,236 1040,240 1048,240 1048,236 1052,236 1052,224 1056,224 1060,188 1064,188 1064,164 1068,164",
        "204,140 216,148 216,160 168,160 168,164 172,164 172,168 180,168 184,176 192,176 196,184 200,184 200,180 204,180 204,184 248,184 248,136 220,136 220,140 216,140 216,136 208,132",
        "1672,192 1676,192 1676,132 1652,132 1652,152 1644,152 1644,252 1640,252 1636,260 1628,260 1628,264 1632,264 1632,268 1640,268 1648,280 1656,276 1656,268 1660,268 1660,256 1664,256 1668,220 1672,220",
        "176,120 180,120 180,124 188,124 188,128 196,124 196,116 144,116 144,144 156,144 156,140 160,140 160,136 164,136 164,132 168,132",
        "56,164 68,164 68,168 76,168 76,172 84,172 84,176 92,176 92,180 144,180 144,176 148,176 156,164 164,164 164,160 56,160",
        "200,244 204,244 204,248 248,248 248,200 192,200 192,320 248,324 248,264 204,264 204,268 200,268 200,264 196,264 196,248 200,248",
        "1472,116 1480,116 1480,120 1488,120 1488,124 1496,124 1496,128 1504,128 1504,132 1528,132 1528,112 1472,112",
        "1604,264 1608,264 1608,260 1600,260 1600,252 1596,252 1596,248 1576,248 1576,276 1596,276",
        "1644,296 1648,296 1648,292 1576,292 1576,312 1600,312 1600,308 1640,308 1640,304 1644,304",
        "1608,116 1612,116 1612,112 1576,112 1576,132 1596,132 1596,128 1600,128",
        "1624,116 1640,124 1640,116 1644,116 1644,112 1624,112",
        "612,336 744,336 744,284 616,284 616,288 612,288",
        "1508,180 1528,180 1528,148 1508,148",
        "1576,180 1596,180 1596,148 1576,148",
        "296,184 320,184 320,136 296,136",
        "96,224 144,224 144,196 96,196",
        "1508,232 1528,232 1528,196 1508,196",
        "1576,232 1596,232 1596,196 1576,196",
        "296,248 320,248 320,200 296,200",
        "612,268 744,268 744,224 612,224",
        "96,272 144,272 144,240 96,240",
        "1180,336 1260,336 1260,232 1180,232"
    ])[0]
}

private func evaNameplateE() -> DashPath {
    return evaOutlines(0, [
        "76,12 92,12 92,16 108,16 108,20 124,20 124,24 136,24 136,28 144,28 144,40 140,40 140,44 128,44 128,48 120,48 120,56 116,56 116,60 148,60 148,56 152,56 152,52 156,52 156,48 160,48 160,44 164,44 172,32 180,32 180,36 184,36 192,48 200,48 208,60 216,60 216,48 220,48 220,36 224,36 224,20 228,20 228,12 244,12 244,16 280,20 280,24 288,24 288,28 292,28 292,40 288,40 288,44 272,44 264,60 316,60 316,56 324,52 324,44 328,44 328,40 332,40 340,28 348,28 352,36 360,36 360,40 364,40 364,44 368,44 368,48 372,48 372,52 376,52 376,56 380,56 380,60 392,68 388,76 296,76 296,80 304,80 304,84 316,92 316,116 312,116 304,128 316,128 316,124 320,124 320,120 324,120 332,108 348,108 352,116 360,116 364,124 372,124 372,128 380,132 380,144 368,152 368,312 364,312 364,324 360,324 352,336 344,336 344,340 332,340 332,344 308,344 308,340 304,340 304,320 300,320 292,308 280,308 280,304 276,304 276,368 272,368 272,376 256,376 256,380 232,380 232,376 224,372 224,108 236,108 236,112 244,112 244,116 252,116 252,120 260,120 260,124 268,124 268,128 280,128 280,124 276,124 272,96 268,96 264,80 260,80 260,76 248,76 248,80 244,80 244,84 240,84 240,88 236,88 236,92 232,92 224,104 216,104 208,116 200,116 200,124 204,124 204,128 216,136 216,140 204,148 204,260 200,260 200,264 192,264 192,268 160,268 160,264 156,264 156,252 104,252 104,304 112,304 112,300 140,300 140,296 148,296 148,292 144,292 144,284 140,284 140,280 128,272 128,260 136,256 136,260 144,260 144,264 152,264 152,268 160,268 160,272 176,276 180,284 188,284 188,288 192,288 192,292 196,292 196,296 200,296 200,300 212,308 212,336 208,336 204,352 200,352 200,356 192,356 192,360 176,360 176,356 172,356 172,348 168,348 168,332 164,332 164,324 160,324 160,316 156,316 156,320 148,320 148,324 140,324 140,328 132,328 132,332 120,332 120,336 112,336 112,340 104,340 104,344 92,344 92,348 84,348 84,352 76,352 76,356 64,356 64,368 60,368 56,376 52,376 52,372 44,372 44,360 40,360 40,348 36,348 36,336 32,336 28,312 32,312 32,308 40,308 40,312 44,312 44,308 56,308 56,124 48,124 48,128 44,128 44,132 36,132 32,140 28,140 20,128 28,124 28,116 32,116 32,112 36,112 36,104 44,100 48,84 56,80 56,68 60,68 60,60 64,60 64,52 68,52 68,40 72,40 72,28 76,28",
        "1516,16 1556,20 1556,24 1572,24 1572,28 1580,32 1580,40 1576,40 1576,44 1564,44 1564,48 1556,48 1556,56 1552,56 1552,60 1548,60 1540,72 1560,72 1560,68 1564,68 1564,64 1568,64 1576,52 1584,52 1584,56 1592,56 1592,60 1596,60 1596,64 1600,64 1600,68 1612,76 1612,88 1668,88 1668,40 1664,40 1664,20 1692,20 1692,24 1724,24 1724,28 1732,28 1732,40 1728,40 1724,48 1716,48 1716,88 1736,88 1736,84 1740,84 1740,80 1744,80 1744,76 1748,76 1748,72 1752,72 1760,60 1768,60 1768,64 1776,64 1784,76 1792,76 1800,88 1808,88 1808,92 1812,92 1812,100 1808,100 1808,104 1608,104 1608,96 1604,96 1604,160 1624,160 1624,172 1616,172 1616,176 1608,176 1608,180 1604,180 1604,332 1608,332 1608,324 1612,324 1612,312 1616,312 1616,300 1620,300 1620,284 1624,284 1624,252 1628,252 1628,120 1644,120 1644,124 1652,124 1652,128 1660,128 1660,132 1668,132 1668,136 1676,136 1676,140 1712,140 1712,136 1720,132 1720,124 1724,124 1724,120 1740,120 1744,128 1752,128 1752,132 1756,132 1756,136 1760,136 1760,140 1772,148 1772,152 1768,152 1768,160 1760,160 1760,168 1756,168 1756,324 1760,324 1760,328 1768,324 1768,312 1772,312 1772,296 1776,296 1776,276 1780,276 1780,256 1784,256 1784,244 1796,244 1796,320 1812,328 1812,356 1808,356 1800,368 1780,368 1780,372 1728,372 1728,368 1720,368 1720,364 1712,360 1712,352 1708,352 1708,156 1680,156 1680,180 1676,180 1676,244 1672,244 1672,268 1668,268 1668,284 1664,284 1664,296 1660,296 1660,308 1656,308 1652,324 1640,332 1640,340 1636,340 1636,344 1632,344 1624,356 1616,356 1616,360 1612,360 1608,368 1600,368 1596,376 1588,376 1588,380 1576,380 1572,372 1576,372 1584,360 1576,360 1576,364 1568,364 1568,368 1548,368 1548,364 1544,364 1544,352 1540,352 1540,344 1536,344 1536,340 1528,340 1528,336 1516,336 1516,332 1504,332 1504,320 1560,320 1560,196 1552,196 1552,304 1548,304 1544,312 1520,312 1520,308 1516,308 1516,208 1512,208 1512,212 1508,212 1508,260 1504,260 1504,280 1500,280 1500,296 1496,296 1496,304 1492,304 1492,316 1488,316 1488,324 1484,324 1480,340 1472,344 1472,352 1468,352 1468,356 1464,356 1464,360 1460,360 1460,364 1456,364 1448,376 1440,376 1440,372 1436,372 1436,368 1440,368 1440,356 1444,356 1444,348 1448,348 1448,340 1452,340 1456,312 1460,312 1460,288 1464,288 1464,236 1468,236 1468,228 1464,228 1460,236 1452,236 1452,232 1448,232 1448,224 1444,224 1444,212 1440,212 1440,196 1436,196 1436,180 1468,180 1468,60 1464,60 1464,52 1480,52 1480,56 1488,56 1488,60 1496,60 1496,64 1504,64 1504,68 1512,72 1512,56 1516,56",
        "776,4 788,4 788,8 792,8 796,16 804,16 804,20 808,20 816,32 824,32 824,36 828,36 828,44 824,44 824,48 700,48 700,68 796,68 796,64 800,64 808,52 824,52 824,56 832,56 840,68 848,68 848,72 852,72 852,76 864,84 864,96 856,96 856,100 836,100 832,108 824,108 816,120 808,120 808,124 800,128 800,136 804,136 804,140 812,140 812,144 824,152 824,164 788,164 792,172 800,172 808,184 816,184 816,188 824,192 824,204 812,212 812,308 808,308 804,316 784,316 784,320 776,320 776,316 764,316 764,304 700,304 700,328 804,328 804,324 816,316 820,300 824,300 824,288 828,288 832,264 836,264 836,260 848,260 844,324 860,332 860,356 856,356 848,368 832,368 832,372 676,372 676,368 664,368 664,364 652,356 652,336 648,336 648,304 592,304 592,316 588,316 588,324 580,324 580,328 544,328 544,324 540,324 540,168 544,168 544,144 552,144 552,148 600,148 600,144 604,144 604,140 608,140 616,128 624,128 624,132 632,132 632,136 636,136 636,140 640,140 640,144 652,152 652,124 560,124 560,120 552,120 548,136 544,136 536,148 528,148 528,152 516,152 516,148 504,140 504,132 500,132 500,108 504,108 508,100 516,100 516,96 520,96 520,92 524,92 524,88 536,80 536,72 540,72 540,52 552,52 552,56 556,56 556,68 652,68 652,48 544,48 540,32 544,32 544,28 560,28 560,32 752,32 752,28 756,28 756,24 760,24 760,20 764,20 764,16 768,16",
        "1268,20 1284,20 1284,24 1296,24 1296,28 1312,28 1312,32 1324,32 1324,36 1332,40 1332,48 1328,48 1328,52 1312,56 1312,64 1304,68 1304,76 1296,80 1296,88 1288,92 1288,100 1284,100 1284,104 1276,108 1276,116 1272,116 1272,120 1268,120 1268,124 1256,132 1256,140 1252,140 1252,144 1240,152 1240,156 1244,156 1244,160 1248,160 1256,172 1264,172 1264,176 1268,176 1268,180 1280,188 1280,196 1284,196 1284,200 1296,208 1296,216 1308,224 1308,232 1312,232 1312,240 1316,240 1316,276 1312,276 1308,292 1304,292 1300,300 1292,300 1292,304 1280,304 1280,300 1272,296 1268,264 1264,264 1264,252 1260,252 1256,228 1252,228 1252,220 1248,220 1248,208 1244,208 1244,200 1240,200 1240,192 1236,192 1232,176 1224,172 1224,164 1220,164 1220,156 1216,156 1216,148 1212,148 1212,140 1216,140 1216,136 1224,136 1224,140 1228,140 1228,132 1232,132 1232,124 1236,124 1236,112 1240,112 1240,104 1244,104 1244,92 1248,92 1248,84 1252,84 1252,72 1256,72 1256,60 1260,60 1260,44 1264,44 1264,28 1268,28",
        "1192,20 1208,20 1208,24 1224,24 1224,28 1240,28 1240,32 1252,32 1252,36 1256,36 1256,48 1236,56 1236,64 1232,64 1228,80 1220,84 1220,92 1212,96 1212,104 1204,108 1204,116 1192,124 1192,132 1188,132 1188,136 1176,144 1176,152 1172,152 1172,160 1176,160 1176,164 1180,164 1180,168 1184,168 1184,172 1188,172 1188,176 1192,176 1192,180 1204,188 1204,196 1208,196 1208,200 1220,208 1220,216 1228,220 1228,228 1232,228 1232,236 1236,236 1240,268 1236,268 1236,280 1232,280 1232,288 1228,288 1228,296 1224,296 1220,304 1196,304 1196,296 1192,296 1192,276 1188,276 1188,256 1184,256 1184,240 1180,240 1180,228 1176,228 1176,216 1172,216 1168,192 1164,192 1164,184 1160,184 1160,176 1156,176 1152,160 1148,160 1148,156 1144,156 1144,148 1140,148 1140,140 1144,140 1144,136 1152,136 1152,140 1156,140 1156,136 1160,136 1160,128 1164,128 1164,116 1168,116 1168,104 1172,104 1172,92 1176,92 1176,80 1180,80 1180,68 1184,68 1184,56 1188,56",
        "1116,20 1136,20 1136,24 1168,28 1168,32 1180,32 1180,40 1184,40 1176,52 1164,52 1164,60 1160,60 1156,76 1148,80 1144,96 1136,100 1136,108 1128,112 1128,120 1120,124 1120,132 1112,136 1112,144 1100,152 1100,160 1104,160 1104,164 1108,164 1108,168 1120,176 1120,184 1124,184 1124,188 1132,192 1132,200 1144,208 1144,216 1152,220 1152,228 1156,228 1156,236 1160,236 1160,248 1164,248 1164,276 1160,276 1160,288 1156,288 1156,292 1152,292 1152,300 1148,300 1148,304 1140,304 1140,308 1124,308 1124,304 1120,304 1120,292 1116,292 1116,268 1112,268 1112,248 1108,248 1108,232 1104,232 1104,220 1100,220 1100,204 1096,204 1096,196 1092,196 1092,184 1088,184 1088,176 1084,176 1084,168 1080,168 1080,160 1076,160 1076,152 1072,152 1072,140 1076,140 1076,136 1080,136 1080,140 1088,140 1088,128 1092,128 1092,116 1096,116 1096,104 1100,104 1100,88 1104,88 1104,72 1108,72 1108,56 1112,56 1112,32 1116,32",
        "1032,148 1040,148 1044,156 1052,156 1056,164 1064,164 1064,168 1076,176 1076,188 1064,196 1064,288 1068,288 1068,296 1072,296 1080,308 1088,308 1088,312 1100,312 1100,316 1120,316 1120,320 1256,320 1256,316 1316,316 1316,312 1340,312 1340,324 1336,324 1336,328 1332,328 1332,332 1320,340 1320,348 1316,348 1316,364 1312,364 1312,368 1156,368 1156,364 1124,364 1124,360 1100,356 1100,352 1092,352 1088,344 1080,344 1080,340 1068,332 1068,324 1060,320 1056,304 1048,300 1048,308 1036,316 1036,324 1024,332 1024,340 1020,340 1020,344 1008,352 1008,372 1004,372 1004,376 992,376 992,372 984,368 984,356 980,356 980,348 976,348 976,340 972,340 972,332 968,332 964,316 968,316 968,312 980,312 980,308 988,308 988,304 996,304 996,300 1004,300 1004,296 1012,292 1012,188 976,188 976,192 972,192 972,188 968,188 968,172 1016,172 1016,168 1020,168 1020,160 1024,160",
        "984,20 992,20 992,24 1004,24 1004,28 1012,28 1012,32 1028,36 1032,44 1048,48 1048,52 1060,60 1060,68 1064,68 1064,76 1068,76 1068,92 1064,92 1064,104 1056,108 1056,116 1048,116 1048,120 1040,120 1040,124 1024,120 1024,112 1020,112 1020,100 1016,100 1016,88 1012,88 1012,80 1008,80 1008,68 1004,68 1000,52 992,48 992,40 980,32 980,24 984,24",
        "72,112 76,112 76,116 84,116 84,120 92,120 92,124 100,124 100,128 124,128 124,124 120,124 120,116 116,116 116,92 112,92 112,80 108,80 108,76 100,76 100,80 96,80 96,84 92,84 92,88 88,88 88,92 84,92 84,96 72,104",
        "548,168 556,168 556,172 564,172 564,176 572,176 572,180 580,180 580,184 588,184 588,188 764,188 764,184 768,184 768,176 772,176 772,172 780,172 784,164 704,164 704,160 700,160 700,176 696,176 692,184 656,184 656,180 652,180 652,164 548,164",
        "144,80 148,80 148,84 160,92 160,112 156,112 156,120 152,120 152,124 144,124 144,128 156,128 156,124 160,124 160,120 164,120 172,108 184,108 184,112 188,112 188,104 196,100 196,92 200,92 200,84 204,84 204,76 144,76",
        "1548,168 1560,168 1560,144 1556,144 1556,152 1552,152 1552,160 1548,160 1544,168 1532,168 1532,164 1524,160 1524,132 1520,132 1520,116 1516,116 1516,104 1512,104 1512,176 1516,176 1516,172 1548,172",
        "760,88 768,88 772,96 780,96 780,100 792,108 792,92 796,92 796,84 700,84 700,108 704,108 704,104 708,104 708,108 744,108 744,104 748,104 748,100 752,100",
        "616,88 624,88 632,100 640,100 640,104 652,112 652,84 556,84 556,108 560,108 560,104 564,104 564,108 600,108 600,104 604,104 604,100 608,100",
        "1520,92 1524,92 1524,96 1532,96 1532,100 1536,100 1536,104 1540,104 1540,108 1544,108 1544,112 1556,120 1556,132 1560,132 1560,88 1520,88",
        "780,128 784,128 784,124 704,124 704,120 700,120 700,144 712,144 712,148 764,148 764,144 768,144 768,140 772,140",
        "104,180 156,180 156,144 104,144",
        "104,236 156,236 156,196 104,196",
        "592,236 648,236 648,204 592,204",
        "700,236 760,236 760,204 700,204",
        "592,288 648,288 648,252 592,252",
        "700,288 760,288 760,252 700,252",
        "276,292 316,292 316,144 276,144"
    ])[0]
}

private func evaNameplateD() -> DashPath {
    return evaOutlines(0, [
        "180,16 196,16 196,20 208,20 208,24 216,24 216,28 224,28 224,32 240,36 240,52 224,52 224,56 220,56 220,60 216,60 216,64 212,64 212,68 208,68 208,72 204,72 204,76 200,76 200,80 196,80 196,84 192,84 192,88 188,88 188,92 176,100 176,104 180,104 180,100 184,100 184,96 188,96 188,92 192,92 200,80 204,80 204,84 212,84 212,88 216,88 216,92 220,92 228,104 236,104 236,120 224,128 224,136 228,136 228,140 236,140 236,136 252,136 252,60 248,60 248,20 252,20 252,16 308,24 308,28 312,28 312,40 324,40 324,44 332,44 332,48 348,52 348,56 352,56 352,60 364,68 364,92 360,92 360,104 368,104 372,112 380,112 380,116 388,120 388,132 368,132 368,136 344,136 344,140 300,144 300,192 304,192 304,208 312,204 312,192 316,192 316,180 320,180 320,160 324,160 324,152 344,152 344,156 368,160 368,164 376,164 376,168 384,172 376,184 368,184 368,188 364,188 364,196 360,196 360,204 356,204 356,212 352,212 352,224 348,224 348,232 344,232 340,248 336,248 336,252 332,252 332,260 328,260 328,276 332,276 332,284 340,288 340,296 344,296 344,300 352,300 352,292 356,292 356,284 360,284 360,276 364,276 364,268 368,268 368,260 372,260 376,244 388,244 388,264 384,264 384,284 380,284 380,308 376,308 376,332 380,332 380,336 384,336 384,344 388,344 388,360 384,360 384,368 380,368 376,376 352,376 352,372 344,372 344,368 340,368 340,364 336,364 336,360 332,360 332,356 328,356 328,352 324,352 324,348 312,340 312,332 300,324 296,308 292,308 292,312 288,312 280,324 272,324 272,328 268,328 260,340 252,340 248,348 240,348 236,356 228,356 228,360 220,360 220,364 212,364 212,368 204,368 204,372 188,372 188,360 192,360 192,356 200,356 200,352 204,352 212,340 220,340 220,336 224,336 224,332 228,332 228,328 232,328 232,324 236,324 236,320 240,320 240,316 252,308 252,300 256,300 256,296 268,288 268,280 276,276 276,264 272,264 272,252 268,252 268,240 264,240 260,200 256,200 256,164 252,164 252,152 224,160 224,196 228,196 228,248 224,248 224,252 216,252 216,256 220,256 220,260 224,260 224,264 228,264 228,268 232,268 232,272 236,272 236,276 240,276 248,288 244,288 244,292 156,292 156,376 148,376 148,380 112,380 112,376 108,376 108,292 36,292 36,296 24,296 24,284 20,284 20,276 24,276 24,272 36,272 36,276 108,276 108,236 88,236 88,248 84,248 84,256 44,256 44,252 40,252 40,80 48,80 48,84 56,84 56,88 60,88 60,80 56,80 52,56 48,56 48,48 44,48 44,40 40,40 36,24 40,24 40,20 48,20 48,24 64,28 68,36 76,36 80,44 88,44 88,48 96,52 96,60 100,60 100,84 96,84 96,92 92,92 84,104 152,104 152,92 156,92 156,84 160,84 160,76 164,76 164,64 168,64 168,56 172,56 172,40 176,40",
        "1516,16 1556,20 1556,24 1572,24 1572,28 1580,32 1580,40 1576,40 1576,44 1564,44 1564,48 1556,48 1556,56 1552,56 1552,60 1548,60 1540,72 1560,72 1560,68 1564,68 1564,64 1568,64 1576,52 1584,52 1584,56 1592,56 1592,60 1596,60 1596,64 1600,64 1600,68 1612,76 1612,88 1668,88 1668,40 1664,40 1664,20 1692,20 1692,24 1724,24 1724,28 1732,28 1732,40 1728,40 1724,48 1716,48 1716,88 1736,88 1736,84 1740,84 1740,80 1744,80 1744,76 1748,76 1748,72 1752,72 1760,60 1768,60 1768,64 1776,64 1784,76 1792,76 1800,88 1808,88 1808,92 1812,92 1812,100 1808,100 1808,104 1608,104 1608,96 1604,96 1604,160 1624,160 1624,172 1616,172 1616,176 1608,176 1608,180 1604,180 1604,332 1608,332 1608,324 1612,324 1612,312 1616,312 1616,300 1620,300 1620,284 1624,284 1624,252 1628,252 1628,120 1644,120 1644,124 1652,124 1652,128 1660,128 1660,132 1668,132 1668,136 1676,136 1676,140 1712,140 1712,136 1720,132 1720,124 1724,124 1724,120 1740,120 1744,128 1752,128 1752,132 1756,132 1756,136 1760,136 1760,140 1772,148 1772,152 1768,152 1768,160 1760,160 1760,168 1756,168 1756,324 1760,324 1760,328 1768,324 1768,312 1772,312 1772,296 1776,296 1776,276 1780,276 1780,256 1784,256 1784,244 1796,244 1796,320 1812,328 1812,356 1808,356 1800,368 1780,368 1780,372 1728,372 1728,368 1720,368 1720,364 1712,360 1712,352 1708,352 1708,156 1680,156 1680,180 1676,180 1676,244 1672,244 1672,268 1668,268 1668,284 1664,284 1664,296 1660,296 1660,308 1656,308 1652,324 1640,332 1640,340 1636,340 1636,344 1632,344 1624,356 1616,356 1616,360 1612,360 1608,368 1600,368 1596,376 1588,376 1588,380 1576,380 1572,372 1576,372 1584,360 1576,360 1576,364 1568,364 1568,368 1548,368 1548,364 1544,364 1544,352 1540,352 1540,344 1536,344 1536,340 1528,340 1528,336 1516,336 1516,332 1504,332 1504,320 1560,320 1560,196 1552,196 1552,304 1548,304 1544,312 1520,312 1520,308 1516,308 1516,208 1512,208 1512,212 1508,212 1508,260 1504,260 1504,280 1500,280 1500,296 1496,296 1496,304 1492,304 1492,316 1488,316 1488,324 1484,324 1480,340 1472,344 1472,352 1468,352 1468,356 1464,356 1464,360 1460,360 1460,364 1456,364 1448,376 1440,376 1440,372 1436,372 1436,368 1440,368 1440,356 1444,356 1444,348 1448,348 1448,340 1452,340 1456,312 1460,312 1460,288 1464,288 1464,236 1468,236 1468,228 1464,228 1460,236 1452,236 1452,232 1448,232 1448,224 1444,224 1444,212 1440,212 1440,196 1436,196 1436,180 1468,180 1468,60 1464,60 1464,52 1480,52 1480,56 1488,56 1488,60 1496,60 1496,64 1504,64 1504,68 1512,72 1512,56 1516,56",
        "512,12 524,12 524,16 532,16 532,20 544,20 544,24 552,24 552,28 560,28 560,32 620,32 620,24 624,24 632,12 644,12 644,16 652,16 660,28 668,28 668,32 676,36 676,48 664,56 664,136 656,136 656,140 620,140 620,136 616,136 616,128 560,128 560,148 564,148 564,152 652,152 652,148 656,148 656,144 660,144 660,140 664,140 672,128 676,128 684,140 692,140 692,132 688,132 688,124 692,124 692,24 688,24 688,16 692,16 692,12 704,12 704,16 712,16 712,20 720,20 720,24 728,24 728,28 736,28 736,32 800,32 800,28 808,24 808,16 812,16 812,12 824,12 824,16 832,16 836,24 844,24 844,28 856,36 856,52 848,56 848,352 844,352 840,368 832,368 832,372 824,372 824,376 792,380 792,376 788,376 788,356 784,356 784,348 780,348 776,340 772,340 768,348 760,348 760,352 748,352 748,356 724,356 724,352 720,352 720,340 716,340 716,332 712,332 712,328 700,328 700,324 688,324 688,316 680,316 680,320 672,320 672,324 664,324 664,328 656,328 656,332 644,332 644,336 636,336 636,340 624,340 624,344 616,344 616,348 604,348 604,352 596,352 588,368 576,368 576,360 572,360 572,344 568,344 564,312 592,312 592,300 588,300 588,276 584,276 584,268 572,260 572,252 576,252 576,184 572,184 572,176 576,176 576,172 584,172 584,176 596,176 596,180 604,180 604,184 612,184 612,188 648,188 648,184 652,184 660,172 668,172 668,176 676,176 676,180 680,180 684,188 692,188 692,192 736,192 736,156 732,156 732,144 736,144 736,140 748,140 748,144 780,144 780,148 788,148 788,152 792,152 792,160 788,160 788,164 780,164 780,180 784,180 784,176 800,180 800,128 740,128 732,140 692,140 692,144 696,144 696,148 708,156 708,168 568,168 568,172 560,168 560,376 556,376 556,380 512,380 512,372 508,372 508,356 512,356 512,24 508,24 508,16 512,16",
        "1268,20 1284,20 1284,24 1296,24 1296,28 1312,28 1312,32 1324,32 1324,36 1332,40 1332,48 1328,48 1328,52 1312,56 1312,64 1304,68 1304,76 1296,80 1296,88 1288,92 1288,100 1284,100 1284,104 1276,108 1276,116 1272,116 1272,120 1268,120 1268,124 1256,132 1256,140 1252,140 1252,144 1240,152 1240,156 1244,156 1244,160 1248,160 1256,172 1264,172 1264,176 1268,176 1268,180 1280,188 1280,196 1284,196 1284,200 1296,208 1296,216 1308,224 1308,232 1312,232 1312,240 1316,240 1316,276 1312,276 1308,292 1304,292 1300,300 1292,300 1292,304 1280,304 1280,300 1272,296 1268,264 1264,264 1264,252 1260,252 1256,228 1252,228 1252,220 1248,220 1248,208 1244,208 1244,200 1240,200 1240,192 1236,192 1232,176 1224,172 1224,164 1220,164 1220,156 1216,156 1216,148 1212,148 1212,140 1216,140 1216,136 1224,136 1224,140 1228,140 1228,132 1232,132 1232,124 1236,124 1236,112 1240,112 1240,104 1244,104 1244,92 1248,92 1248,84 1252,84 1252,72 1256,72 1256,60 1260,60 1260,44 1264,44 1264,28 1268,28",
        "1192,20 1208,20 1208,24 1224,24 1224,28 1240,28 1240,32 1252,32 1252,36 1256,36 1256,48 1236,56 1236,64 1232,64 1228,80 1220,84 1220,92 1212,96 1212,104 1204,108 1204,116 1192,124 1192,132 1188,132 1188,136 1176,144 1176,152 1172,152 1172,160 1176,160 1176,164 1180,164 1180,168 1184,168 1184,172 1188,172 1188,176 1192,176 1192,180 1204,188 1204,196 1208,196 1208,200 1220,208 1220,216 1228,220 1228,228 1232,228 1232,236 1236,236 1240,268 1236,268 1236,280 1232,280 1232,288 1228,288 1228,296 1224,296 1220,304 1196,304 1196,296 1192,296 1192,276 1188,276 1188,256 1184,256 1184,240 1180,240 1180,228 1176,228 1176,216 1172,216 1168,192 1164,192 1164,184 1160,184 1160,176 1156,176 1152,160 1148,160 1148,156 1144,156 1144,148 1140,148 1140,140 1144,140 1144,136 1152,136 1152,140 1156,140 1156,136 1160,136 1160,128 1164,128 1164,116 1168,116 1168,104 1172,104 1172,92 1176,92 1176,80 1180,80 1180,68 1184,68 1184,56 1188,56",
        "1116,20 1136,20 1136,24 1168,28 1168,32 1180,32 1180,40 1184,40 1176,52 1164,52 1164,60 1160,60 1156,76 1148,80 1144,96 1136,100 1136,108 1128,112 1128,120 1120,124 1120,132 1112,136 1112,144 1100,152 1100,160 1104,160 1104,164 1108,164 1108,168 1120,176 1120,184 1124,184 1124,188 1132,192 1132,200 1144,208 1144,216 1152,220 1152,228 1156,228 1156,236 1160,236 1160,248 1164,248 1164,276 1160,276 1160,288 1156,288 1156,292 1152,292 1152,300 1148,300 1148,304 1140,304 1140,308 1124,308 1124,304 1120,304 1120,292 1116,292 1116,268 1112,268 1112,248 1108,248 1108,232 1104,232 1104,220 1100,220 1100,204 1096,204 1096,196 1092,196 1092,184 1088,184 1088,176 1084,176 1084,168 1080,168 1080,160 1076,160 1076,152 1072,152 1072,140 1076,140 1076,136 1080,136 1080,140 1088,140 1088,128 1092,128 1092,116 1096,116 1096,104 1100,104 1100,88 1104,88 1104,72 1108,72 1108,56 1112,56 1112,32 1116,32",
        "1032,148 1040,148 1044,156 1052,156 1056,164 1064,164 1064,168 1076,176 1076,188 1064,196 1064,288 1068,288 1068,296 1072,296 1080,308 1088,308 1088,312 1100,312 1100,316 1120,316 1120,320 1256,320 1256,316 1316,316 1316,312 1340,312 1340,324 1336,324 1336,328 1332,328 1332,332 1320,340 1320,348 1316,348 1316,364 1312,364 1312,368 1156,368 1156,364 1124,364 1124,360 1100,356 1100,352 1092,352 1088,344 1080,344 1080,340 1068,332 1068,324 1060,320 1056,304 1048,300 1048,308 1036,316 1036,324 1024,332 1024,340 1020,340 1020,344 1008,352 1008,372 1004,372 1004,376 992,376 992,372 984,368 984,356 980,356 980,348 976,348 976,340 972,340 972,332 968,332 964,316 968,316 968,312 980,312 980,308 988,308 988,304 996,304 996,300 1004,300 1004,296 1012,292 1012,188 976,188 976,192 972,192 972,188 968,188 968,172 1016,172 1016,168 1020,168 1020,160 1024,160",
        "984,20 992,20 992,24 1004,24 1004,28 1012,28 1012,32 1028,36 1032,44 1048,48 1048,52 1060,60 1060,68 1064,68 1064,76 1068,76 1068,92 1064,92 1064,104 1056,108 1056,116 1048,116 1048,120 1040,120 1040,124 1024,120 1024,112 1020,112 1020,100 1016,100 1016,88 1012,88 1012,80 1008,80 1008,68 1004,68 1000,52 992,48 992,40 980,32 980,24 984,24",
        "676,268 688,268 688,272 692,272 692,280 688,280 688,284 680,284 680,288 672,288 664,300 688,300 688,296 700,296 700,308 696,308 696,312 736,312 736,276 732,276 732,284 728,284 728,288 720,288 720,292 708,292 708,288 704,288 704,280 700,280 700,244 696,244 696,232 692,232 692,228 688,228 688,260 680,260",
        "96,16 108,16 108,20 124,24 128,32 136,32 136,36 140,36 140,40 152,48 152,60 156,60 156,68 152,68 152,80 148,80 148,88 144,88 140,96 132,96 132,100 124,100 124,96 116,92 116,84 112,84 108,48 104,48 104,36 100,36 100,32 96,32 96,24 92,24",
        "1548,168 1560,168 1560,144 1556,144 1556,152 1552,152 1552,160 1548,160 1544,168 1532,168 1532,164 1524,160 1524,132 1520,132 1520,116 1516,116 1516,104 1512,104 1512,176 1516,176 1516,172 1548,172",
        "640,260 648,260 648,256 616,256 616,264 608,264 608,268 612,268 612,272 624,280 624,288 628,288 628,300 624,300 624,308 632,304 636,276 640,276",
        "1520,92 1524,92 1524,96 1532,96 1532,100 1536,100 1536,104 1540,104 1540,108 1544,108 1544,112 1556,120 1556,132 1560,132 1560,88 1520,88",
        "328,116 332,116 332,108 324,104 320,72 316,72 316,64 312,64 308,48 300,44 300,48 296,48 296,128 316,128 316,124 328,124",
        "688,216 704,216 708,224 716,224 716,228 720,228 720,232 724,232 724,236 736,244 736,208 692,208",
        "192,260 196,260 196,256 184,256 184,252 180,252 180,236 156,236 156,276 180,276 180,272 184,272",
        "560,72 616,72 616,48 560,48",
        "740,72 800,72 800,48 740,48",
        "560,112 616,112 616,88 560,88",
        "740,112 800,112 800,88 740,88",
        "88,160 108,160 108,120 88,120",
        "156,160 180,160 180,120 156,120",
        "88,220 108,220 108,176 88,176",
        "156,220 180,220 180,176 156,176",
        "616,240 648,240 648,204 616,204",
        "780,328 800,328 800,208 780,208"
    ])[0]
}

private func evaNameplateS() -> DashPath {
    return evaOutlines(0, [
        "652,16 668,16 668,20 680,20 680,24 688,24 688,28 696,28 696,32 712,36 712,52 696,52 696,56 692,56 692,60 688,60 688,64 684,64 684,68 680,68 680,72 676,72 676,76 672,76 672,80 668,80 668,84 664,84 664,88 660,88 660,92 648,100 648,104 652,104 652,100 656,100 656,96 660,96 660,92 664,92 672,80 676,80 676,84 684,84 684,88 688,88 688,92 692,92 700,104 708,104 708,120 696,128 696,136 700,136 700,140 708,140 708,136 724,136 724,60 720,60 720,20 724,20 724,16 780,24 780,28 784,28 784,40 796,40 796,44 804,44 804,48 820,52 820,56 824,56 824,60 836,68 836,92 832,92 832,104 840,104 844,112 852,112 852,116 860,120 860,132 840,132 840,136 816,136 816,140 772,144 772,192 776,192 776,208 784,204 784,192 788,192 788,180 792,180 792,160 796,160 796,152 816,152 816,156 840,160 840,164 848,164 848,168 856,172 848,184 840,184 840,188 836,188 836,196 832,196 832,204 828,204 828,212 824,212 824,224 820,224 820,232 816,232 812,248 808,248 808,252 804,252 804,260 800,260 800,276 804,276 804,284 812,288 812,296 816,296 816,300 824,300 824,292 828,292 828,284 832,284 832,276 836,276 836,268 840,268 840,260 844,260 848,244 860,244 860,264 856,264 856,284 852,284 852,308 848,308 848,332 852,332 852,336 856,336 856,344 860,344 860,360 856,360 856,368 852,368 848,376 824,376 824,372 816,372 816,368 812,368 812,364 808,364 808,360 804,360 804,356 800,356 800,352 796,352 796,348 784,340 784,332 772,324 768,308 764,308 764,312 760,312 752,324 744,324 744,328 740,328 732,340 724,340 720,348 712,348 708,356 700,356 700,360 692,360 692,364 684,364 684,368 676,368 676,372 660,372 660,360 664,360 664,356 672,356 672,352 676,352 684,340 692,340 692,336 696,336 696,332 700,332 700,328 704,328 704,324 708,324 708,320 712,320 712,316 724,308 724,300 728,300 728,296 740,288 740,280 748,276 748,264 744,264 744,252 740,252 740,240 736,240 732,200 728,200 728,164 724,164 724,152 696,160 696,196 700,196 700,248 696,248 696,252 688,252 688,256 692,256 692,260 696,260 696,264 700,264 700,268 704,268 704,272 708,272 708,276 712,276 720,288 716,288 716,292 628,292 628,376 620,376 620,380 584,380 584,376 580,376 580,292 508,292 508,296 496,296 496,284 492,284 492,276 496,276 496,272 508,272 508,276 580,276 580,236 560,236 560,248 556,248 556,256 516,256 516,252 512,252 512,80 520,80 520,84 528,84 528,88 532,88 532,80 528,80 524,56 520,56 520,48 516,48 516,40 512,40 508,24 512,24 512,20 520,20 520,24 536,28 540,36 548,36 552,44 560,44 560,48 568,52 568,60 572,60 572,84 568,84 568,92 564,92 556,104 624,104 624,92 628,92 628,84 632,84 632,76 636,76 636,64 640,64 640,56 644,56 644,40 648,40",
        "1644,12 1664,12 1664,16 1696,16 1696,20 1704,24 1704,32 1700,32 1700,36 1692,36 1692,60 1732,60 1732,56 1736,56 1736,52 1740,52 1740,48 1744,48 1744,44 1748,44 1756,32 1768,32 1768,36 1772,36 1780,48 1788,48 1788,52 1792,52 1792,56 1796,56 1796,60 1808,68 1804,76 1692,76 1692,108 1728,108 1728,104 1736,100 1736,92 1740,92 1740,88 1752,88 1756,96 1764,96 1768,104 1776,104 1776,108 1784,112 1784,128 1776,128 1776,132 1772,132 1772,208 1768,208 1768,212 1756,212 1756,216 1732,216 1732,212 1724,208 1724,196 1688,196 1688,208 1696,208 1696,212 1708,212 1708,216 1720,216 1720,220 1732,220 1732,224 1740,224 1740,228 1748,228 1748,232 1760,232 1764,240 1772,240 1772,244 1776,244 1776,248 1788,256 1788,288 1784,288 1784,296 1780,296 1776,304 1768,304 1768,308 1764,308 1764,304 1756,304 1756,300 1752,300 1752,292 1744,288 1744,280 1736,276 1736,268 1732,268 1732,264 1728,264 1728,260 1724,260 1724,256 1720,256 1720,252 1716,252 1716,248 1712,248 1712,244 1708,244 1708,240 1704,240 1696,228 1688,228 1688,248 1692,248 1692,304 1688,304 1688,312 1684,312 1684,316 1644,316 1644,312 1640,312 1644,248 1636,248 1628,260 1620,260 1620,264 1616,264 1616,268 1608,268 1604,276 1588,280 1584,288 1572,288 1572,292 1564,292 1564,296 1552,296 1548,304 1552,304 1556,312 1564,312 1564,316 1580,316 1580,320 1740,320 1740,316 1800,316 1800,312 1812,312 1812,328 1804,328 1804,332 1792,340 1792,356 1788,356 1788,364 1784,364 1784,368 1612,368 1612,364 1592,364 1592,360 1580,360 1580,356 1564,352 1556,340 1548,340 1548,332 1536,324 1536,316 1528,312 1528,304 1520,304 1520,308 1516,308 1516,316 1512,316 1512,320 1500,328 1500,336 1496,336 1496,340 1484,348 1484,356 1480,356 1480,372 1476,372 1476,376 1468,376 1468,372 1460,368 1460,360 1456,360 1456,352 1452,352 1452,344 1448,344 1448,336 1444,336 1444,328 1440,328 1440,320 1436,320 1436,316 1440,316 1440,312 1448,312 1448,308 1460,308 1460,304 1476,300 1480,292 1488,292 1488,192 1452,192 1452,196 1444,196 1444,188 1440,188 1440,172 1456,172 1456,176 1488,176 1488,172 1492,172 1492,168 1496,168 1496,164 1500,164 1508,152 1516,152 1516,156 1524,156 1532,168 1540,168 1540,172 1552,180 1552,188 1548,188 1548,192 1536,200 1536,288 1552,284 1552,280 1556,280 1556,276 1560,276 1568,264 1576,264 1576,260 1580,260 1580,256 1584,256 1584,252 1596,244 1596,236 1600,236 1600,232 1604,232 1604,228 1616,220 1616,212 1620,212 1620,208 1624,208 1624,200 1628,200 1628,196 1612,196 1608,212 1600,212 1600,216 1568,216 1568,212 1564,212 1564,88 1576,88 1576,92 1584,92 1584,96 1592,96 1592,100 1600,100 1600,104 1608,104 1608,108 1644,108 1644,76 1556,76 1556,80 1548,80 1548,76 1544,76 1544,56 1556,56 1556,60 1644,60 1644,36 1640,36 1640,16 1644,16",
        "212,12 228,12 228,16 240,16 240,20 252,20 252,24 264,24 264,28 272,28 272,44 264,44 264,48 252,48 244,64 320,64 320,60 328,56 328,48 332,48 332,44 336,44 344,32 352,32 352,36 356,36 364,48 372,48 372,52 376,52 376,56 380,56 380,60 392,68 392,80 232,80 232,84 224,88 224,96 232,96 232,100 240,100 240,104 248,104 248,108 312,108 312,104 316,104 316,96 320,96 324,88 336,88 336,92 344,92 344,96 348,96 356,108 364,108 364,116 368,116 368,120 356,128 356,204 352,204 352,208 344,208 344,212 316,212 316,208 312,208 312,200 308,200 308,192 252,192 252,204 248,204 244,212 208,212 208,208 204,208 204,112 200,112 192,124 184,124 184,128 180,128 180,132 192,140 192,152 188,152 188,156 180,156 180,212 192,212 196,220 204,220 204,224 212,224 212,228 236,228 236,224 240,224 248,212 264,216 264,220 268,220 272,228 280,228 280,232 284,232 284,224 280,224 280,216 284,216 284,212 296,212 296,216 312,220 316,228 344,228 344,224 348,224 356,212 368,212 372,220 380,220 380,224 392,232 392,244 380,252 380,324 384,324 384,368 380,368 380,372 372,372 372,376 348,376 348,372 344,372 344,364 340,364 340,348 324,348 324,364 320,364 320,372 308,372 308,376 288,376 288,372 280,368 280,336 284,336 284,244 276,244 276,368 272,368 272,372 260,372 260,376 240,376 240,372 236,372 236,348 216,348 216,376 204,376 204,380 184,380 184,376 180,376 180,368 176,368 176,348 180,348 176,340 84,340 80,368 72,368 72,372 40,372 40,368 36,368 36,20 48,20 48,24 56,24 60,32 76,36 80,44 136,44 136,40 140,40 140,36 152,28 152,20 168,20 168,24 172,24 172,28 176,28 176,32 180,32 180,36 184,36 184,40 188,40 188,44 200,52 200,44 204,44 204,32 208,32 208,16 212,16",
        "1028,16 1064,16 1064,20 1088,20 1088,24 1096,28 1096,32 1092,32 1092,40 1084,40 1084,44 1080,44 1080,76 1076,76 1076,96 1108,96 1108,92 1116,88 1116,80 1120,80 1120,76 1136,76 1144,88 1152,88 1152,92 1164,100 1164,116 1156,116 1156,120 1152,120 1152,208 1148,208 1148,260 1144,260 1144,296 1140,296 1140,320 1136,320 1136,332 1132,332 1128,348 1124,348 1116,360 1108,360 1108,364 1096,364 1096,368 1072,368 1072,364 1068,364 1068,348 1064,348 1064,340 1060,340 1060,336 1052,336 1052,332 1040,332 1040,328 1028,328 1028,324 1020,320 1020,324 1008,332 1008,340 1004,340 1004,344 1000,344 1000,348 996,348 996,352 992,352 992,356 988,356 988,360 984,360 976,372 968,372 968,368 964,368 964,360 968,360 968,352 976,348 976,340 980,340 980,332 984,332 984,324 988,324 988,316 992,316 992,308 996,308 1000,284 1004,284 1004,276 1008,276 1008,260 1012,260 1012,244 1016,244 1016,224 1020,224 1020,196 1024,196 1024,144 1028,144 1028,112 988,112 988,116 976,116 976,112 972,112 972,92 984,92 984,96 1028,96",
        "1168,52 1180,52 1180,56 1188,56 1188,60 1204,64 1204,68 1208,68 1208,72 1216,72 1216,76 1264,76 1264,72 1268,72 1268,68 1272,68 1272,64 1276,64 1276,60 1288,52 1288,56 1296,56 1304,68 1312,68 1312,72 1316,72 1316,76 1328,84 1328,88 1324,88 1324,96 1316,96 1316,104 1312,104 1316,356 1312,356 1308,364 1268,364 1268,360 1264,360 1264,336 1220,336 1220,364 1212,364 1212,368 1176,368 1176,364 1168,360 1168,312 1172,312 1172,96 1168,96",
        "1452,20 1468,20 1468,24 1476,24 1476,28 1484,28 1484,32 1492,32 1492,36 1508,40 1512,48 1520,48 1520,52 1524,52 1524,56 1536,64 1536,72 1540,72 1540,104 1532,108 1532,116 1528,116 1528,120 1520,120 1520,124 1512,124 1512,128 1496,124 1496,116 1492,116 1492,100 1488,100 1488,88 1484,88 1484,76 1480,76 1480,68 1476,68 1472,52 1464,48 1464,40 1452,32",
        "568,16 580,16 580,20 596,24 600,32 608,32 608,36 612,36 612,40 624,48 624,60 628,60 628,68 624,68 624,80 620,80 620,88 616,88 612,96 604,96 604,100 596,100 596,96 588,92 588,84 584,84 580,48 576,48 576,36 572,36 572,32 568,32 568,24 564,24",
        "1100,188 1104,188 1104,112 1076,112 1072,188 1068,188 1068,212 1064,212 1060,244 1056,244 1052,268 1048,268 1048,276 1044,276 1044,284 1040,284 1040,292 1036,292 1036,300 1028,304 1028,312 1024,312 1024,316 1028,316 1028,312 1040,312 1040,316 1088,316 1088,308 1092,308 1092,288 1096,288 1096,252 1100,252",
        "192,68 196,68 196,60 140,60 140,132 144,132 144,128 148,128 156,116 164,116 164,120 172,116 172,108 180,104 180,96 184,96 184,88 188,88 188,76 192,76",
        "800,116 804,116 804,108 796,104 792,72 788,72 788,64 784,64 780,48 772,44 772,48 768,48 768,128 788,128 788,124 800,124",
        "664,260 668,260 668,256 656,256 656,252 652,252 652,236 628,236 628,276 652,276 652,272 656,272",
        "152,304 164,304 164,308 172,312 172,320 180,320 180,248 172,248 172,252 140,252 140,316 144,316",
        "1688,180 1724,180 1724,124 1692,124 1692,136 1688,136",
        "84,132 96,132 96,60 84,60",
        "560,160 580,160 580,120 560,120",
        "628,160 652,160 652,120 628,120",
        "252,176 308,176 308,124 252,124",
        "1612,180 1644,180 1644,124 1612,124",
        "84,220 136,220 136,148 84,148",
        "560,220 580,220 580,176 560,176",
        "628,220 652,220 652,176 628,176",
        "1220,320 1264,320 1264,92 1220,92",
        "84,324 96,324 96,236 84,236",
        "216,332 236,332 236,244 216,244",
        "324,332 340,332 340,244 324,244"
    ])[0]
}

private func evaNameplateX1() -> DashPath {
    return evaOutlines(0, [
        "1108,12 1124,12 1124,16 1132,16 1132,20 1144,20 1144,24 1152,24 1156,32 1164,32 1164,36 1172,40 1172,48 1176,48 1176,64 1172,64 1172,72 1168,72 1160,84 1192,84 1192,80 1196,80 1196,72 1200,72 1200,64 1204,64 1204,56 1208,56 1208,48 1212,48 1212,40 1216,40 1220,16 1224,16 1224,12 1232,12 1232,16 1260,20 1260,24 1272,24 1272,28 1288,32 1288,44 1284,44 1284,48 1268,48 1268,52 1260,52 1260,56 1256,56 1256,60 1252,60 1244,72 1236,72 1236,76 1232,76 1232,80 1224,80 1224,84 1264,84 1264,80 1268,80 1268,76 1272,76 1272,72 1276,72 1276,68 1288,60 1288,64 1296,64 1304,76 1312,76 1312,80 1316,80 1324,92 1332,92 1332,100 1336,100 1336,112 1328,112 1328,116 1300,116 1300,120 1292,120 1288,128 1272,132 1272,136 1260,144 1260,152 1256,152 1256,212 1260,212 1260,276 1256,276 1256,284 1248,284 1248,288 1212,288 1212,284 1208,284 1208,328 1272,328 1272,324 1280,324 1280,316 1284,316 1284,308 1288,308 1288,296 1292,296 1292,284 1296,284 1300,260 1304,260 1304,256 1316,256 1316,308 1312,308 1312,320 1316,320 1316,324 1324,324 1324,328 1328,328 1328,336 1332,336 1332,348 1328,348 1328,356 1324,356 1316,368 1300,368 1300,372 1180,372 1180,368 1168,368 1168,364 1160,360 1160,272 1132,272 1132,276 1148,276 1148,280 1152,280 1152,292 1148,292 1148,296 1136,296 1136,300 1132,300 1132,308 1128,308 1128,316 1120,320 1120,328 1116,328 1108,340 1100,340 1096,348 1088,348 1084,356 1076,356 1076,360 1068,360 1068,364 1056,364 1056,368 1044,368 1044,372 1028,372 1028,376 1000,376 1000,380 972,380 972,376 968,376 968,368 976,368 976,364 988,364 988,360 1000,360 1000,356 1012,356 1012,352 1020,352 1020,348 1036,344 1040,336 1048,336 1048,332 1052,332 1052,328 1056,328 1056,324 1060,324 1060,320 1064,320 1064,316 1076,308 1076,300 1080,300 1080,292 1084,292 1084,288 1044,288 1044,284 1040,284 1040,104 1048,104 1048,108 1060,108 1060,112 1068,112 1068,116 1076,116 1076,120 1088,120 1088,124 1208,124 1208,120 1212,120 1212,116 1216,116 1224,104 1240,108 1240,112 1244,112 1244,116 1252,116 1252,120 1256,120 1256,112 1260,112 1260,100 1032,100 1028,136 1024,136 1024,148 1020,148 1020,156 1016,156 1012,164 1004,164 1004,168 984,168 984,164 976,160 976,152 972,152 972,124 976,124 976,116 992,112 992,108 996,108 996,104 1008,96 1008,88 1012,88 1012,68 1016,68 1016,64 1028,64 1028,80 1032,80 1032,84 1056,84 1056,76 1052,76 1052,64 1048,64 1048,56 1044,56 1040,40 1028,32 1024,16 1044,16 1044,20 1068,24 1068,28 1084,32 1084,36 1096,44 1096,56 1100,56 1100,64 1096,64 1096,72 1092,72 1092,80 1088,80 1088,84 1136,84 1136,80 1132,80 1132,72 1128,72 1124,48 1120,48 1116,32 1112,32 1112,28 1108,28 1108,20 1104,20",
        "1584,8 1588,8 1588,12 1596,12 1596,16 1600,16 1600,20 1604,20 1604,24 1608,24 1616,36 1624,36 1624,12 1632,12 1632,16 1640,16 1640,20 1648,20 1648,24 1656,24 1656,28 1664,28 1664,32 1672,32 1672,36 1744,36 1744,32 1748,32 1748,28 1752,28 1752,24 1756,24 1756,20 1768,12 1768,16 1776,16 1784,28 1792,28 1792,32 1804,40 1804,52 1800,52 1800,56 1792,56 1792,164 1788,164 1784,172 1748,172 1748,168 1744,168 1744,156 1672,156 1672,168 1664,168 1664,172 1644,172 1644,176 1652,176 1652,180 1668,180 1668,184 1684,188 1684,164 1688,164 1688,160 1692,160 1692,164 1728,164 1728,168 1740,168 1740,172 1744,172 1744,184 1740,184 1740,188 1732,188 1732,220 1748,220 1748,212 1752,212 1752,208 1756,208 1756,204 1760,204 1760,200 1772,192 1772,196 1780,196 1780,200 1784,200 1784,204 1788,204 1788,208 1792,208 1792,212 1796,212 1796,216 1808,224 1808,236 1732,236 1732,280 1740,280 1740,276 1744,276 1744,272 1748,272 1748,268 1752,268 1752,264 1756,264 1756,260 1768,252 1768,256 1776,256 1776,260 1780,260 1780,264 1784,264 1784,268 1788,268 1788,272 1792,272 1792,276 1804,284 1804,292 1800,292 1800,296 1732,296 1732,348 1752,348 1752,340 1756,340 1756,336 1760,336 1760,332 1764,332 1772,320 1780,320 1788,332 1796,332 1796,336 1800,336 1800,340 1804,340 1804,344 1816,352 1816,364 1620,364 1620,368 1612,364 1612,368 1608,368 1608,372 1600,372 1600,376 1576,376 1576,372 1568,368 1568,344 1500,344 1500,364 1496,364 1496,372 1492,372 1492,376 1476,376 1476,380 1468,380 1468,376 1460,376 1460,372 1456,372 1456,84 1468,84 1468,88 1476,88 1476,92 1484,92 1488,100 1496,100 1496,104 1500,104 1500,52 1452,52 1452,56 1448,56 1448,52 1444,52 1444,32 1456,32 1456,36 1560,36 1560,32 1564,32 1564,28 1568,28 1568,24 1572,24 1572,20 1576,20",
        "76,12 132,16 132,20 140,24 140,32 136,32 132,40 124,40 124,88 132,88 132,84 136,84 136,76 140,76 144,68 156,68 156,72 164,72 164,76 168,76 168,80 172,80 172,84 176,84 176,88 180,88 180,92 192,100 192,108 188,108 188,112 176,112 176,116 168,116 168,124 160,128 160,136 152,140 152,148 144,152 144,160 140,160 140,164 132,168 132,176 124,180 124,192 140,196 140,192 148,188 148,180 152,180 152,172 156,172 156,164 160,164 160,156 164,156 164,148 168,148 172,140 176,140 176,144 188,144 188,148 196,148 196,152 204,152 204,156 212,156 212,160 220,164 220,172 216,172 216,176 204,176 204,180 188,184 180,196 172,196 168,204 160,204 164,212 180,216 180,220 188,224 188,232 192,232 192,252 188,252 188,260 184,260 184,268 180,268 180,272 172,272 172,276 160,276 160,272 152,268 148,252 144,252 144,240 140,240 140,232 136,232 136,228 132,228 132,220 124,216 124,336 128,336 128,364 124,364 124,372 120,372 120,376 100,376 100,380 76,376 76,232 72,232 72,236 64,236 56,248 48,248 44,256 36,256 36,260 28,260 28,264 20,264 20,260 16,260 16,256 20,256 20,248 24,248 24,244 28,244 28,240 32,240 32,236 36,236 36,232 48,224 48,216 60,208 60,200 68,196 68,188 76,184 76,176 80,176 80,172 84,172 84,164 92,160 92,152 96,152 96,144 100,144 100,136 104,136 104,128 108,128 108,120 112,120 112,112 116,112 116,104 40,104 40,108 32,108 32,104 28,104 28,92 24,92 28,84 40,84 40,88 76,88",
        "344,32 352,32 356,40 364,40 372,52 380,52 380,56 388,60 388,76 384,76 384,80 376,80 372,228 368,228 364,300 360,300 360,320 356,320 356,332 352,332 348,348 344,348 336,360 320,364 320,368 304,368 304,372 280,372 280,368 276,368 276,356 272,356 272,348 268,348 264,340 256,340 256,336 244,336 244,332 232,332 232,328 220,328 220,316 300,320 300,316 304,316 304,308 308,308 308,288 312,288 312,260 316,260 316,216 320,216 324,72 284,72 284,108 280,108 280,148 276,148 276,172 272,172 272,192 268,192 268,208 264,208 264,220 260,220 260,232 256,232 252,256 248,256 248,264 244,264 240,280 232,284 232,292 224,296 224,304 220,304 220,308 216,308 216,312 204,320 204,328 200,328 200,332 192,332 192,336 188,336 188,340 184,340 184,344 180,344 172,356 164,356 164,360 160,360 160,364 152,364 148,372 132,376 132,372 128,372 128,364 132,364 132,360 136,360 136,356 140,356 140,352 144,352 144,348 156,340 156,332 168,324 168,316 176,312 176,304 180,304 180,296 184,296 184,288 188,288 188,280 192,280 192,272 196,272 196,264 200,264 200,252 204,252 204,240 208,240 208,228 212,228 212,216 216,216 216,200 220,200 220,176 224,176 224,152 228,152 228,100 232,100 232,72 188,72 188,76 176,76 176,64 172,64 172,56 176,56 176,52 184,52 184,56 324,56 324,52 328,52 328,48 332,48 332,44 336,44",
        "816,132 820,132 820,136 828,136 836,148 844,148 844,152 848,152 848,156 852,156 852,160 864,168 864,180 648,180 648,188 644,188 644,196 640,196 640,204 636,204 636,216 632,216 632,220 748,220 748,216 752,216 752,212 756,212 756,208 760,208 768,196 776,196 780,204 788,204 792,212 800,212 800,216 804,216 804,220 816,228 816,240 800,244 800,256 796,256 796,276 792,276 792,296 788,296 788,312 784,312 784,324 780,324 780,332 776,332 772,348 764,352 764,360 760,360 760,364 752,364 752,368 744,368 744,372 732,372 732,376 708,376 708,380 700,380 700,376 692,372 692,360 688,360 680,348 672,348 672,344 664,344 664,340 652,340 652,336 624,332 624,320 628,320 628,316 632,316 632,320 680,320 680,324 720,324 720,320 728,320 728,312 732,312 732,304 736,304 740,272 744,272 744,248 748,248 748,236 624,236 624,240 620,240 620,248 616,248 616,256 612,256 612,264 608,264 608,272 604,272 596,284 568,284 568,280 552,280 552,272 548,272 548,268 552,268 552,260 556,260 556,252 560,252 560,244 564,244 568,228 576,224 576,212 580,212 580,204 584,204 584,196 588,196 592,180 512,180 512,184 500,184 500,172 496,172 496,164 500,164 500,160 512,160 512,164 788,164 788,160 792,160 792,156 796,156 796,152 800,152 800,148 804,148 804,144 808,144",
        "556,12 564,12 564,16 576,16 576,20 584,20 584,24 592,24 592,28 600,28 600,32 608,32 608,36 748,36 748,28 752,28 760,16 768,16 768,12 772,12 772,16 780,16 788,28 796,28 796,32 808,40 808,56 800,56 800,60 796,60 796,144 792,144 792,148 784,148 784,152 752,152 752,148 744,144 744,132 608,132 608,148 600,148 600,152 560,152 560,148 556,148",
        "1496,272 1572,272 1572,240 1544,240 1544,236 1536,232 1536,120 1532,120 1532,144 1528,144 1528,188 1524,188 1524,208 1520,208 1520,220 1516,220 1516,232 1512,232 1512,240 1508,240 1508,244 1504,244 1504,252 1496,256",
        "1584,84 1600,88 1600,92 1604,92 1608,100 1616,100 1616,104 1620,104 1620,112 1624,112 1624,52 1568,52 1568,104 1580,96 1580,88 1584,88",
        "1612,344 1624,344 1624,348 1684,348 1684,296 1640,296 1640,300 1636,300 1636,296 1632,296 1632,288 1628,288 1628,280 1624,280 1624,284 1612,292",
        "1628,188 1632,188 1632,172 1628,172 1628,164 1624,164 1624,116 1612,124 1612,260 1616,260 1616,244 1620,244 1620,232 1624,232",
        "1632,276 1640,276 1640,280 1684,280 1684,236 1656,236 1652,252 1640,260 1640,268 1636,268",
        "1568,208 1572,208 1572,124 1564,120 1564,212 1568,212",
        "1672,88 1744,88 1744,52 1672,52",
        "1532,104 1536,104 1536,52 1532,52",
        "608,116 744,116 744,52 608,52",
        "1672,140 1744,140 1744,104 1672,104",
        "1088,168 1208,168 1208,140 1088,140",
        "1500,180 1504,180 1504,120 1500,120",
        "1088,212 1208,212 1208,184 1088,184",
        "1668,220 1684,220 1684,204 1676,204",
        "1088,256 1208,256 1208,228 1088,228",
        "1500,328 1572,328 1572,288 1500,288"
    ])[0]
}

private func evaNameplateX2() -> DashPath {
    return evaOutlines(0, [
        "1020,8 1024,8 1024,12 1036,12 1036,16 1044,16 1044,20 1056,20 1056,24 1064,24 1064,28 1236,28 1236,24 1244,20 1244,12 1248,12 1248,8 1256,8 1256,12 1264,12 1268,20 1276,20 1280,28 1288,28 1288,32 1292,32 1292,40 1296,40 1296,44 1292,44 1292,52 1284,52 1284,56 1280,56 1280,116 1284,116 1280,132 1284,132 1284,136 1292,136 1300,148 1308,148 1308,152 1316,156 1316,168 1292,168 1292,172 1300,172 1308,184 1316,184 1316,188 1320,188 1320,192 1324,192 1324,196 1328,196 1336,208 1332,208 1332,212 1220,212 1220,216 1224,216 1228,224 1236,224 1236,228 1252,232 1252,236 1264,236 1264,240 1276,240 1276,244 1336,248 1340,256 1336,256 1336,264 1328,264 1328,272 1320,276 1320,284 1316,284 1312,300 1296,300 1296,296 1288,296 1288,292 1280,292 1280,288 1264,284 1260,276 1252,276 1248,284 1236,284 1236,280 1232,280 1232,284 1224,284 1224,288 1212,288 1212,296 1232,296 1232,300 1256,304 1256,308 1264,308 1264,312 1272,312 1272,316 1280,320 1280,328 1284,328 1284,360 1280,360 1272,372 1260,372 1260,368 1252,368 1252,364 1248,364 1248,360 1244,360 1244,356 1240,356 1240,352 1236,352 1236,348 1232,348 1232,344 1228,344 1220,332 1212,332 1208,324 1200,324 1200,320 1196,320 1196,316 1188,316 1184,308 1176,308 1176,356 1172,356 1172,364 1168,364 1164,372 1156,372 1156,376 1144,376 1144,380 1116,380 1116,372 1112,372 1112,356 1108,356 1104,348 1080,344 1076,336 1072,336 1072,340 1064,340 1064,344 1056,344 1056,348 1048,348 1048,352 1040,352 1040,364 1036,364 1032,372 1024,372 1024,368 1020,368 1020,360 1016,360 1016,348 1012,348 1012,336 1008,336 1004,312 1020,312 1020,308 1048,308 1048,304 1068,304 1068,300 1080,300 1080,296 1076,296 1076,288 1072,288 1072,276 1068,276 1068,268 1064,268 1064,264 1056,264 1052,272 1044,272 1044,276 1036,276 1036,280 1028,280 1028,284 1020,284 1020,288 1012,288 1012,292 1000,292 1000,296 988,296 988,300 976,300 976,304 968,304 968,300 964,300 964,292 968,292 968,288 976,288 980,280 988,280 992,272 1000,272 1008,260 1016,260 1016,256 1020,256 1020,252 1024,252 1024,248 1028,248 1028,244 1032,244 1032,240 1036,240 1036,236 1040,236 1040,232 1044,232 1044,228 1056,220 1056,212 988,212 988,216 980,216 980,212 976,212 976,192 984,192 984,196 1072,196 1072,168 1008,168 1008,172 1004,172 1004,168 996,164 996,152 1000,152 1000,148 1008,148 1008,152 1072,152 1072,128 1068,128 1068,136 1020,136",
        "188,16 196,16 196,20 204,20 204,24 216,24 216,28 224,28 224,32 232,32 232,36 240,36 240,40 244,40 244,52 240,52 240,56 224,56 224,60 220,60 220,64 208,72 216,84 224,84 224,88 228,88 228,92 240,100 240,112 228,120 228,124 236,124 236,128 268,128 268,20 316,20 316,24 328,24 336,44 352,48 356,56 364,56 364,60 372,64 372,72 376,72 376,80 380,80 380,92 376,92 376,104 372,104 368,112 372,112 376,120 384,120 384,124 396,132 396,140 392,140 392,144 320,144 320,172 324,172 328,204 332,204 336,228 340,228 340,236 344,236 344,248 348,248 348,256 356,260 360,276 364,276 364,280 368,280 368,284 372,284 372,288 376,288 376,292 380,292 388,304 396,304 396,308 400,308 400,320 388,328 388,336 384,336 384,344 380,344 380,356 376,356 376,368 372,368 372,372 364,372 364,368 352,360 352,352 348,352 348,344 344,344 344,336 340,336 340,328 336,328 336,320 332,320 332,308 328,308 328,296 324,296 324,280 320,280 320,264 316,264 312,212 308,212 308,220 304,220 304,236 300,236 300,252 296,252 292,280 288,280 288,288 284,288 284,296 280,296 280,304 276,304 272,320 268,320 268,324 260,328 260,336 256,336 256,340 252,340 252,344 248,344 248,348 244,348 244,352 240,352 240,356 236,356 228,368 220,368 212,380 204,380 204,376 200,376 200,368 204,368 204,364 176,364 176,360 172,360 172,352 96,352 96,368 92,368 92,372 80,372 80,376 56,376 56,372 48,368 48,252 52,252 52,248 40,248 40,252 32,252 32,248 28,248 28,228 40,228 40,232 200,232 204,224 188,224 188,220 184,220 184,212 88,212 88,220 84,220 80,228 44,228 44,224 40,224 40,76 48,76 48,80 64,84 64,80 60,80 60,68 56,68 56,56 52,56 48,40 40,36 40,24 48,20 48,24 56,24 56,28 64,28 64,32 72,32 72,36 80,36 84,44 92,44 92,48 96,48 96,56 100,56 104,72 100,72 100,80 96,80 96,88 92,88 88,96 160,96 160,88 164,88 164,80 168,80 168,72 172,72 172,64 176,64 176,52 180,52 180,40 184,40 184,24 188,24",
        "1596,16 1632,16 1632,20 1656,20 1656,24 1664,24 1664,40 1648,44 1648,80 1700,80 1700,76 1712,68 1712,60 1716,60 1724,48 1740,52 1740,56 1744,56 1748,64 1756,64 1756,68 1760,68 1768,80 1776,80 1776,88 1780,88 1776,96 1648,96 1648,148 1728,148 1728,144 1732,144 1732,136 1736,136 1736,132 1740,132 1740,128 1744,128 1752,116 1760,116 1760,120 1768,120 1776,132 1784,132 1792,144 1800,144 1800,148 1808,152 1808,164 1648,164 1648,224 1692,224 1692,220 1696,220 1696,216 1708,208 1708,200 1712,200 1716,192 1732,192 1732,196 1736,196 1744,208 1752,208 1752,212 1756,212 1756,216 1760,216 1760,220 1772,228 1772,240 1648,240 1648,316 1768,316 1768,312 1804,312 1808,320 1804,320 1804,324 1800,324 1800,328 1788,336 1780,368 1668,368 1668,364 1636,364 1636,360 1612,356 1612,352 1596,348 1592,340 1584,340 1584,336 1580,336 1580,332 1576,332 1576,328 1572,328 1572,324 1568,324 1568,320 1556,312 1552,296 1544,292 1544,284 1540,284 1540,276 1536,276 1536,280 1532,280 1532,288 1528,288 1528,296 1524,296 1524,300 1520,300 1520,308 1512,312 1512,320 1508,320 1508,324 1504,324 1504,328 1500,328 1500,332 1496,332 1496,336 1492,336 1492,340 1488,340 1488,344 1484,344 1476,356 1468,356 1468,360 1464,360 1456,372 1448,372 1448,376 1436,376 1436,364 1440,364 1440,360 1444,360 1444,352 1456,344 1460,328 1468,324 1468,316 1472,316 1472,308 1476,308 1476,300 1480,300 1480,288 1484,288 1484,276 1488,276 1488,264 1492,264 1492,252 1496,252 1496,232 1500,232 1500,212 1504,212 1504,180 1548,184 1548,188 1564,188 1564,192 1572,192 1572,204 1556,212 1556,224 1552,224 1552,236 1548,236 1548,256 1552,256 1552,264 1560,268 1560,276 1564,276 1564,280 1568,280 1576,292 1584,292 1588,300 1596,300 1596,164 1460,164 1460,168 1452,168 1452,164 1448,164 1448,144 1460,144 1460,148 1596,148 1596,96 1492,96 1492,100 1484,100 1484,96 1480,96 1480,84 1476,84 1480,76 1492,76 1492,80 1596,80",
        "668,16 672,16 672,20 712,20 712,24 728,24 728,28 732,28 732,40 716,48 716,180 720,180 720,176 724,176 724,168 728,168 728,164 732,164 732,160 736,160 736,156 740,156 740,152 752,144 752,136 764,128 764,120 768,120 768,116 772,116 772,108 780,104 780,96 784,96 784,88 788,88 792,72 804,72 804,76 812,76 816,84 832,88 836,96 844,96 844,100 856,108 856,120 852,120 852,124 828,124 828,128 824,128 824,132 820,132 820,136 816,136 808,148 800,148 800,152 796,152 792,160 784,160 776,172 768,172 768,176 764,176 764,180 756,180 752,188 744,188 744,192 728,196 724,204 716,204 716,324 788,324 788,320 800,320 800,312 804,312 804,304 808,304 808,292 812,292 812,284 816,284 816,272 820,272 820,260 824,260 824,248 828,248 832,224 844,224 844,284 840,284 840,312 844,312 844,316 852,316 852,320 860,324 860,332 864,332 864,340 860,340 860,352 856,352 852,360 844,360 844,364 828,364 828,368 692,368 692,364 680,364 680,360 668,352 668,344 664,344 664,20 668,20",
        "588,12 604,12 604,16 616,16 616,20 644,24 644,28 652,28 652,32 656,32 656,40 652,40 648,48 636,48 636,56 632,56 632,64 628,64 628,72 624,72 624,80 620,80 616,96 608,100 604,116 600,116 600,120 596,120 596,128 592,128 592,132 600,132 600,136 612,136 612,140 616,140 616,152 612,152 612,156 604,156 604,364 600,364 600,372 596,372 596,376 552,376 552,368 548,368 548,348 552,348 552,184 548,184 548,188 544,188 544,192 540,192 540,196 536,196 528,208 520,208 520,212 516,212 508,224 496,224 492,216 496,216 496,208 504,204 504,196 512,192 512,184 520,180 524,164 532,160 532,152 536,152 536,144 540,144 540,136 544,136 544,128 548,128 548,120 552,120 552,112 556,112 556,100 560,100 560,92 564,92 564,84 568,84 568,72 572,72 572,60 576,60 576,48 580,48 580,36 584,36 584,16 588,16",
        "1128,216 1152,216 1152,220 1180,220 1180,224 1188,224 1188,236 1184,236 1184,240 1176,240 1176,288 1180,288 1180,284 1192,276 1192,268 1196,268 1196,260 1200,260 1204,244 1216,244 1216,240 1208,236 1208,228 1200,224 1200,216 1196,216 1196,212 1116,212 1116,216 1112,216 1112,220 1108,220 1108,224 1104,224 1104,228 1100,228 1100,232 1096,232 1096,236 1092,236 1092,240 1080,248 1080,252 1088,252 1088,256 1100,256 1104,264 1112,264 1112,272 1116,272 1116,288 1112,288 1112,292 1116,292 1116,288 1128,288 1128,232 1124,232 1124,220 1128,220",
        "56,252 64,252 64,256 72,256 72,260 80,260 80,264 88,264 88,268 96,268 96,272 172,272 172,268 176,268 176,264 180,264 188,252 200,252 204,260 212,260 212,264 216,264 216,268 228,276 228,288 216,296 216,340 224,340 224,332 228,332 228,324 232,324 232,316 236,316 236,308 240,308 240,296 244,296 244,284 248,284 248,272 252,272 252,256 256,256 256,248 56,248",
        "100,16 112,16 112,20 120,20 120,24 136,28 136,32 140,32 140,36 144,36 144,40 156,48 156,56 160,56 160,68 156,68 156,76 152,76 152,84 148,84 148,88 140,88 140,92 124,92 124,88 120,88 120,80 116,80 116,60 112,60 112,48 108,48 108,40 104,40 104,32 100,32 100,24 96,24",
        "340,116 344,116 344,112 336,108 336,80 332,80 332,64 328,64 328,52 324,52 324,44 320,44 320,52 316,52 316,128 332,128",
        "264,172 268,172 268,144 236,144 236,148 228,148 232,216 236,216 236,220 240,220 240,224 244,224 252,236 260,236 260,212 264,212",
        "1284,172 1288,172 1288,168 1224,168 1224,196 1264,196 1264,192 1268,192 1268,188 1272,188 1272,184 1276,184",
        "1256,140 1260,140 1260,136 1232,136 1232,128 1224,128 1224,152 1252,152 1252,148 1256,148",
        "1096,332 1128,332 1128,308 1124,308 1124,312 1116,312 1112,320 1096,324",
        "1068,68 1232,68 1232,44 1068,44",
        "1068,112 1232,112 1232,84 1068,84",
        "88,144 112,144 112,112 88,112",
        "156,144 184,144 184,112 156,112",
        "1120,152 1180,152 1180,128 1120,128",
        "88,196 112,196 112,160 88,160",
        "156,196 184,196 184,160 156,160",
        "1120,196 1180,196 1180,168 1120,168",
        "96,336 172,336 172,288 96,288"
    ])[0]
}

// Paths follow the original 583 × 592 illustration. The integers in each outline
// are quarter-pixel coordinates, preserving thin seams and catchlights when scaled.
// The three loose locks have independent poses. The face and suit use fixed paths.
private struct EVAInk {
    let color: DashColor
    let poses: [DashPath]
}

private let evaPoseCount = 64

private func evaDigit(_ mark: String) -> Int {
    switch mark {
    case "0": return 0
    case "1": return 1
    case "2": return 2
    case "3": return 3
    case "4": return 4
    case "5": return 5
    case "6": return 6
    case "7": return 7
    case "8": return 8
    default: return 9
    }
}

private func evaHairPoint(_ lock: Int, _ x: Double, _ y: Double, _ phase: Double) -> DashPoint {
    var bend = 0.0
    var delay = 0.0
    var dx = 0.0
    var dy = 0.0
    if lock == 1 {
        bend = smoothstep((145.0 - x) / 131.0)
        delay = 0.3
        dx = -1.8
        dy = 10.5
    } else if lock == 2 {
        bend = smoothstep((x - 430.0) / 144.0)
        delay = 1.35
        dx = -1.4
        dy = 12.2
    } else {
        let root = dMax(449.0, 445.0 + (y - 276.0) * 0.095)
        bend = smoothstep((y - 300.0) / 128.0) * smoothstep((x - root) / 12.0)
        delay = 2.45
        dx = 8.0
        dy = 3.4
    }
    let wave = bend * (0.84 * dSin(phase - 1.3 * bend + delay) + 0.16 * dSin(2.0 * phase - 1.9 * bend + delay))
    return DashPoint(x: x + dx * wave, y: y + dy * wave)
}

private func evaOutlines(_ lock: Int, _ contours: [String]) -> [DashPath] {
    let count = lock == 0 ? 1 : evaPoseCount
    var poses: [DashPath] = []
    var phases: [Double] = []
    for i in 0..<count {
        poses.append(DashPath())
        phases.append(toDouble(i) * 2.0 * DASH_PI / toDouble(count))
    }
    for contour in contours {
        var first = true
        var x = 0.0
        var coordinate = 0
        let pairs = contour + " "
        for glyph in pairs {
            let mark = "\(glyph)"
            if mark == "," {
                x = toDouble(coordinate) * 0.25
                coordinate = 0
            } else if mark == " " {
                let y = toDouble(coordinate) * 0.25
                for i in 0..<count {
                    let point = lock == 0 ? DashPoint(x: x, y: y) : evaHairPoint(lock, x, y, phases[i])
                    if first {
                        poses[i].moveTo(point.x, point.y)
                    } else {
                        poses[i].lineTo(point.x, point.y)
                    }
                }
                first = false
                coordinate = 0
            } else {
                coordinate = coordinate * 10 + evaDigit(mark)
            }
        }
        for path in poses {
            path.close()
        }
    }
    return poses
}

private func evaInk(_ r: Double, _ g: Double, _ b: Double, _ lock: Int, _ contours: [String]) -> EVAInk {
    // Restore the small midtone loss in the deep reds of the traced suit.
    let warmShadow = dClamp((r - g - 16.0) / 92.0, 0.0, 1.0) * dClamp((142.0 - g) / 100.0, 0.0, 1.0)
    let gain = 1.0 + 0.018 * warmShadow
    return EVAInk(color: rgba(dMin(255.0, r * gain), dMin(255.0, g * gain), dMin(255.0, b * gain)), poses: evaOutlines(lock, contours))
}

private func evaPaint(_ c: DashCanvas, _ inks: [EVAInk], _ pose: Int) {
    for ink in inks {
        c.fillPath(path: ink.poses[pose], color: ink.color)
    }
}

private func evaBlink(_ now: Double) -> Double {
    let phase = dRem(now, 10.0)
    let t = phase < 0.0 ? phase + 10.0 : phase
    let elapsed = t - (t < 4.9 ? 1.0 : 4.9)
    let release = t < 4.9 ? 0.30 : 0.24
    return smoothstep(elapsed / 0.105) * (1.0 - smoothstep((elapsed - release) / 0.16))
}

// The signed span follows each eye from its outer corner towards the nose.
// Both lids meet on the same curve. The iris keeps its shape behind the aperture.
private func evaLids(_ opening: DashPath, _ lashes: DashPath, _ crease: DashPath, _ blink: Double,
                       _ x: Double, _ y: Double, _ span: Double, _ slant: Double) {
    let innerX = x + span
    let midX = x + span * 0.46
    let outerY = y + blink * 7.4
    let innerY = y + slant + blink * 4.2
    let upperY = y + slant * 0.46 + dLerp(-30.0, 16.0, blink)
    let lowerY = y + slant * 0.46 + dLerp(37.0, 16.0, blink)
    opening.moveTo(x, outerY)
    opening.quadTo(midX, upperY, innerX, innerY)
    opening.quadTo(midX, lowerY, x, outerY)
    opening.close()

    lashes.moveTo(x - span * 0.055, outerY + 0.35)
    lashes.quadTo(x + span * 0.05, outerY - 1.0, x + span * 0.08, outerY - 2.1)
    lashes.quadTo(midX, upperY - 3.7, innerX, innerY - 0.55)
    lashes.quadTo(midX, upperY + 3.8, x + span * 0.07, outerY + 1.4)
    lashes.close()
    crease.moveTo(x + span * 0.26, outerY - 5.5)
    crease.quadTo(midX, upperY - 5.0, innerX - span * 0.07, innerY - 4.0)
}

private func evaPaintOpenEyes(_ c: DashCanvas) {
    let compact = c.screen.id == "4.3inch"
    for eye in evaEyes {
        c.fillPath(path: eye.path, color: compact ? eye.compactColor : eye.color)
    }
}

private func evaDrawEyes(_ c: DashCanvas, _ now: Double) {
    let blink = evaBlink(now)
    if blink < 0.001 {
        evaPaintOpenEyes(c)
        return
    }
    let opening = DashPath()
    let lashes = DashPath()
    let crease = DashPath()
    evaLids(opening, lashes, crease, blink, 214.8, 179.6, 40.0, -1.0)
    evaLids(opening, lashes, crease, blink, 342.7, 160.3, -44.0, 8.0)

    // The first pigment is the traced silhouette of both eyes, including the sclera.
    let sockets = evaEyes[0].path
    let skin = rgba(252.0, 215.0, 197.0)
    c.strokePath(path: sockets, color: skin, lineWidth: 3.4, join: DashLineJoin.round)
    c.fillPath(path: sockets, color: skin)
    if blink < 0.999 {
        c.save()
        c.clipPath(path: opening)
        evaPaintOpenEyes(c)
        c.restore()
    }
    c.strokePath(path: crease, color: rgba(142.0, 79.0, 71.0, 0.45 * blink), lineWidth: 1.15, cap: DashLineCap.round)
    c.fillPath(path: lashes, color: rgba(32.0, 18.0, 21.0))
}

private func evaDrawPilot(_ c: DashCanvas, _ rect: DashRect, _ now: Double, _ nitro: Double) {
    let period = toDouble(evaPoseCount) / 24.0
    let progress = dRem(now, period) / period
    let pose = (roundInt(progress * toDouble(evaPoseCount)) + evaPoseCount) % evaPoseCount
    c.save()
    c.translate(dx: rect.x, dy: rect.y)
    c.scale(sx: rect.width / 583.0, sy: rect.height / 592.0)
    evaPaint(c, evaLeftLock, pose)
    evaPaint(c, evaUpperLock, pose)
    evaPaint(c, evaLowerLock, pose)
    c.drawImage(name: "eva_stage_d", cx: 291.5, cy: 296.0, width: 583.0, height: 592.0)
    evaDrawComplexion(c)
    evaDrawEyes(c, now)
    c.fillPath(path: evaSmile, color: rgba(26.0, 12.0, 9.0))

    // The suit in the original artwork fades into the cockpit at the footer.
    c.save()
    c.clipPath(path: evaBodySilhouette)
    if nitro > 0.0 {
        // Reflected light follows the green chest chevron and the red shoulder plates.
        c.drawRadialGlow(cx: 297.0, cy: 316.0, radius: 66.0, innerColor: withAlpha(evaGreen, 0.90 * nitro), outerColor: withAlpha(evaGreen, 0.0))
        c.drawRadialGlow(cx: 153.0, cy: 274.0, radius: 53.0, innerColor: withAlpha(evaAmber, 0.70 * nitro), outerColor: withAlpha(evaAmber, 0.0))
        c.drawRadialGlow(cx: 430.0, cy: 291.0, radius: 46.0, innerColor: withAlpha(evaAmber, 0.62 * nitro), outerColor: withAlpha(evaAmber, 0.0))
    }
    let fade = DashRect(x: 0.0, y: 562.4, width: 583.0, height: 29.6)
    c.fillLinearGradient(rect: fade, x1: 0.0, y1: fade.minY, x2: 0.0, y2: fade.maxY,
                         colors: [rgba(16.0, 10.0, 14.0, 0.0), rgba(16.0, 10.0, 14.0, 0.88)])
    c.restore()
    c.restore()
}

// The cheeks and forehead use smooth washes sampled from the light skin in the original.
// The silhouette leaves the jaw, nose ink, cast shadows and eye whites visible.
private let evaSkinShape = evaOutlines(0, [
    "853,675 858,705 863,706",
    "910,669 893,675 882,686 879,681 878,690 879,686 883,687 885,683 902,674 901,671",
    "1377,646 1373,646 1375,647 1371,653 1369,651 1369,658 1363,659 1366,665 1363,669 1362,662 1358,670 1362,671 1357,674 1357,679 1335,699 1337,707 1333,705 1334,711 1329,713 1331,715 1329,718 1325,715 1322,722 1311,722 1286,737 1261,734 1257,731 1259,730 1230,713 1223,711 1229,721 1218,714 1221,707 1213,701 1211,691 1207,694 1201,687 1201,679 1194,674 1197,669 1193,655 1202,646 1190,658 1193,657 1194,661 1191,663 1190,661 1182,670 1177,665 1178,655 1175,655 1174,663 1190,697 1189,706 1178,706 1147,678 1146,682 1154,689 1151,693 1150,690 1158,694 1155,702 1162,703 1162,707 1158,707 1166,711 1163,718 1170,719 1169,727 1171,725 1174,727 1171,733 1175,731 1177,741 1179,738 1190,751 1187,754 1185,750 1190,757 1190,762 1185,763 1178,758 1178,762 1174,761 1173,755 1173,758 1165,757 1165,751 1162,754 1151,746 1181,778 1178,782 1115,746 1079,718 1031,671 1046,703 1062,719 1066,729 1061,730 1054,726 1061,734 1054,738 1017,718 1006,706 1013,718 1010,749 997,769 997,775 975,790 954,794 949,791 951,789 946,783 929,786 925,782 914,782 903,774 910,769 894,765 893,759 893,762 887,761 883,753 878,754 877,749 873,750 865,738 874,773 914,861 934,893 967,927 997,950 1102,1018 1166,1051 1175,1050 1197,1033 1202,1033 1211,1021 1238,1006 1277,966 1283,965 1297,951 1293,955 1290,953 1297,946 1299,949 1298,945 1303,943 1302,939 1342,887 1359,853 1367,847 1367,841 1375,833 1377,822 1378,827 1382,818 1378,817 1379,811 1383,813 1386,809 1382,809 1382,801 1394,777 1395,765 1398,763 1399,767 1399,763 1406,761 1403,757 1411,755 1411,737 1415,735 1414,717 1413,729 1409,733 1403,731 1402,713 1402,727 1399,727 1398,702 1401,697 1402,706 1402,695 1378,655",
    "1125,854 1134,857 1129,866 1118,863",
    "1081,806 1086,809 1094,833 1097,830 1098,850 1106,861 1106,865 1102,865 1110,867 1109,871 1106,870 1110,874 1107,883 1087,882 1062,863 1062,854 1074,830",
    "883,647 883,669 903,658 919,658 906,658 907,654 913,654 897,647",
    "902,571 894,617 887,630 893,633 911,630 915,633 910,635 913,637 914,634 927,634 931,638 945,637 947,642 955,645 955,649 978,657 973,650 966,650 969,645 965,649 955,643 930,618 910,590",
    "1294,571 1298,571 1294,574 1310,593 1311,590 1319,595 1325,593 1357,617 1318,585 1305,570 1310,567",
    "1153,553 1173,625 1171,630 1182,622 1178,622 1181,618 1185,621 1191,615 1183,618 1189,611 1197,611 1194,610 1197,606 1201,609 1201,603 1205,602 1205,606 1209,598 1210,602 1213,595 1217,598 1219,591 1222,594 1237,585 1230,587 1165,551"
])[0]

private struct EVASkinTint {
    let x: Double
    let y: Double
    let radius: Double
    let color: DashColor
}

private let evaSkinTints = [
    EVASkinTint(x: 236.0, y: 206.0, radius: 30.0, color: rgba(253.0, 213.0, 193.0)),
    EVASkinTint(x: 261.0, y: 209.0, radius: 25.0, color: rgba(254.0, 210.0, 189.0)),
    EVASkinTint(x: 314.0, y: 206.0, radius: 40.0, color: rgba(254.0, 214.0, 193.0)),
    EVASkinTint(x: 280.0, y: 238.0, radius: 42.0, color: rgba(254.0, 216.0, 196.0)),
    EVASkinTint(x: 227.0, y: 157.0, radius: 27.0, color: rgba(253.0, 215.0, 191.0)),
    EVASkinTint(x: 303.0, y: 160.0, radius: 27.0, color: rgba(251.0, 223.0, 212.0)),
]

private func evaDrawComplexion(_ c: DashCanvas) {
    c.save()
    c.clipPath(path: evaSkinShape)
    c.fillRect(rect: DashRect(x: 190.0, y: 125.0, width: 175.0, height: 145.0), color: rgba(252.0, 215.0, 197.0))
    for tint in evaSkinTints {
        c.drawRadialGradient(cx: tint.x, cy: tint.y, radius: tint.radius,
                             colors: [withAlpha(tint.color, 0.85), withAlpha(tint.color, 0.68), withAlpha(tint.color, 0.20), withAlpha(tint.color, 0.0)],
                             locations: [0.0, 0.4, 0.75, 1.0])
    }
    c.restore()
}

// The smile is two tapered strokes. Its open centre and raised corner survive the compact layout.
private func evaMouthOutline() -> DashPath {
    let path = DashPath()
    path.moveTo(267.92, 231.67)
    path.quadTo(268.66, 231.18, 269.6, 231.85)
    path.quadTo(271.38, 232.99, 274.52, 232.37)
    path.quadTo(278.4, 232.03, 281.06, 231.79)
    path.quadTo(278.56, 233.14, 275.42, 233.72)
    path.quadTo(272.32, 234.34, 270.34, 234.03)
    path.quadTo(268.51, 233.7, 267.92, 231.67)
    path.close()
    path.moveTo(286.98, 230.62)
    path.quadTo(291.38, 228.86, 294.78, 228.26)
    path.quadTo(300.74, 226.8, 303.41, 224.95)
    path.quadTo(304.05, 222.2, 305.49, 222.02)
    path.quadTo(307.53, 221.55, 306.71, 223.8)
    path.quadTo(305.58, 226.25, 301.92, 227.61)
    path.quadTo(297.15, 229.36, 292.17, 230.16)
    path.quadTo(289.54, 230.74, 286.98, 230.62)
    path.close()
    return path
}

private let evaSmile = evaMouthOutline()

private let evaLeftLock = [
    evaInk(144.0, 54.0, 38.0, 1, [
        "615,865 555,913 487,941 453,945 451,949 425,949 423,953 329,953 277,933 239,899 219,863 209,813 209,879 213,881 217,907 229,931 241,941 241,947 277,971 261,973 259,977 213,981 211,985 173,993 163,1001 153,1001 129,1013 123,1021 105,1029 87,1049 81,1049 45,1097 41,1115 33,1125 33,1139 25,1157 25,1195 27,1177 47,1125 55,1119 63,1101 117,1051 157,1031 167,1031 193,1019 235,1015 237,1011 423,1015 425,1011 459,1007 615,899"
    ]),
    evaInk(36.0, 24.0, 33.0, 1, [
        "89,1069 61,1093 41,1121 33,1141 29,1141 25,1177 25,1167 49,1115",
        "151,1031 133,1037 107,1057"
    ]),
    evaInk(230.0, 76.0, 38.0, 1, [
        "503,955 447,963 453,963 453,967 389,969 379,977 369,975 365,979 309,979 299,989 303,995 297,997 305,995 347,1005 389,1005 469,981 485,967 491,967 487,961"
    ]),
    evaInk(95.0, 10.0, 8.0, 1, [
        "319,1011 259,1005 201,1009 179,1015 171,1007 147,1015 147,1023 155,1025 133,1035 125,1031 129,1025 121,1023 159,1001 129,1013 113,1025 121,1023 121,1029 87,1055 59,1087 53,1085 59,1095 45,1115 37,1117 41,1123 33,1125 25,1195 31,1157 35,1157 35,1163 35,1149 39,1151 39,1139 51,1117 63,1107 65,1097 121,1047 155,1035 155,1031 191,1023 191,1019 211,1019 207,1015",
        "615,865 555,913 523,929 513,929 513,933 501,933 501,937 459,945 461,949 437,949 437,953 339,953 371,959 409,959 491,943 561,913 597,887",
        "209,813 209,879 213,881 217,907 221,907 229,931 261,963 271,963 269,967 277,971 359,971 377,967 299,965 261,945 235,917 215,879 211,863 215,829 211,827"
    ]),
    evaInk(197.0, 93.0, 45.0, 1, [
        "295,943 329,957 303,961 349,961",
        "615,883 609,887 611,879 565,915 475,951 421,963 391,963 403,965 381,973 259,977 195,991 201,991 201,997 183,995 191,997 185,1001 223,997 223,1001 293,1001 365,1013 393,1011 441,999 507,975 615,899"
    ]),
    evaInk(56.0, 0.0, 0.0, 1, [
        "201,1015 141,1033 89,1067 61,1093 41,1121 39,1131 29,1141 25,1167 55,1107 95,1065 125,1043 175,1021",
        "277,969 313,969 279,959 289,967",
        "615,865 589,885 601,881"
    ]),
    evaInk(198.0, 110.0, 86.0, 1, [
        "393,1011 327,1007 273,997 277,985 295,977 375,973 247,977 183,993 147,1011 193,1001 289,1003 365,1013",
        "529,959 515,969 503,969 497,979",
        "213,851 219,881 243,923 273,949 311,963 425,967 439,961 469,959 539,937 575,917 583,905 597,903 601,907 579,919 583,921 569,931 615,897 615,873 563,915 505,941 429,961 363,961 317,951 265,925 229,885"
    ]),
    evaInk(121.0, 46.0, 34.0, 1, [
        "205,1009 145,1011 159,1001 133,1013 89,1045 57,1083 61,1089 65,1073 87,1053 93,1055 87,1065 109,1049 93,1051 107,1037 113,1037 115,1045 127,1033"
    ]),
    evaInk(119.0, 28.0, 25.0, 1, [
        "217,899 237,937 257,959 269,963 267,955 225,917"
    ]),
    evaInk(108.0, 41.0, 39.0, 1, [
        "105,1041 87,1063 81,1061 87,1055 59,1087 53,1087 59,1095 37,1121 93,1057 99,1059 113,1049 93,1051",
        "169,1019 147,1015 147,1023 155,1025 133,1035 125,1031 129,1025 121,1023 123,1027 109,1037 115,1039 111,1045"
    ]),
    evaInk(255.0, 155.0, 125.0, 1, [
        "561,921 483,951 439,961 487,955"
    ]),
    evaInk(136.0, 39.0, 9.0, 1, [
        "505,977 455,997 373,1015 407,1013 403,1011 449,1001"
    ]),
    evaInk(82.0, 6.0, 4.0, 1, [
        "289,1011 213,1009 157,1027 175,1027 181,1017 185,1021 235,1009",
        "211,865 209,879 211,873 213,893 215,889 223,909 253,943 285,965 269,967 305,965 287,965 289,961 267,951 239,925 219,893"
    ]),
    evaInk(189.0, 95.0, 51.0, 1, [
        "453,965 423,961 393,967",
        "615,883 549,933 479,959 505,955 487,963 493,967 473,981 437,995 373,1009 295,997 309,977 379,975 259,981 237,987 223,1001 283,999 379,1013 455,995 525,963 615,899"
    ]),
    evaInk(197.0, 91.0, 36.0, 1, [
        "329,989 353,997 391,997 431,989 439,979 461,971 391,971 399,975 367,979 371,981 361,987 335,983"
    ]),
    evaInk(133.0, 60.0, 56.0, 1, [
        "159,1009 151,1013 145,1009 95,1041 57,1083 61,1089 59,1083 65,1085 67,1073 123,1023 131,1025 129,1033 153,1025 143,1019"
    ]),
    evaInk(172.0, 80.0, 61.0, 1, [
        "147,1011 193,1001 297,1005 183,1001 201,995 195,989 213,991 205,987",
        "213,851 225,895 263,943 299,961 335,953 301,949 293,943 297,941 287,941 289,937 253,917 229,885"
    ]),
    evaInk(87.0, 4.0, 2.0, 1, [
        "219,901 253,943 275,959 281,957 275,959 245,933 223,899"
    ]),
    evaInk(104.0, 9.0, 6.0, 1, [
        "229,919 251,949 253,945 267,955"
    ]),
    evaInk(172.0, 93.0, 84.0, 1, [
        "201,993 195,989 187,999 183,993 147,1011",
        "215,849 225,895 231,905 247,909 223,875"
    ]),
    evaInk(118.0, 45.0, 37.0, 1, [
        "129,1025 121,1023 123,1027 109,1037 115,1039 111,1045 121,1041",
        "169,1019 147,1015 147,1023 155,1025 145,1029"
    ]),
    evaInk(186.0, 91.0, 57.0, 1, [
        "223,1001 283,999 341,1011 393,1011 273,997 277,985 309,977 237,987",
        "615,883 575,911 565,923 583,905 601,907 569,931 615,897"
    ]),
    evaInk(113.0, 50.0, 48.0, 1, [
        "87,1055 57,1085 59,1095 49,1107 85,1067 81,1061"
    ]),
]

private let evaUpperLock = [
    evaInk(148.0, 57.0, 40.0, 2, [
        "1717,413 1747,475 1739,413",
        "1637,413 1637,651 1649,651 1659,661 1663,659 1665,667 1781,771 1795,775 1801,783 1833,799 1843,799 1853,807 1863,807 1889,819 1923,823 1925,827 2015,835 2017,839 2043,839 2045,843 2083,847 2097,855 2123,859 2171,883 2193,903 2199,903 2245,953 2269,1009 2273,1055 2277,1057 2269,1115 2249,1155 2233,1169 2229,1179 2251,1167 2279,1139 2303,1095 2303,1081 2307,1079 2309,1135 2305,1137 2305,1155 2289,1193 2291,1199 2291,1193 2303,1179 2303,1169 2311,1159 2319,1121 2323,1119 2327,1037 2323,1035 2319,989 2287,913 2267,891 2267,885 2199,821 2119,777 2109,777 2067,757 2127,759 2129,763 2151,763 2153,767 2187,775 2215,791 2225,803 2231,803 2259,835 2251,817 2239,807 2239,801 2203,765 2159,741 2145,741 2127,733 2045,733 2043,737 1957,733 1955,729 1937,729 1935,725 1921,725 1919,721 1885,713 1853,697 1799,651 1799,645 1783,631 1783,625 1767,607 1735,543 1735,533 1723,515 1723,505 1711,483 1691,417 1687,413"
    ]),
    evaInk(28.0, 17.0, 26.0, 2, [
        "2309,1089 2311,1123 2307,1143 2305,1137 2305,1157 2301,1157 2303,1165 2297,1169 2299,1187 2303,1167 2307,1167 2311,1147 2315,1147 2315,1111 2311,1121",
        "2277,1061 2269,1117 2265,1117 2263,1133 2255,1145 2253,1141 2255,1149 2251,1153 2249,1149 2251,1155 2233,1169 2235,1175 2251,1167 2273,1141 2273,1125 2277,1123 2281,1129 2277,1123",
        "2283,927 2303,963 2319,1011 2319,989 2317,997 2305,963",
        "2217,853 2263,899 2271,913 2271,907 2255,887",
        "2191,765 2235,807 2205,771",
        "1637,571 1649,609 1701,699 1697,689 1705,687 1759,741 1695,671 1669,633"
    ]),
    evaInk(229.0, 84.0, 40.0, 2, [
        "1867,777 1875,785 1871,789 1893,801 1955,819 2001,821 1985,817 1989,813 1983,809 1997,805 1957,795 1953,789 1957,785 1993,789 2007,797 2029,801 2035,807 2109,825 2131,839 2153,841 2187,863 2183,865 2187,863 2199,871 2191,873 2199,871 2203,875 2199,877 2203,875 2219,885 2205,865 2181,849 2181,843 2161,837 2093,795 2053,785 2047,779 2019,775 1989,755 1975,757 1927,747 1879,747 1899,779 1883,787",
        "1885,787 1893,783 1899,787 1893,791",
        "1731,637 1753,673 1775,697 1775,705 1795,721 1805,715 1789,701 1777,671 1767,665 1751,641 1747,643 1737,635",
        "1637,433 1637,525 1651,543 1655,561 1663,565 1677,591 1691,605 1697,603 1723,621 1713,599 1713,585 1709,587 1695,565 1697,559 1687,549 1689,543 1679,535 1677,523 1671,519 1673,511 1667,509 1661,495 1661,483 1653,477 1649,451 1643,451",
        "1651,413 1655,425 1657,421 1661,423 1679,463 1687,461 1687,435 1679,413"
    ]),
    evaInk(89.0, 8.0, 5.0, 2, [
        "2267,1117 2249,1155 2229,1179 2259,1145",
        "1985,835 2043,839 2045,843 2083,847 2097,855 2123,859 2183,891 2233,937 2261,985 2261,995 2267,997 2265,1007 2267,999 2271,1003 2269,1023 2273,1025 2273,1051 2277,1057 2277,1113 2259,1159 2287,1127 2299,1103 2301,1085 2303,1095 2305,1079 2311,1089 2309,1135 2291,1199 2315,1143 2315,1099 2289,1019 2277,1003 2277,995 2269,989 2271,983 2265,973 2255,965 2239,931 2227,917 2229,913 2245,931 2233,913 2199,883 2203,893 2113,843 2049,835",
        "2309,1145 2309,1157 2305,1153",
        "2313,1119 2315,1141 2311,1143",
        "1999,749 2081,775 2133,799 2197,839 2249,887 2285,935 2313,995 2325,1045 2327,1091 2323,1009 2317,1009 2319,989 2315,987 2307,953 2287,913 2267,891 2267,885 2215,833 2183,815 2187,813 2177,817 2169,807 2173,809 2171,815 2099,777 2073,769 2071,765 2079,761 2069,761 2067,757 2043,759",
        "1637,547 1637,641 1641,651 1649,651 1659,661 1663,659 1665,667 1707,705 1707,693 1771,757 1811,787 1825,791 1825,795 1877,815 1887,815 1889,819 1903,819 1905,823 1975,831 1951,829 1875,807 1851,795 1853,791 1847,791 1833,779 1819,775 1809,763 1775,743 1749,717 1739,715 1717,683 1707,653 1671,613 1659,587 1651,581 1649,565",
        "1753,729 1757,727 1767,737 1763,739",
        "1677,643 1687,657 1683,669 1673,653",
        "1671,637 1675,639 1673,647 1669,645",
        "1671,619 1677,627 1675,635 1669,625",
        "1663,605 1669,613 1667,619 1661,611",
        "1709,473 1735,565 1773,651 1813,709 1871,763 1799,687 1783,659 1785,653 1781,653 1763,621 1765,615 1819,679 1887,723 1961,739 2089,735 2151,747 2173,755 2209,783 2203,777 2207,775 2229,797 2225,803 2231,803 2259,835 2251,817 2239,807 2239,801 2203,765 2197,765 2183,753 2175,753 2167,745 2153,743 2159,741 2151,743 2105,733 2045,733 2043,737 1961,735 1899,721 1853,699 1799,651 1799,645 1783,631 1783,625 1779,625 1745,577",
        "1653,451 1689,535 1737,617 1699,549",
        "1721,413 1741,455 1741,465 1747,465 1747,473 1747,461 1743,459 1735,429 1727,415"
    ]),
    evaInk(195.0, 92.0, 43.0, 2, [
        "2109,777 2119,785 2127,785 2123,781 2115,783 2117,777",
        "2121,753 2143,751 2149,755 2141,757 2171,759 2167,765 2177,765 2171,759 2161,761 2159,755 2149,751",
        "1637,421 1637,533 1685,601 1693,609 1697,603 1765,699 1825,759 1883,799 1921,811 1927,817 1941,815 1971,827 2003,827 1987,829 2029,827 2109,839 2053,817 1963,797 1953,789 1969,785 2109,827 2151,847 2201,879 2251,927 2281,971 2303,1023 2293,975 2301,981 2273,923 2269,927 2235,887 2237,883 2233,885 2227,879 2229,873 2211,855 2159,819 2081,779 2055,777 2057,771 1985,753 1981,747 1897,731 1867,719 1847,703 1843,703 1849,709 1847,713 1833,709 1833,713 1827,713 1857,745 1899,779 1891,781 1843,745 1801,701 1781,671 1733,575 1687,413 1649,413 1729,581 1725,583 1723,579 1757,641 1759,653 1717,595 1675,517"
    ]),
    evaInk(55.0, 0.0, 1.0, 2, [
        "2311,1095 2309,1139 2305,1137 2305,1155 2297,1169 2299,1187 2303,1167 2307,1167 2311,1147 2315,1147",
        "2277,1061 2275,1113 2269,1113 2271,1101 2265,1125 2261,1125 2263,1133 2255,1145 2253,1141 2255,1149 2251,1153 2249,1149 2251,1155 2237,1165 2235,1175 2247,1163 2251,1167 2273,1141 2273,1125 2277,1123 2281,1129 2277,1123",
        "2257,977 2257,983 2261,983 2281,1017",
        "2045,843 2063,841 2071,843 2071,847 2065,847 2081,847 2085,843 2049,839 2057,841",
        "2145,803 2217,853 2271,911 2313,985 2311,989 2323,1017 2323,1033 2323,1009 2319,1007 2315,977 2313,981 2295,941 2271,905 2221,853",
        "2179,757 2239,811 2205,771",
        "2021,755 2059,765 2125,793 2065,765 2077,761 2053,763",
        "1821,675 1857,705 1905,725 1873,713 1835,689",
        "1743,577 1775,651 1755,607 1757,601 1793,649 1817,673 1793,647",
        "1637,571 1637,583 1697,695 1705,703 1697,689 1705,687 1761,745 1799,775 1849,801 1845,803 1855,801 1863,805 1831,791 1787,763 1713,693 1677,645"
    ]),
    evaInk(174.0, 127.0, 122.0, 2, [
        "2195,777 2225,801 2211,785"
    ]),
    evaInk(198.0, 112.0, 87.0, 2, [
        "1957,821 1965,827 2001,825 2001,829 1985,829 2031,829 2113,839 2091,829 2075,829 2073,825 2043,829 2029,823 2021,827 2011,821 1983,825 1977,821",
        "2105,777 2133,789 2127,781 2113,781 2119,777",
        "2003,757 2033,767 2039,773 2071,777 2073,783 2097,789 2175,837 2189,841 2193,849 2227,875 2239,899 2271,931 2283,951 2285,983 2297,1007 2317,1071 2315,1091 2321,1119 2325,1077 2315,1011 2287,943 2249,891 2205,849 2145,809 2089,781",
        "2289,957 2289,971 2285,967",
        "1821,753 1843,775 1875,795 1923,813 1923,817 1943,819 1937,821 1953,819 1893,803 1871,791 1873,785 1863,773 1845,775 1845,767",
        "1769,625 1815,685 1811,691 1803,681 1811,697 1857,745 1853,735 1845,733 1853,731 1849,721 1887,735 1933,739 1973,749 2013,747 2047,755 2127,753 2173,767 2195,779 2193,773 2171,757 2113,741 1967,743 1897,729 1861,713 1827,689",
        "1681,413 1695,451 1699,479 1707,493 1703,505 1709,523 1703,529 1709,531 1707,537 1727,577 1725,583 1721,581 1757,637 1765,657 1799,703 1815,715 1815,721 1843,753 1853,755 1871,771 1875,769 1857,757 1807,707 1775,659 1733,569 1691,417",
        "1713,521 1713,535 1707,527"
    ]),
    evaInk(119.0, 43.0, 29.0, 2, [
        "2261,989 2271,1023 2275,1019 2285,1031",
        "2075,839 2115,845 2113,851 2091,847 2165,879 2233,937 2273,993 2301,1051 2305,1073 2293,1059 2291,1087 2299,1097 2305,1077 2315,1097 2307,1073 2307,1049 2291,1007 2243,929 2161,859 2157,863 2097,839",
        "2201,905 2209,905 2229,929",
        "1707,695 1723,719 1725,713 1759,745",
        "1773,635 1791,671 1791,657",
        "1637,589 1637,651 1649,651 1659,661 1651,637 1653,625",
        "1637,539 1637,565 1669,625 1683,639 1683,647 1725,703 1797,767 1837,791 1909,815 1875,801 1799,747 1797,739 1779,733 1739,697 1721,653 1729,657 1713,631 1707,637 1693,619 1675,609 1653,579 1653,567"
    ]),
    evaInk(247.0, 154.0, 93.0, 2, [
        "1973,783 2041,805 1991,785",
        "1867,777 1875,785 1871,789 1913,809 1955,819 2001,821 1905,797",
        "1673,413 1687,461 1687,435 1679,413"
    ]),
    evaInk(116.0, 26.0, 25.0, 2, [
        "2145,801 2185,819 2243,863 2203,825 2199,829 2185,813 2177,817 2171,807 2171,815"
    ]),
    evaInk(99.0, 36.0, 32.0, 2, [
        "2267,997 2277,1053 2277,1115 2261,1155 2287,1127 2301,1085 2303,1095 2287,1037 2291,1031 2283,1031 2283,1021",
        "2199,903 2229,935 2233,933 2225,917",
        "2265,897 2289,927 2311,973 2295,931",
        "2185,765 2209,783 2187,765 2193,763 2213,777 2251,821 2249,825 2239,803 2195,761",
        "1637,585 1641,619 1651,625 1667,667 1695,693",
        "1637,557 1637,569 1667,625 1715,689 1673,623 1677,627 1673,633 1671,619 1649,589 1649,569 1639,565"
    ]),
    evaInk(244.0, 142.0, 115.0, 2, [
        "1761,633 1759,643 1785,679"
    ]),
    evaInk(124.0, 18.0, 6.0, 2, [
        "2239,919 2291,1005 2275,967",
        "2129,845 2157,861 2161,857 2223,903 2169,861",
        "1651,559 1655,577 1677,609 1693,617 1707,635 1713,629 1731,655 1729,659 1721,649 1741,697 1835,771 1769,709 1703,617 1705,625 1699,625",
        "1637,413 1689,519 1647,413"
    ]),
    evaInk(138.0, 44.0, 11.0, 2, [
        "1955,789 2131,841 2131,849 2157,861 2161,857 2171,869 2193,877 2193,883 2199,881 2251,933 2249,939 2293,1007 2295,1023 2299,1021 2279,971 2255,935 2185,869 2109,829 1981,789",
        "1857,747 1873,767 1901,781",
        "1723,599 1759,651 1739,613 1731,611 1735,607",
        "1643,549 1677,609 1693,617 1707,635 1713,629 1731,655 1729,659 1721,649 1741,697 1839,773 1763,699 1697,605 1693,611",
        "1637,413 1653,459 1655,447 1685,517 1699,535 1701,549 1717,577 1725,581 1651,417"
    ]),
    evaInk(82.0, 8.0, 5.0, 2, [
        "2269,999 2303,1071 2291,1031",
        "2031,837 2071,847 2075,841 2077,847 2093,851 2091,845 2115,847",
        "2093,777 2195,839 2201,837 2257,887 2261,899 2247,885 2273,907 2273,917 2275,913 2291,937 2289,943 2293,949 2291,937 2299,949 2297,959 2299,953 2307,963 2319,997 2315,1001 2325,1049 2311,967 2287,913 2265,891 2267,885 2265,889 2249,871 2173,817",
        "2007,753 2045,759 2049,765 2063,761 2063,767 2055,767 2079,771 2067,765 2079,761",
        "2119,739 2171,751 2189,767 2191,763 2233,799 2249,825 2251,817 2211,773 2199,767 2203,765 2197,767 2149,743",
        "1693,675 1707,705 1701,685 1769,753 1811,783 1819,781 1829,795 1855,807 1859,801 1865,811 1889,819 1929,823 1909,823 1909,817 1865,805 1797,769 1753,733 1697,671 1713,697",
        "1769,633 1773,649 1801,693 1853,747 1811,705",
        "1771,621 1819,677 1877,717 1965,739 2021,737 1951,735 1875,713 1809,665",
        "1713,489 1745,587 1751,585 1749,597 1749,591 1755,591 1751,601 1761,623 1759,609 1767,615 1769,611 1741,573 1719,511 1719,493"
    ]),
    evaInk(46.0, 1.0, 1.0, 2, [
        "2275,1093 2275,1113 2269,1113 2265,1137 2239,1173 2261,1153 2275,1113"
    ]),
    evaInk(191.0, 93.0, 51.0, 2, [
        "1957,821 1973,823 1971,827 2003,827 1987,829 2017,825 2045,831 2077,825 2075,829 2095,831 2003,807 1985,809 1991,813 1987,817 2003,821 1997,825",
        "1827,713 1891,771 1879,745 1989,753 2019,773 2093,793 2161,835 2181,841 2183,849 2211,869 2219,887 2153,843 2137,841 2197,871 2195,875 2251,927 2281,971 2303,1023 2291,959 2271,927 2227,879 2225,869 2159,819 2081,779 2055,777 2031,763 1985,753 1981,747 1895,733 1849,711",
        "1715,589 1725,621 1705,613 1765,699 1843,775 1873,793 1867,775 1897,787 1887,787 1895,781 1885,783 1877,775 1887,777 1843,745 1791,693 1757,643 1791,693 1791,701 1807,715 1795,723 1773,705 1773,697 1729,637 1737,633 1749,643",
        "1651,455 1673,519 1711,585 1675,517",
        "1681,413 1691,449 1687,463 1677,463 1659,423 1657,429 1727,579 1713,501 1707,501 1687,417"
    ]),
    evaInk(201.0, 92.0, 37.0, 2, [
        "2033,797 2089,821 2099,817 2099,811 2081,801 2053,795 2051,799 2041,793",
        "1895,773 1911,795 1951,805 1965,803 1953,795 1955,785 1973,777 1985,783 1991,779 1987,771 1975,771 1969,763 1921,755 1903,759 1903,769",
        "1637,457 1641,521 1653,535 1655,549 1701,601 1703,589 1693,563 1657,505"
    ]),
    evaInk(139.0, 63.0, 59.0, 2, [
        "1707,695 1723,719 1727,715"
    ]),
    evaInk(174.0, 85.0, 65.0, 2, [
        "2295,975 2303,1001 2301,1025 2317,1071 2321,1119 2323,1053 2319,1035 2315,1039 2317,1023 2307,987 2305,993 2303,979 2301,983",
        "2217,859 2271,925 2259,903",
        "1969,743 2047,755 2137,751 2129,755 2139,757 2147,755 2139,749 2161,755 2145,759 2159,757 2165,761 2159,763 2195,779 2171,757 2121,747 2133,745 2101,743 2113,741",
        "1769,625 1815,685 1811,691 1803,681 1811,697 1837,725 1825,713 1847,711 1841,703 1845,701 1813,683 1823,685"
    ]),
    evaInk(161.0, 61.0, 24.0, 2, [
        "1955,789 1983,801 2033,811 1969,793 1987,791",
        "1649,555 1701,625 1703,615 1721,637 1697,605 1693,611",
        "1669,459 1691,525 1725,581"
    ]),
    evaInk(89.0, 12.0, 11.0, 2, [
        "2245,871 2289,923 2275,897"
    ]),
    evaInk(122.0, 39.0, 16.0, 2, [
        "2229,915 2281,997 2279,1003 2293,1021 2307,1069 2307,1049 2291,1007",
        "2119,845 2203,891 2161,859 2157,863",
        "1653,577 1673,613 1709,653 1735,709 1819,773 1875,805 1909,815 1875,801 1747,705 1735,691 1721,653 1729,657 1713,631 1707,637 1693,619 1685,619"
    ]),
    evaInk(164.0, 86.0, 77.0, 2, [
        "2321,1043 2315,1085 2321,1119 2325,1089",
        "2147,749 2161,755 2151,761 2159,757 2165,765 2173,759 2179,765 2171,767 2195,779 2179,761",
        "2053,755 2099,753 2075,745",
        "1769,625 1779,643 1817,681"
    ]),
    evaInk(224.0, 128.0, 81.0, 2, [
        "1867,777 1875,785 1871,789 1913,809 1955,819 2001,821 1905,797",
        "1673,413 1687,461 1687,435 1679,413"
    ]),
    evaInk(112.0, 40.0, 31.0, 2, [
        "2293,1059 2291,1087 2299,1097 2303,1083",
        "1673,623 1685,641 1683,647 1715,689",
        "1637,589 1637,611 1651,625 1651,633 1653,625",
        "1637,557 1649,585 1649,569 1639,565"
    ]),
    evaInk(76.0, 0.0, 0.0, 2, [
        "1709,693 1761,745 1799,775 1805,773 1809,781"
    ]),
    evaInk(187.0, 94.0, 60.0, 2, [
        "1957,821 1973,823 1971,827 2003,827 1987,829 2015,829 2013,823 2019,829 2071,829",
        "2003,757 2039,773 2071,777 2073,783 2097,789 2189,841 2227,875 2239,899 2279,941 2285,983 2303,1023 2289,955 2227,879 2225,869 2123,799 2081,779 2055,777 2031,763",
        "1821,753 1843,775 1873,793 1863,773 1845,775 1845,767",
        "1827,713 1857,745 1853,735 1845,733 1853,731 1849,721 1887,735 1983,749 1895,733 1849,711",
        "1793,695 1843,753 1875,769",
        "1697,463 1707,493 1703,505 1709,523 1703,529 1709,531 1707,537 1727,579 1713,501 1707,501"
    ]),
    evaInk(103.0, 30.0, 18.0, 2, [
        "2191,891 2197,903 2227,919 2205,893",
        "2091,847 2119,859 2123,855 2155,873 2149,863 2109,843 2105,843 2117,847 2113,851",
        "1637,623 1639,649 1659,661 1649,625"
    ]),
    evaInk(197.0, 96.0, 38.0, 2, [
        "2039,803 2091,819 2079,801 2049,795",
        "1903,789 1931,803 1965,803 1937,791 1939,783 1925,785 1923,791"
    ]),
]

private let evaLowerLock = [
    evaInk(152.0, 60.0, 44.0, 3, [
        "1797,1065 1797,1281 1823,1555 1827,1555 1827,1545 1843,1507 1847,1473 1851,1471 1851,1445 1855,1443 1855,1333 1851,1331 1851,1305 1847,1303 1847,1281 1843,1279 1837,1243 1843,1243 1889,1293 1889,1299 1913,1329 1917,1343 1925,1349 1949,1405 1953,1439 1957,1441 1957,1467 1961,1469 1965,1539 1961,1541 1961,1579 1957,1581 1949,1623 1917,1679 1887,1709 1881,1709 1875,1719 1877,1715 1903,1711 1959,1679 1979,1659 1979,1653 1991,1643 1991,1637 2015,1607 2035,1567 2035,1557 2047,1531 2047,1517 2051,1515 2051,1497 2055,1495 2055,1397 2051,1395 2047,1357 2043,1355 2035,1321 2027,1311 2027,1301 1991,1233 1971,1211 1959,1141 1955,1139 1955,1129 1951,1127 1951,1117 1931,1065"
    ]),
    evaInk(33.0, 16.0, 24.0, 3, [
        "1973,1659 1933,1691 1927,1689 1923,1697 1933,1695 1937,1689 1941,1691 1953,1677 1957,1679",
        "2011,1577 1999,1619 1981,1649 1991,1641 1989,1637 2013,1601",
        "1965,1577 1943,1645 1923,1677 1893,1709 1917,1687 1943,1649 1963,1601",
        "1879,1261 1933,1317 1971,1373 1921,1301",
        "1797,1201 1803,1211 1821,1223 1821,1229 1833,1243 1831,1231 1869,1253 1839,1227"
    ]),
    evaInk(231.0, 78.0, 40.0, 3, [
        "1887,1065 1895,1075 1895,1085 1909,1097 1911,1113 1919,1117 1923,1129 1941,1141 1953,1137 1935,1079 1933,1085 1921,1065",
        "1797,1065 1797,1125 1827,1145 1835,1157 1851,1161 1889,1195 1957,1279 1955,1285 1959,1285 1965,1301 1973,1305 1973,1319 1981,1323 2005,1371 2007,1389 2017,1403 2019,1425 2029,1443 2033,1467 2041,1475 2045,1455 2033,1347 2025,1339 2013,1303 2005,1297 2005,1291 1997,1285 1967,1235 1941,1209 1917,1175 1853,1111 1845,1109 1841,1097 1835,1097"
    ]),
    evaInk(90.0, 11.0, 10.0, 3, [
        "1797,1167 1797,1263 1803,1345 1805,1289 1817,1309 1817,1339 1807,1383 1817,1481 1829,1437 1827,1407 1821,1399 1821,1365 1827,1345 1821,1279 1827,1263 1831,1269 1823,1247 1825,1237 1843,1277 1835,1235 1873,1261 1895,1283 1895,1293 1905,1303 1937,1373 1937,1383 1941,1383 1949,1419 1953,1421 1953,1439 1957,1441 1961,1495 1965,1495 1961,1589 1949,1627 1925,1671 1893,1705 1877,1713 1891,1715 1943,1691 1979,1659 1979,1653 1991,1643 2003,1617 2019,1599 2035,1567 2043,1535 2029,1569 2017,1585 2017,1571 2029,1547 2023,1531 2023,1503 2019,1483 2007,1469 1999,1407 1985,1373 1973,1359 1961,1329 1907,1267 1901,1251 1885,1231 1823,1177 1805,1175",
        "1953,1619 1951,1631 1949,1623",
        "1957,1607 1959,1615 1955,1621 1953,1611",
        "1961,1595 1963,1603 1959,1609 1957,1599",
        "1813,1215 1823,1217 1825,1225",
        "1823,1065 1907,1141 1961,1201 2013,1279 2043,1353 2027,1301 2023,1301 2023,1293 2003,1253 1995,1247 1991,1233 1971,1211 1971,1199 1963,1197 1887,1107 1867,1095 1845,1073 1843,1065"
    ]),
    evaInk(195.0, 92.0, 43.0, 3, [
        "1847,1417 1831,1503 1821,1533 1825,1537 1831,1531 1827,1549 1851,1457 1855,1421 1851,1427",
        "1835,1499 1839,1503 1837,1515 1833,1513",
        "1849,1427 1851,1439 1847,1441",
        "1841,1283 1843,1307 1847,1311",
        "1881,1065 1943,1159 1957,1155 1961,1171 1963,1165 1951,1121 1929,1065",
        "1797,1065 1797,1131 1903,1223 1953,1283 1989,1347 2025,1447 2033,1491 2033,1549 2045,1519 2045,1505 2049,1503 2053,1423 2041,1361 2037,1359 2035,1341 2021,1305 1987,1243 1941,1183 1937,1185 1931,1179 1933,1175 1913,1155 1909,1157 1911,1151 1895,1135 1891,1137 1877,1119 1873,1121 1869,1117 1873,1115 1863,1111 1817,1065"
    ]),
    evaInk(56.0, 0.0, 0.0, 3, [
        "1967,1487 1967,1567 1959,1595 1963,1601 1955,1609 1959,1613 1953,1615 1953,1625 1943,1639 1941,1651 1931,1659 1919,1681 1885,1711 1889,1715 1891,1709 1901,1711 1901,1703 1923,1681 1959,1615 1969,1553",
        "2009,1479 2015,1519 2013,1565 1997,1619 1975,1657 1961,1671 1907,1705 1933,1695 1937,1689 1941,1691 1979,1657 2011,1601 2023,1589 2021,1585 2027,1583 2025,1575 2021,1587 2015,1593 2011,1591 2017,1517",
        "1807,1279 1819,1307 1819,1343 1809,1391 1819,1355 1821,1309",
        "1797,1201 1803,1211 1821,1223 1837,1255 1831,1231 1875,1259 1929,1313 1961,1357 1987,1407 1963,1355 1931,1311 1881,1261 1839,1227",
        "1825,1065 1939,1171 1985,1231 1971,1211 1971,1197 1969,1209 1931,1161"
    ]),
    evaInk(167.0, 46.0, 40.0, 3, [
        "1875,1273 1873,1279 1889,1291 1897,1311 1905,1313 1909,1327 1905,1307 1897,1305 1891,1287"
    ]),
    evaInk(198.0, 107.0, 89.0, 3, [
        "1809,1299 1811,1337 1813,1309",
        "1829,1251 1839,1283 1845,1333 1845,1417 1837,1475 1821,1533 1823,1555 1839,1517 1839,1501 1843,1501 1847,1491 1847,1463 1855,1443 1851,1319 1843,1283",
        "1931,1145 1937,1151 1935,1159 1967,1195 1959,1147 1939,1153",
        "1965,1183 1965,1195 1961,1189",
        "1805,1065 1825,1077 1863,1117 1907,1151 1909,1159 1917,1163 1963,1221 1973,1227 1975,1237 2023,1315 2035,1343 2037,1367 2043,1375 2051,1445 2049,1487 2041,1509 2033,1495 2033,1545 2025,1567 2035,1551 2051,1501 2055,1431 2043,1363 2023,1307 1971,1219 1929,1167 1819,1065"
    ]),
    evaInk(118.0, 40.0, 27.0, 3, [
        "1825,1239 1819,1245 1807,1243 1809,1275 1825,1309 1825,1339 1811,1393 1821,1517 1841,1425 1837,1337 1829,1309 1835,1283 1831,1267 1827,1271 1829,1255 1835,1259",
        "1799,1143 1799,1197 1841,1223 1935,1311 1969,1359 1997,1419 1997,1433 1971,1379 1923,1313 1919,1315 1955,1409 1969,1471 1973,1549 1967,1603 1959,1621 1963,1641 1957,1649 1967,1645 1969,1653 1983,1637 2007,1577 2011,1501 2005,1477 2009,1473 2021,1521 2017,1583 2031,1563 2023,1567 2031,1527 2023,1497 2025,1477 2019,1477 2017,1439 2015,1445 2005,1399 2003,1405 1977,1337 1975,1341 1953,1303 1911,1253 1905,1233 1853,1181 1811,1157",
        "1835,1065 1967,1199 1899,1125 1907,1121 1863,1077 1859,1065"
    ]),
    evaInk(115.0, 3.0, 7.0, 3, [
        "1797,1253 1803,1345 1805,1299 1803,1313"
    ]),
    evaInk(104.0, 39.0, 32.0, 3, [
        "2021,1543 2013,1591 2021,1583 2015,1583 2025,1557",
        "2005,1483 1999,1487 2007,1503 2001,1529 2005,1543 1985,1613 1975,1627 1969,1625 1973,1599 1969,1555 1969,1593 1965,1591 1957,1625 1907,1703 1961,1669 1999,1611 2013,1535 2011,1495 2009,1501",
        "1969,1477 1973,1545 1975,1485",
        "1963,1435 1965,1457 1971,1447",
        "1809,1393 1813,1451 1819,1439 1815,1395",
        "1945,1327 1971,1369 1957,1335",
        "1899,1287 1909,1295 1905,1301 1907,1297 1935,1349 1955,1415 1961,1409 1951,1391 1961,1383 1971,1393 1973,1413 1989,1425 1981,1403 1987,1397 1983,1401 1951,1345",
        "1797,1205 1803,1251 1817,1291 1813,1253 1821,1241 1825,1249 1825,1237 1835,1253 1819,1223",
        "1797,1187 1797,1199 1879,1255 1941,1321 1885,1251"
    ]),
    evaInk(120.0, 9.0, 0.0, 3, [
        "1835,1291 1831,1309 1839,1337 1841,1421 1841,1333",
        "1855,1181 1907,1233 1913,1253 1955,1303 1975,1339 1979,1335 2003,1389 2003,1403 2007,1399 2015,1443 2019,1439 2031,1525 2019,1439 1979,1333 1927,1255",
        "1797,1135 1797,1143 1803,1141 1811,1155 1829,1161 1851,1179",
        "1861,1065 1865,1077 1895,1103 1921,1137 1879,1067"
    ]),
    evaInk(133.0, 41.0, 10.0, 3, [
        "1835,1291 1831,1309 1839,1337 1841,1421 1843,1333",
        "1797,1133 1797,1143 1803,1141 1811,1155 1853,1179 1907,1233 1913,1253 1955,1303 1975,1339 1979,1335 2003,1389 2003,1403 2007,1399 2015,1443 2019,1439 2031,1525 2029,1475 2015,1419 1963,1301 1901,1223",
        "1861,1065 1865,1077 1895,1103 1909,1127 1935,1151 1879,1065"
    ]),
    evaInk(81.0, 8.0, 6.0, 3, [
        "2007,1585 2001,1609 1969,1661 1917,1697 1923,1699 1923,1693 1959,1675 1969,1661 1963,1673 1983,1651 1985,1637 1991,1639 1997,1629 1991,1637 1989,1629",
        "2035,1557 2013,1591 2013,1603 2035,1567",
        "2009,1475 2013,1587 2013,1525 2017,1525 2017,1557 2019,1521",
        "1957,1437 1965,1505 1969,1501 1969,1567 1971,1509",
        "1973,1373 1969,1375 1997,1431",
        "1897,1289 1917,1323 1945,1397 1927,1339",
        "1847,1233 1865,1249 1855,1247 1923,1301 1929,1315 1913,1299 1967,1371 1971,1369 1963,1355 1961,1359 1951,1345 1959,1349 1931,1309",
        "1975,1221 2007,1269 1991,1233",
        "1797,1219 1803,1311 1805,1285 1819,1299 1815,1301 1817,1365 1813,1363 1809,1395 1823,1339 1823,1309 1807,1275",
        "1831,1065 1853,1093 1855,1089 1869,1107 1879,1109 1891,1121 1879,1115 1957,1189"
    ]),
    evaInk(188.0, 90.0, 51.0, 3, [
        "1847,1417 1821,1533 1825,1537 1831,1531 1827,1549 1851,1457 1853,1427",
        "1977,1323 2005,1387 2003,1371",
        "1797,1127 1903,1223 1963,1299 1955,1279 1905,1221 1901,1209 1851,1163 1835,1159 1827,1147",
        "1913,1115 1943,1159 1957,1155 1959,1161 1955,1137 1945,1143 1931,1139",
        "1881,1065 1909,1109 1907,1097",
        "1801,1065 1841,1095 1847,1109 1853,1109 1919,1175 1969,1235 2015,1303 2027,1339 2035,1347 2037,1389 2043,1399 2047,1455 2041,1477 2031,1467 2015,1403 2007,1393 2025,1447 2033,1515 2039,1525 2051,1485 2045,1379 2033,1335 2009,1281 1943,1187 1913,1155 1909,1157 1907,1147 1813,1065"
    ]),
    evaInk(198.0, 91.0, 36.0, 3, [
        "1929,1229 1963,1271 2011,1375 2027,1393 2025,1353 2013,1323 1985,1279 1971,1267 1967,1251 1951,1251 1949,1239",
        "1797,1067 1797,1115 1837,1141 1839,1137 1851,1143 1845,1117",
        "1897,1065 1937,1127 1941,1119 1933,1099 1915,1081 1913,1065"
    ]),
    evaInk(174.0, 85.0, 61.0, 3, [
        "1829,1251 1839,1273 1845,1333 1841,1449 1845,1417 1855,1425 1855,1355 1853,1359 1851,1319 1849,1335 1849,1315 1841,1307 1839,1283 1843,1283",
        "1937,1155 1935,1159 1967,1195 1957,1157 1943,1161"
    ]),
    evaInk(87.0, 4.0, 2.0, 3, [
        "1911,1315 1939,1373 1927,1339 1917,1329 1919,1321"
    ]),
    evaInk(121.0, 36.0, 15.0, 3, [
        "1827,1265 1823,1291 1829,1345 1823,1399 1829,1407 1831,1437 1817,1483 1821,1517 1841,1425 1837,1337 1829,1309 1835,1283",
        "1799,1143 1797,1165 1805,1173 1823,1175 1885,1229 1909,1267 1967,1335 2001,1407 2009,1469 2023,1491 2029,1545 2031,1527 2023,1497 2025,1477 2019,1477 2017,1439 2015,1445 2005,1399 2003,1405 1977,1337 1975,1341 1953,1303 1911,1253 1905,1233 1885,1217 1885,1211",
        "1845,1065 1865,1091 1879,1097 1907,1125 1893,1103 1863,1077 1859,1065"
    ]),
    evaInk(173.0, 95.0, 83.0, 3, [
        "1961,1167 1957,1177 1949,1175 1967,1195"
    ]),
    evaInk(115.0, 43.0, 33.0, 3, [
        "2005,1483 1999,1487 2007,1503 2001,1529 2005,1543 1981,1621 1971,1627 1969,1577 1959,1621 1963,1641 1957,1651 1965,1645 1969,1653 1977,1647 1997,1601 1999,1605 2001,1587 2003,1593 2011,1537",
        "1963,1435 1965,1457 1971,1447",
        "1923,1313 1919,1317 1943,1369 1955,1415 1961,1409 1951,1391 1961,1383 1971,1393 1973,1413 1989,1425 1965,1371",
        "1807,1243 1809,1273 1817,1291 1813,1281 1817,1245",
        "1797,1187 1799,1197 1841,1223 1897,1271 1941,1321 1885,1251"
    ]),
    evaInk(163.0, 60.0, 60.0, 3, [
        "1809,1297 1805,1367 1805,1349 1811,1361"
    ]),
    evaInk(182.0, 87.0, 58.0, 3, [
        "1847,1417 1821,1533 1825,1537 1831,1531 1827,1549 1851,1457 1853,1427",
        "2037,1359 2051,1445 2049,1487 2041,1509 2033,1495 2033,1515 2039,1525 2049,1503 2051,1431 2045,1379",
        "1973,1233 2013,1295 2035,1349 2009,1281",
        "1931,1145 1943,1159 1961,1157 1959,1149 1939,1153",
        "1805,1065 1905,1149 1967,1223 1943,1187 1913,1155 1909,1157 1907,1147 1813,1065"
    ]),
    evaInk(107.0, 46.0, 46.0, 3, [
        "1939,1663 1907,1703 1943,1677 1933,1679",
        "1797,1207 1803,1233 1807,1221 1817,1227"
    ]),
    evaInk(105.0, 31.0, 16.0, 3, [
        "1817,1403 1821,1441 1815,1449 1815,1469 1829,1419",
        "1821,1243 1815,1253 1817,1267 1827,1263"
    ]),
    evaInk(195.0, 95.0, 37.0, 3, [
        "1929,1229 1943,1249 1949,1239"
    ]),
]

private let evaBodySilhouette = evaOutlines(0, [
        "1681,683 1721,727 1727,727 1745,747 1761,755",
        "1707,109 1697,109 1695,105 1685,105 1683,101 1665,101 1663,97 1609,97 1607,101 1593,101 1591,105 1581,105 1579,109 1573,109 1571,113 1565,113 1563,117 1549,121 1543,129 1537,129 1523,145 1517,145 1515,143 1515,81 1511,79 1511,57 1507,55 1507,41 1503,39 1499,25 1487,13 1481,13 1479,9 1473,9 1471,5 1453,5 1451,1 1429,1 1427,5 1405,5 1403,9 1393,9 1391,13 1369,17 1367,21 1361,21 1359,25 1353,25 1351,29 1345,29 1343,33 1329,37 1323,45 1317,45 1315,49 1309,49 1307,45 1301,45 1299,41 1289,41 1287,37 1277,37 1275,33 1265,33 1263,29 1253,29 1251,25 1237,25 1235,21 1221,21 1219,17 1193,17 1191,13 1109,13 1107,17 1089,17 1087,21 1073,21 1071,25 1057,25 1055,29 1049,29 1047,33 1037,33 1035,37 1029,37 1027,41 1021,41 1019,45 1005,45 1003,41 953,41 951,45 933,45 931,49 909,53 907,57 893,61 887,69 881,69 875,77 869,77 825,121 825,127 807,145 713,145 711,149 689,149 687,153 669,153 667,157 657,157 655,161 645,161 643,165 637,165 625,177 625,183 621,185 621,195 617,197 617,243 621,245 621,263 625,265 625,279 629,281 629,295 633,297 633,303 625,305 623,301 605,301 603,297 545,297 543,301 521,305 519,309 513,309 511,313 505,313 503,317 489,321 481,329 483,331 485,327 507,327 509,323 527,323 529,327 555,327 557,331 571,331 573,335 587,335 589,339 599,339 601,343 611,343 613,347 625,349 625,355 619,361 613,361 607,369 601,369 565,405 565,411 553,421 549,435 541,441 541,447 537,449 537,455 533,457 533,467 529,469 529,479 525,481 525,491 521,493 521,507 517,511 523,511 541,491 547,491 557,479 563,479 573,467 587,463 593,455 599,455 601,451 607,451 609,447 615,447 617,443 623,443 625,439 633,441 633,447 629,449 629,455 625,457 625,467 621,469 621,475 617,477 613,499 609,501 609,515 605,517 605,527 601,529 601,543 597,545 597,563 593,565 593,587 589,589 589,683 593,685 593,699 599,699 599,685 603,683 603,673 607,671 607,657 611,655 611,649 615,647 615,637 619,635 619,629 623,627 623,617 627,615 627,609 631,607 631,601 635,599 635,593 639,591 643,577 651,571 651,565 655,563 657,571 661,573 661,607 665,609 665,639 669,641 669,667 673,669 673,687 677,689 677,703 681,705 681,715 685,717 685,727 689,729 689,735 685,737 685,747 681,749 681,759 677,761 677,767 673,769 673,779 669,781 669,787 665,789 661,803 653,809 649,823 637,833 637,839 621,853 621,859 617,861 617,899 475,999 483,999 485,995 491,995 493,991 503,991 505,987 511,987 513,983 527,979 533,971 539,971 541,967 555,963 561,955 569,957 521,1005 521,1011 505,1025 505,1031 493,1041 493,1047 481,1057 481,1063 463,1081 449,1085 443,1093 429,1097 423,1105 417,1105 411,1113 397,1117 391,1125 377,1129 371,1137 365,1137 359,1145 345,1149 339,1157 325,1161 319,1169 313,1169 307,1177 293,1181 287,1189 273,1193 267,1201 261,1201 255,1209 241,1213 235,1221 229,1221 223,1229 217,1229 211,1237 205,1237 199,1245 193,1245 187,1253 181,1253 175,1261 169,1261 163,1269 157,1269 151,1277 145,1277 139,1285 133,1285 123,1297 117,1297 111,1305 105,1305 99,1313 93,1313 87,1321 81,1321 75,1329 69,1329 63,1337 57,1337 51,1345 45,1345 39,1353 33,1353 27,1361 21,1361 13,1369 13,1375 5,1381 5,1411 9,1413 9,1427 13,1429 13,1435 17,1437 17,1447 21,1449 21,1455 25,1457 25,1463 29,1465 29,1471 33,1473 33,1479 37,1481 37,1487 41,1489 45,1503 53,1509 53,1515 57,1517 57,1523 61,1525 61,1531 65,1533 65,1543 69,1545 69,1551 73,1553 73,1559 77,1561 77,1571 81,1573 81,1583 85,1585 85,1599 81,1601 81,1635 77,1637 77,1699 81,1701 81,1731 85,1733 85,1751 89,1753 89,1763 93,1765 97,1787 101,1789 101,1795 105,1797 105,1803 109,1805 109,1811 113,1813 117,1827 125,1833 125,1839 165,1879 171,1879 177,1887 183,1887 175,1879 175,1873 167,1867 167,1861 159,1855 159,1849 155,1847 155,1841 151,1839 151,1833 147,1831 147,1821 143,1819 143,1809 139,1807 139,1793 135,1791 135,1773 131,1771 131,1705 135,1703 135,1681 139,1679 139,1673 143,1671 153,1681 153,1687 165,1697 165,1703 173,1709 173,1715 185,1725 185,1731 197,1741 197,1747 209,1757 209,1763 221,1773 221,1779 229,1785 229,1791 241,1801 241,1807 253,1817 253,1823 265,1833 265,1839 277,1849 277,1855 285,1861 285,1867 297,1877 297,1883 309,1893 309,1899 321,1909 305,1925 305,1931 301,1933 301,1939 297,1941 297,1971 301,1973 301,1983 305,1985 305,1995 309,1997 313,2011 321,2019 327,2019 329,2023 355,2023 357,2019 367,2019 369,2015 375,2015 377,2011 381,2013 381,2019 377,2021 377,2031 373,2033 373,2039 369,2041 369,2047 365,2049 365,2059 359,2065 325,2065 321,2069 321,2075 317,2077 317,2083 313,2085 309,2099 301,2105 301,2111 297,2113 297,2119 293,2121 293,2127 289,2129 289,2135 285,2137 283,2145 279,2143 279,2133 275,2131 275,2105 271,2103 271,2093 249,2089 249,2095 245,2097 245,2107 241,2109 241,2123 237,2125 237,2139 233,2141 233,2155 229,2157 229,2167 225,2169 225,2183 221,2185 221,2195 229,2201 229,2207 237,2213 237,2219 245,2225 245,2231 253,2237 253,2243 261,2251 267,2251 269,2255 287,2255 289,2259 307,2259 309,2263 327,2263 329,2267 339,2267 343,2263 343,2257 351,2251 355,2237 361,2231 365,2233 365,2239 361,2241 361,2251 357,2253 357,2267 353,2269 353,2287 349,2289 349,2323 345,2325 345,2355 349,2357 349,2367 1491,2367 1495,2363 1495,2345 1499,2343 1499,2325 1503,2323 1503,2309 1507,2307 1507,2289 1511,2287 1511,2273 1515,2271 1515,2253 1519,2251 1519,2229 1523,2227 1523,2205 1527,2203 1527,2173 1531,2171 1531,2109 1535,2107 1535,2073 1539,2071 1539,2049 1543,2047 1543,2025 1547,2023 1547,2005 1551,2003 1551,1981 1555,1979 1555,1961 1559,1959 1559,1941 1563,1939 1563,1921 1567,1919 1567,1901 1571,1899 1571,1889 1573,1887 1599,1887 1599,1881 1603,1879 1603,1865 1607,1863 1607,1853 1611,1851 1611,1837 1615,1835 1615,1821 1619,1819 1619,1809 1623,1807 1627,1793 1635,1787 1635,1781 1639,1779 1639,1773 1643,1771 1647,1757 1655,1751 1655,1745 1659,1743 1659,1737 1663,1735 1667,1721 1675,1715 1675,1709 1679,1707 1679,1701 1683,1699 1683,1693 1687,1691 1691,1677 1699,1671 1699,1665 1703,1663 1703,1657 1707,1655 1707,1649 1711,1647 1711,1641 1715,1639 1715,1633 1719,1631 1723,1617 1731,1611 1731,1605 1735,1603 1735,1597 1739,1595 1739,1589 1743,1587 1743,1581 1747,1579 1747,1573 1751,1571 1751,1565 1755,1563 1755,1553 1759,1551 1765,1535 1769,1537 1769,1547 1765,1549 1765,1559 1761,1561 1761,1571 1757,1573 1753,1595 1749,1597 1749,1603 1745,1605 1745,1615 1741,1617 1741,1623 1737,1625 1737,1631 1733,1633 1733,1639 1729,1641 1729,1647 1725,1649 1725,1655 1721,1657 1717,1671 1709,1677 1709,1683 1705,1685 1701,1699 1693,1705 1693,1711 1685,1717 1685,1723 1673,1733 1673,1739 1669,1743 1673,1739 1679,1739 1689,1727 1695,1727 1713,1707 1719,1707 1755,1671 1755,1665 1771,1651 1771,1645 1783,1635 1783,1629 1791,1623 1791,1617 1799,1611 1799,1605 1803,1603 1803,1597 1807,1595 1807,1589 1811,1587 1811,1581 1815,1579 1815,1573 1819,1571 1819,1565 1823,1563 1795,1281 1795,1065 1797,1063 1927,1063 1927,1057 1923,1055 1923,1045 1919,1043 1919,1037 1915,1035 1911,1021 1903,1015 1903,1009 1899,1007 1895,993 1887,987 1887,981 1879,975 1879,969 1871,963 1871,957 1863,951 1863,945 1855,939 1855,933 1843,923 1843,917 1835,911 1835,905 1819,891 1819,885 1807,875 1807,869 1791,855 1791,849 1779,839 1779,833 1763,819 1763,813 1747,799 1747,793 1735,783 1735,777 1727,771 1727,765 1715,755 1715,749 1707,743 1707,737 1699,731 1699,725 1691,719 1691,713 1683,707 1683,701 1675,695 1675,689 1671,687 1671,681 1667,679 1669,671 1665,673 1649,653 1635,651 1635,413 1637,411 1687,411 1687,405 1683,403 1683,393 1679,391 1679,381 1675,379 1675,369 1671,367 1671,357 1667,355 1667,349 1663,347 1663,337 1659,335 1659,329 1663,327 1669,333 1669,339 1681,349 1681,355 1689,361 1689,367 1697,373 1697,379 1701,381 1705,395 1713,401 1713,407 1717,411 1735,411 1735,397 1731,395 1727,373 1723,371 1723,365 1719,363 1719,353 1715,351 1715,345 1711,343 1711,337 1707,335 1707,329 1703,327 1703,321 1699,319 1695,305 1683,295 1683,289 1671,279 1671,273 1643,245 1637,245 1627,233 1621,233 1615,225 1609,225 1607,221 1627,219 1629,223 1647,223 1649,227 1659,227 1661,231 1675,231 1677,235 1683,235 1685,239 1695,239 1697,243 1703,243 1705,247 1711,247 1713,251 1719,251 1721,255 1735,259 1741,267 1747,267 1753,275 1759,275 1769,287 1771,285 1763,279 1763,273 1743,255 1743,249 1731,237 1725,237 1707,217 1701,217 1695,209 1689,209 1683,201 1677,201 1675,197 1669,197 1667,193 1657,193 1655,189 1649,189 1647,185 1633,185 1631,181 1609,181 1607,177 1589,177 1587,181 1565,181 1563,185 1553,185 1551,181 1577,155 1583,155 1593,143 1599,143 1605,135 1619,131 1625,123 1635,123 1637,119 1643,119 1645,115 1659,115 1661,111 1707,111",
        "1395,1891 1401,1897 1401,1907 1397,1909 1389,1955 1373,1993 1373,2007 1361,2033 1361,2047 1353,2061 1353,2075 1349,2077 1349,2091 1341,2109 1341,2127 1337,2129 1333,2223 1329,2225 1329,2331 1325,2333 1325,2351 1313,2357 1303,2343 1299,2317 1291,2303 1291,2285 1287,2283 1283,2245 1279,2243 1279,2217 1275,2215 1271,2137 1267,2135 1267,2065 1263,2063 1263,1981 1271,1961 1283,1951 1285,1943",
        "643,1343 649,1349 649,1359 637,1377 637,1387 621,1425 621,1439 613,1457 613,1479 609,1481 609,1579 613,1581 621,1623 649,1671 673,1695 691,1703 729,1743 735,1743 757,1765 761,1815 749,1829 749,1835 711,1873 705,1873 691,1889 685,1889 671,1905 665,1905 651,1921 645,1921 631,1937 625,1937 567,1993 561,1993 535,1959 535,1953 547,1939 551,1917 547,1915 547,1901 531,1873 523,1867 523,1861 465,1857 451,1835 451,1825 423,1767 423,1757 415,1747 415,1737 407,1727 399,1697 387,1679 387,1669 379,1659 379,1649 371,1639 363,1609 351,1591 351,1581 343,1571 343,1561 335,1551 327,1521 315,1503 307,1433 321,1423 363,1411 373,1403 383,1403 393,1395 403,1395 453,1371 465,1377 433,1445 433,1455 421,1481 421,1495 417,1497 413,1539 409,1541 409,1631 413,1633 413,1651 437,1707 455,1723 439,1683 439,1617 443,1615 443,1597 447,1595 455,1561 479,1513 487,1507 495,1489 511,1475 511,1469 577,1399 583,1399 637,1343"
    ])[0]

// The irises, sclera, lashes and both reflections use colours sampled from the eyes themselves.
// At native 4.3-inch size several pigments share a display pixel. The second
// swatch is matched to the original 200-pixel portrait after that coverage is applied.
private struct EVAEyeInk {
    let color: DashColor
    let compactColor: DashColor
    let path: DashPath
}

private func evaEyeInk(_ color: DashColor, _ compactColor: DashColor, _ outlines: [String]) -> EVAEyeInk {
    return EVAEyeInk(color: color, compactColor: compactColor, path: evaOutlines(0, outlines)[0])
}

private let evaEyes = [
    evaEyeInk(rgba(123.0, 127.0, 137.0), rgba(120.0, 128.0, 157.0), [
        "872,698 872,702 864,710 864,734 882,752 886,752 898,764 902,764 906,760 916,770 916,772 912,774 914,780 922,780 926,784 934,784 936,778 938,776 942,780 946,776 948,778 950,788 962,788 966,784 978,784 986,776 990,776 996,770 996,762 1000,758 1000,754 1004,750 1004,730 1012,722 1012,718 1008,714 1010,712 1014,712 1018,716 1024,714 1020,710 1020,706 1006,692 1002,692 986,676 982,676 978,672 974,672 970,668 966,668 962,664 954,664 950,660 930,660 926,664 918,664 910,672 906,672 902,676 898,676 894,680 890,680",
        "916,772 918,772 920,774 918,776",
        "1242,604 1234,612 1230,612 1216,626 1216,630 1204,642 1204,646 1200,650 1204,654 1200,658 1200,666 1196,670 1196,674 1204,682 1204,690 1218,704 1222,704 1224,706 1226,712 1234,712 1238,716 1242,716 1246,720 1250,720 1252,722 1254,728 1266,728 1270,732 1282,732 1286,728 1298,728 1314,712 1318,716 1322,716 1332,706 1332,694 1342,684 1346,684 1356,674 1356,670 1360,666 1360,662 1368,654 1368,642 1346,620 1342,620 1338,616 1334,616 1330,612 1322,612 1318,608 1306,608 1302,604 1278,604 1274,600 1254,600 1250,604"
    ]),
    evaEyeInk(rgba(254.0, 253.0, 255.0), rgba(255.0, 255.0, 255.0), [
        "948,784 950,788 964,786 952,788",
        "980,780 972,784 978,784",
        "892,758 898,764 900,764",
        "880,748 882,752 884,752",
        "1268,730 1270,732 1284,730",
        "1300,726 1294,728 1298,728",
        "1006,704 1006,708 1008,712 1014,712 1008,704",
        "886,722 886,734 888,724 894,716 906,702 908,704 908,710 896,726 890,736 890,740 904,760 906,760 916,770 916,772 912,774 912,778 922,780 926,784 930,784 922,778 930,774 936,778 938,776 942,780 946,776 948,780 966,774 974,774 992,768 994,770 990,776 996,770 996,762 1000,758 1000,754 1004,750 1004,730 1012,722 1012,718 1010,716 1010,720 1008,722 1004,722 994,710 998,724 996,746 990,758 976,770 960,770 942,758 942,754 948,748 948,744 946,742 942,744 942,748 938,752 932,748 924,738 916,720 914,710 916,696 914,692 910,694 898,704",
        "916,772 918,772 920,774 918,776",
        "958,690 962,710 972,714 982,712 984,708 984,702 978,698 964,690",
        "988,684 998,694 1004,698 1006,696 1016,704 1008,694 1004,694 992,686",
        "1266,682 1262,680 1260,684 1256,692 1258,694 1268,688",
        "894,680 890,680 876,694 876,698 878,698 882,690",
        "900,676 898,676 896,680",
        "1356,672 1344,684 1346,684 1356,674",
        "912,670 916,668 924,666 916,666",
        "1368,650 1362,660 1368,654",
        "1346,652 1342,646 1338,646 1324,634 1318,632 1322,640 1322,658 1316,684 1310,698 1304,704 1292,712 1282,716 1274,716 1266,712 1254,702 1254,698 1250,696 1244,688 1234,668 1234,650 1238,644 1238,640 1218,660 1220,662 1220,666 1216,676 1212,680 1208,678 1210,670 1216,664 1216,662 1214,662 1214,664 1200,678 1204,682 1204,690 1218,704 1222,704 1224,706 1226,712 1234,712 1238,716 1242,716 1246,720 1250,720 1252,722 1254,728 1256,728 1254,722 1258,720 1264,722 1276,722 1302,716 1304,718 1302,724 1314,712 1326,704 1328,704 1330,708 1332,706 1332,694 1340,684 1338,682 1342,674 1346,660",
        "1336,646 1340,648 1342,654 1340,656 1336,652",
        "1352,630 1352,632 1364,638 1356,630",
        "1284,626 1282,630 1282,642 1294,652 1300,652 1306,650 1310,646 1312,640 1310,634 1306,630 1298,626",
        "1326,612 1344,622 1348,622 1346,620 1342,620 1338,616 1334,616 1330,612",
        "1302,606 1278,604 1274,600 1256,604 1250,608 1244,608 1218,626 1216,630 1204,642 1204,646 1200,650 1204,652 1208,646 1232,620 1244,612 1260,606 1290,604 1294,606"
    ]),
    evaEyeInk(rgba(0.0, 0.0, 30.0), rgba(0.0, 0.0, 0.0), [
        "986,774 982,774 974,778 966,778 960,780 954,780 952,782 954,784 970,782 974,780 980,778",
        "1300,720 1298,720 1282,724 1262,726 1268,728 1284,728 1298,724",
        "1326,708 1320,710 1320,712 1326,710",
        "864,710 864,714 868,718 870,720 868,724 864,726 864,732 898,760 900,758 896,754 884,738 882,730 882,726 888,712 904,694 914,688 920,692 918,698 918,716 926,736 932,746 938,748 938,742 934,736 934,734 928,720 930,702 932,702 934,704 940,704 944,696 946,702 942,704 942,708 946,722 956,730 966,732 974,720 978,718 982,722 982,718 976,718 966,716 962,714 956,704 954,690 958,686 964,686 970,690 974,690 990,706 988,712 988,722 990,732 988,750 974,764 964,764 956,760 950,752 946,754 946,758 952,762 962,766 968,768 976,766 990,754 994,744 994,724 990,714 990,708 994,706 1006,718 1008,718 1000,698 984,686 978,684 968,678 962,676 946,670 938,668 922,670 902,678 886,692 878,702 874,702 872,698 872,702 870,704 870,708",
        "940,660 970,672 974,674 978,674 992,682 986,676 982,676 978,672 974,672 970,668 966,668 962,664 954,664 950,660",
        "1350,624 1342,626 1326,616 1318,608 1260,610 1248,614 1234,622 1210,648 1202,664 1200,672 1202,672 1212,660 1220,654 1236,636 1240,636 1242,640 1242,646 1238,652 1238,668 1242,674 1242,678 1250,690 1254,692 1256,686 1248,666 1250,650 1254,646 1254,642 1258,642 1260,638 1264,642 1262,658 1266,668 1276,680 1280,680 1288,674 1292,666 1292,660 1296,656 1292,654 1280,644 1278,638 1280,626 1286,622 1302,624 1312,632 1314,640 1312,648 1306,654 1302,656 1308,668 1308,682 1306,690 1298,698 1284,706 1270,704 1266,700 1264,694 1262,694 1258,698 1258,700 1270,710 1278,714 1290,710 1294,706 1298,706 1306,698 1314,682 1314,674 1318,664 1318,638 1316,636 1316,630 1318,628 1338,640 1348,650 1350,658 1344,680 1346,680 1352,672 1362,652 1368,646 1368,642 1362,642 1354,638 1348,630 1350,628 1352,628"
    ]),
    evaEyeInk(rgba(44.0, 104.0, 181.0), rgba(6.0, 66.0, 143.0), [
        "934,688 930,692 926,702 926,716 934,736 940,742 940,744 944,740 946,740 950,744 948,750 956,758 964,762 974,762 986,750 990,734 986,722 986,714 984,712 972,716 980,718 974,720 966,730 958,730 952,726 952,728 948,724 946,716 948,692 946,688",
        "1264,628 1254,634 1248,646 1246,656 1248,672 1250,680 1252,680 1256,686 1262,680 1268,682 1268,702 1270,704 1284,706 1298,698 1304,690 1308,682 1308,664 1306,664 1306,662 1304,662 1300,656 1298,656 1294,660 1292,660 1290,666 1284,674 1280,676 1270,670 1266,658 1268,632 1266,628"
    ]),
    evaEyeInk(rgba(7.0, 1.0, 3.0), rgba(0.0, 0.0, 0.0), [
        "986,774 982,774 974,778 966,778 960,780 954,780 952,782 954,784 970,782 974,780 980,778",
        "946,754 946,758 948,758 948,754",
        "934,744 932,746 936,748 938,744",
        "926,732 926,736 928,736 928,732",
        "1300,720 1298,720 1282,724 1262,726 1268,728 1284,728 1298,724",
        "1326,708 1320,710 1320,712 1326,710",
        "1290,708 1284,710 1288,710",
        "956,708 956,712 964,720 970,720 960,712 958,708",
        "1298,704 1294,704 1292,706 1296,706",
        "1302,700 1300,700 1300,702",
        "1260,698 1258,700 1264,706 1272,712 1272,710 1274,710 1268,708 1262,698 1262,696",
        "1250,688 1250,690 1252,692 1254,688",
        "1310,686 1308,688 1308,692",
        "1000,698 984,686 978,684 968,678 962,676 946,670 928,668 918,670 902,678 886,692 878,702 874,702 872,698 872,702 870,704 870,708 864,710 864,714 868,718 870,720 868,724 864,726 864,732 898,760 900,758 896,754 884,738 882,730 882,726 884,718 890,708 908,692 916,688 922,694 924,694 926,688 934,682 948,682 952,684 964,686 970,690 974,690 990,706 988,708 990,714 990,708 994,706 1006,718 1008,716 1002,708",
        "940,660 970,672 974,674 978,674 992,682 986,676 982,676 978,672 974,672 970,668 966,668 962,664 954,664 950,660",
        "1276,640 1276,644 1278,646 1280,652 1288,656 1292,656 1288,650 1278,644 1280,642",
        "1200,668 1200,672 1202,672 1212,660 1220,654 1236,636 1254,622 1264,620 1272,620 1276,622 1276,632 1278,630 1280,626 1286,622 1302,624 1312,632 1314,642 1312,648 1306,654 1306,656 1312,658 1312,682 1314,680 1316,668 1314,668 1318,664 1318,638 1316,636 1316,630 1318,628 1338,640 1348,650 1350,658 1344,680 1346,680 1354,670 1362,652 1368,646 1368,642 1362,642 1354,638 1348,630 1350,628 1352,628 1350,624 1342,626 1326,616 1318,608 1260,610 1248,614 1234,622 1210,648"
    ]),
    evaEyeInk(rgba(196.0, 179.0, 180.0), rgba(234.0, 216.0, 206.0), [
        "984,778 980,780 970,784 980,780",
        "940,776 942,780 944,778",
        "912,774 914,780 922,780 926,784 936,782 936,776 918,776 916,772",
        "926,778 930,776 934,778 934,780 930,782",
        "996,768 990,768 984,772 980,772 972,776 964,776 954,780 950,780 948,786 960,788 964,786 952,786 948,782 952,780 966,776 974,776 982,772 992,770 988,776 990,776 996,770",
        "892,756 900,764 902,764",
        "876,744 878,748 884,752",
        "864,718 866,724 866,720",
        "1304,720 1302,718 1298,716 1294,720 1286,720 1272,724 1256,720 1254,722 1254,728 1258,728 1256,726 1258,722 1264,724 1274,724 1300,718 1302,722 1290,728 1294,728 1302,724",
        "1332,706 1330,704 1326,704 1316,712 1326,704 1330,706 1328,708",
        "884,728 894,748 904,760 894,748 890,738 896,724 910,710 912,698 910,698 910,700 906,702 890,720 888,716 902,698 910,692 914,692 916,720 924,738 932,746 932,748 938,752 940,752 942,744 946,742 948,744 948,748 944,752 944,760 950,764 956,766 958,768 972,770 978,768 988,758 996,744 996,718 992,710 994,710 1004,722 1010,724 1012,718 1010,716 1008,720 1004,720 994,708 992,710 996,722 996,744 988,760 978,768 972,770 960,768 944,758 944,754 948,748 948,744 946,742 944,742 940,744 940,748 938,752 934,750 928,742 920,728 916,716 916,692 910,692 900,700 886,720",
        "888,720 888,724 886,728 884,724",
        "896,718 898,720 890,730 890,726",
        "958,690 960,706 962,712 972,716 984,712 986,710 986,706 978,696 964,688",
        "958,690 964,688 966,692 976,696 984,704 984,712 976,714 964,712 960,708 960,694 958,692",
        "972,678 986,684 1000,696 1004,702 1004,708 1008,712 1004,706 1006,704 1008,704 1018,716 1024,714 1016,712 1010,704 1012,704 1020,708 1020,706 1012,700 1012,698 1006,692 1002,692 994,686 978,678",
        "992,688 994,688 1000,692 998,694",
        "900,676 888,684 878,698 876,698 876,696 874,698 878,700 884,690",
        "908,672 906,672 904,676",
        "948,666 932,662 930,664 918,664 912,672 920,668 924,668 932,664 942,668",
        "1204,656 1200,660 1200,662",
        "1368,650 1360,660 1364,656",
        "1356,672 1344,684 1340,682 1346,662 1346,650 1342,646 1330,636 1318,630 1318,634 1320,640 1320,658 1316,682 1312,692 1302,704 1292,712 1282,716 1276,716 1266,712 1256,702 1256,696 1262,690 1266,692 1268,686 1266,682 1262,680 1256,688 1256,694 1252,696 1248,692 1240,680 1236,668 1236,650 1240,644 1238,638 1210,666 1202,676 1198,674 1198,668 1196,674 1204,682 1204,690 1210,696 1216,674 1222,662 1222,656 1238,640 1240,644 1236,648 1236,670 1238,674 1240,680 1248,692 1256,698 1256,702 1262,708 1276,716 1280,716 1298,708 1308,698 1316,684 1316,680 1320,668 1320,632 1322,632 1330,638 1338,660 1342,658 1344,654 1346,654 1344,674 1340,680 1340,684 1348,682 1356,674",
        "1264,682 1266,684 1266,688 1258,694 1256,688",
        "1208,670 1208,674 1206,676 1206,672",
        "1214,662 1216,662 1216,664 1214,664",
        "1350,630 1354,634 1364,638 1354,634 1350,630 1354,628",
        "1284,624 1280,630 1282,642 1286,648 1298,654 1308,650 1312,646 1312,634 1308,630 1298,624",
        "1286,624 1298,624 1302,628 1306,628 1310,634 1312,646 1306,652 1294,652 1282,642 1280,632",
        "1326,612 1344,624 1348,624 1344,624",
        "1302,606 1294,604 1254,608 1252,606 1256,604 1274,600 1264,600 1252,604 1236,612 1216,626 1216,630 1224,622 1234,616 1236,616 1212,640 1204,654 1218,634 1234,620 1246,612 1260,608 1284,606 1302,608",
        "1244,610 1248,608 1252,608 1246,612",
        "1294,606 1300,604 1300,606 1296,608"
    ]),
    evaEyeInk(rgba(20.0, 48.0, 117.0), rgba(1.0, 10.0, 79.0), [
        "932,690 926,696 924,702 924,716 930,734 940,744 930,724 930,712 934,716 934,718 938,720 938,714 942,712 944,714 944,720 958,732 966,732 974,720 978,720 982,722 986,718 988,728 988,746 984,752 976,760 972,764 966,764 956,760 950,752 954,758 962,762 972,764 976,762 986,750 990,736 990,728 986,714 986,718 972,716 974,720 970,724 964,730 960,730 952,726 948,722 948,686 944,686",
        "1266,626 1256,630 1246,642 1244,654 1246,672 1248,678 1254,682 1256,686 1256,682 1252,678 1248,666 1248,656 1250,652 1252,654 1254,662 1260,660 1264,668 1276,680 1280,680 1288,674 1294,662 1296,658 1304,660 1308,668 1308,674 1308,684 1302,694 1294,702 1284,706 1270,704 1268,702 1272,706 1286,706 1296,700 1304,692 1308,682 1308,666 1302,656 1296,654 1296,656 1280,670 1274,664 1270,664 1268,660 1270,632"
    ]),
    evaEyeInk(rgba(75.0, 153.0, 214.0), rgba(76.0, 156.0, 214.0), [
        "938,736 942,740 942,746 944,742 946,742 948,744 948,750 950,750 956,758 966,762 972,762 982,754 984,748 984,744 976,750 974,746 970,746 964,742 964,734 958,734 950,730 948,730 950,734 948,738 940,736",
        "976,724 974,724 974,726 976,726",
        "984,712 972,714 978,716",
        "1300,662 1298,662 1300,670 1298,670 1296,678 1288,682 1272,682 1270,678 1264,678 1258,680 1260,682 1258,688 1262,682 1266,684 1266,688 1260,692 1264,690 1268,690 1268,698 1270,702 1284,704 1290,702 1302,692 1306,682 1306,670"
    ]),
    evaEyeInk(rgba(71.0, 55.0, 43.0), rgba(109.0, 93.0, 81.0), [
        "930,778 928,780 930,780 932,778",
        "988,772 984,772 976,776 964,778 950,782 952,784 968,784 988,774",
        "980,776 978,780 974,780 966,784 954,784 952,782 954,780 960,780 970,776",
        "946,752 944,758 948,760 944,756",
        "1300,720 1290,720 1280,724 1258,726 1264,728 1288,728 1300,722",
        "1300,722 1286,728 1268,726 1268,724 1282,724 1296,720",
        "864,716 868,720 868,722 864,726 868,724 870,720 868,716",
        "1328,706 1322,708 1318,714 1320,714 1326,710",
        "1324,708 1326,710 1322,712 1320,710",
        "958,706 958,710 962,714 970,716 962,714",
        "870,704 870,706 866,710 870,708",
        "916,688 910,692 906,692 898,698 884,718 880,728 884,738 886,740 892,750 896,754 894,756 892,756 878,744 874,742 864,734 876,744 900,760 900,756 892,750 884,734 882,724 890,710 904,694 914,690 918,692 920,690",
        "896,758 898,756 900,758 898,760",
        "872,698 872,702 878,704 882,696 898,680 908,676 910,674 918,672 924,668 944,668 950,672 958,674 960,676 968,676 972,680 976,682 978,684 982,684 986,688 990,690 990,692 994,692 1000,698 1000,702 1008,716 1006,718 996,706 986,704 986,700 976,692 970,690 964,686 958,686 956,688 958,686 962,686 974,692 984,700 988,706 988,710 992,714 990,710 994,706 1006,720 1008,718 1008,714 1004,710 1002,704 998,696 984,686 972,680 970,676 964,676 958,672 954,672 946,668 928,668 918,670 896,682 886,690 878,702 874,702",
        "936,660 948,664 952,668 958,668 964,672 968,672 972,676 978,676 982,678 978,676 974,676 962,668 954,668 940,660",
        "1346,630 1358,640 1366,640 1362,640 1350,634 1348,630 1352,628 1348,628",
        "1316,628 1316,636 1318,638 1318,668 1316,668 1314,680 1318,662 1318,638 1316,634 1318,628 1338,640 1348,650 1348,662 1342,682 1346,680 1356,670 1360,658 1368,646 1360,656 1360,662 1356,666 1354,670 1346,680 1344,678 1348,666 1348,648 1338,640 1328,634 1326,632",
        "1280,626 1278,630 1284,622 1296,622 1306,626 1312,634 1314,644 1306,652 1312,648 1314,640 1312,632 1308,628 1302,624 1286,622",
        "1234,612 1230,612 1224,618",
        "1318,608 1332,620 1338,622 1340,624 1350,624 1342,624",
        "1314,610 1304,608 1300,610 1290,608 1258,610 1242,616 1234,622 1212,644 1202,662 1200,672 1202,674 1210,662 1220,654 1236,638 1240,636 1242,640 1242,638 1238,636 1208,664 1202,672 1200,670 1202,664 1204,662 1206,656 1210,648 1228,626 1234,622 1238,620 1242,616 1262,610 1272,608 1302,610 1306,612 1314,612",
        "1248,604 1242,604 1236,610"
    ]),
    evaEyeInk(rgba(28.0, 77.0, 176.0), rgba(32.0, 83.0, 183.0), [
        "946,690 934,694 926,708 930,722 932,720 938,728 948,724",
        "1292,670 1284,678 1288,676",
        "1266,634 1256,638 1248,650 1248,666 1252,674 1254,670 1260,672 1262,668 1264,672 1268,674 1266,662"
    ]),
    evaEyeInk(rgba(8.0, 25.0, 77.0), rgba(0.0, 0.0, 59.0), [
        "988,714 992,728 992,736 988,750 976,762 986,754 992,740 992,722",
        "950,692 948,712 948,720 954,728 958,730 966,730 974,718 966,722 964,726 958,726 954,718 952,722 950,720",
        "932,686 926,692 922,698 922,710 926,726 934,740 938,742 934,738 926,724 924,716 924,702 932,690 940,686 946,684",
        "1304,656 1310,666 1308,684 1310,678 1310,666 1308,658",
        "1268,624 1256,628 1248,634 1248,638 1244,638 1242,640 1246,642 1246,646 1242,650 1242,668 1244,670 1246,678 1252,686 1254,684 1250,680 1246,672 1244,656 1246,646 1250,638 1258,630 1266,628 1270,632 1268,658 1270,670 1280,676 1284,674 1294,656 1280,664 1274,658 1274,648 1274,656 1272,658 1270,648 1272,644 1274,646 1274,630 1272,626"
    ]),
    evaEyeInk(rgba(157.0, 111.0, 94.0), rgba(195.0, 149.0, 119.0), [
        "926,778 930,782 934,780 934,778 930,776",
        "992,770 984,772 988,774 980,780 974,780 970,784 954,786 950,782 952,780 950,782 952,786 970,784 988,776",
        "864,734 874,744 900,762 904,762 898,754 900,758 898,760",
        "1256,724 1258,728 1284,728 1262,728 1260,726 1262,724 1268,724 1260,722",
        "1302,720 1300,718 1300,724 1286,728 1300,724",
        "864,716 868,720 868,722 864,724 866,724 868,720",
        "1328,706 1326,706 1320,708 1316,714 1322,714 1328,710",
        "1328,708 1326,710 1322,714 1318,712 1320,708 1326,706",
        "870,706 866,708 868,708",
        "1010,704 1016,710 1024,714",
        "872,698 874,702 878,702 880,696 890,686 910,672 928,668 946,668 950,672 968,676 992,692 1000,698 1004,708 1008,716 1006,720 1002,716 1004,720 1008,718 1002,698 986,686 972,678 978,676 996,686 994,684 986,680 982,680 978,676 974,676 970,672 954,668 938,660 930,660 928,664 930,664 932,660 934,660 940,664 946,664 950,668 942,668 932,666 924,668 920,668 902,676 884,690 878,700 876,700 874,696",
        "962,674 968,672 970,674 964,676",
        "952,670 958,668 960,670 954,672",
        "1368,646 1364,652 1354,672 1346,680 1342,680 1344,676 1342,682 1346,680 1356,670",
        "1352,634 1354,636 1366,640",
        "1270,608 1254,610 1234,620 1210,646 1200,664 1198,674 1202,674 1210,664 1202,674 1200,672 1200,664 1208,648 1234,620 1248,612 1260,608",
        "1250,604 1242,604 1234,612 1230,612 1220,622",
        "1252,604 1262,600 1254,600"
    ]),
    evaEyeInk(rgba(34.0, 75.0, 121.0), rgba(21.0, 57.0, 93.0), [
        "936,736 934,738 940,744 940,740",
        "950,724 950,728 952,730 960,732 954,730",
        "986,714 978,716 972,716 974,720 970,724 970,728 974,722 980,722 978,720 982,718 986,726 986,742 982,754 972,762 966,762 956,758 950,750 950,754 958,760 966,764 974,762 982,758 986,750 990,736 990,728",
        "938,688 946,686 948,690 948,686 946,686",
        "1254,680 1252,682 1256,686 1258,680",
        "1302,656 1296,654 1294,664 1300,660 1306,668 1306,682 1302,692 1290,702 1284,704 1276,704 1268,702 1270,704 1278,706 1286,706 1296,700 1304,692 1308,682 1308,666"
    ]),
    evaEyeInk(rgba(86.0, 59.0, 63.0), rgba(87.0, 48.0, 51.0), [
        "930,778 928,780 930,780 932,778",
        "1258,726 1262,726 1262,724 1268,724",
        "1320,710 1318,714 1322,714 1318,712",
        "954,672 964,676 958,672",
        "958,668 964,672 968,672 972,676 978,676 982,678 978,676 974,676 970,672",
        "1234,612 1230,612 1224,618",
        "1248,604 1242,604 1236,610"
    ]),
    evaEyeInk(rgba(224.0, 193.0, 185.0), rgba(232.0, 179.0, 170.0), [
        "948,784 950,788 962,786 952,788",
        "940,776 942,780 944,778",
        "912,774 914,780 922,780 926,784 930,784 922,778 928,776 918,776 916,772",
        "996,768 990,768 994,770 990,776 996,770",
        "1256,720 1254,722 1254,728 1256,728 1254,722",
        "1012,722 1010,716 1008,722 1004,722 1002,720 1010,724",
        "1322,706 1326,704 1328,704 1330,708 1332,706 1330,704 1326,704",
        "1006,704 1014,712 1008,704",
        "988,684 998,694 1004,698 1006,696 1016,704 1008,694 1004,694 992,686",
        "992,688 994,688 1000,692 998,694",
        "894,680 888,684 880,694",
        "1212,666 1206,672 1204,676 1200,678 1204,682 1204,690 1210,696 1216,676 1212,680 1208,678",
        "1208,670 1208,674 1206,676 1206,672",
        "912,670 916,668 924,666 916,666",
        "1274,600 1256,604 1250,608 1244,608 1216,628 1216,630 1220,626 1234,616 1236,618 1220,632 1232,620 1242,612 1258,608 1254,608 1252,606 1254,604",
        "1244,610 1248,608 1252,608 1246,612"
    ]),
    evaEyeInk(rgba(38.0, 43.0, 56.0), rgba(0.0, 5.0, 21.0), [
        "984,702 988,706 986,712 990,706",
        "1264,692 1256,698 1256,700 1262,706 1268,710 1256,700 1256,698 1262,692 1266,694 1268,700 1266,692",
        "914,690 918,692 916,714 916,698 918,692",
        "1242,638 1236,638 1230,644 1236,638 1240,638 1242,640"
    ]),
    evaEyeInk(rgba(50.0, 136.0, 212.0), rgba(70.0, 161.0, 242.0), [
        "938,736 940,740 942,738 948,738 952,744 958,746 962,754 966,756 974,756 978,754 978,756 978,754 984,748 984,744 976,750 974,746 970,746 964,742 964,734 958,734 950,730 948,730 950,734 948,738 940,736",
        "976,724 974,724 974,726 976,726",
        "1306,670 1302,664 1298,662 1298,664 1300,670 1298,670 1296,678 1288,682 1272,682 1270,678 1264,678 1258,680 1262,678 1266,678 1270,686 1274,684 1284,690 1288,686 1288,688 1298,682 1304,674 1306,678"
    ]),
    evaEyeInk(rgba(130.0, 136.0, 148.0), rgba(121.0, 139.0, 149.0), [
        "906,706 904,706 890,722 888,728 890,734 894,726 906,710",
        "896,718 898,720 890,730 890,726",
        "1262,692 1258,694 1256,692 1254,696 1248,692 1254,696 1256,700 1256,696",
        "1338,648 1336,650 1340,654 1340,650"
    ]),
    evaEyeInk(rgba(175.0, 184.0, 203.0), rgba(137.0, 146.0, 169.0), [
        "944,742 942,744 942,748 944,742 946,744 948,748 946,750 948,748 948,744",
        "888,726 886,728 886,726 886,734",
        "984,706 982,712 976,714 964,712 976,714 982,712",
        "914,698 912,700 910,698 910,700 906,702 890,720 888,718 886,720 888,724 902,706 906,702 908,704 908,710 898,722 890,736 892,742 890,738 894,730 910,710 912,700 914,714",
        "1266,682 1262,680 1260,684 1258,688 1262,682 1266,684 1266,686 1258,692 1256,692 1258,694 1268,688",
        "1216,662 1214,662 1214,664 1210,668 1212,666 1212,668",
        "1214,662 1216,662 1216,664 1214,664",
        "1230,648 1218,660 1220,662 1220,666 1216,674 1222,662 1222,656",
        "1330,638 1338,660 1342,658 1344,654 1346,654 1344,664 1346,652 1342,646 1338,646",
        "1336,646 1340,648 1342,654 1340,656 1336,652"
    ]),
    evaEyeInk(rgba(184.0, 132.0, 123.0), rgba(211.0, 132.0, 117.0), [
        "924,778 930,784 936,780 936,778 932,776 934,778 932,782 930,782 926,778 928,776",
        "990,688 1002,698 1004,704 1008,702 1016,712 1020,716 1024,714 1016,712 1010,704 1012,704 1020,708 1018,704 1006,698 1004,698",
        "972,678 988,688 986,684 992,684 986,682 986,684 982,684 980,682 984,680 978,678",
        "1198,672 1200,676 1204,676 1200,676",
        "918,664 924,664 924,668 922,668 932,664 940,666 938,666 940,664 946,664 948,666 942,668 948,668 946,664 940,664 934,662 932,662 930,664",
        "1254,604 1236,612 1216,626 1244,608"
    ]),
    evaEyeInk(rgba(0.0, 14.0, 77.0), rgba(0.0, 0.0, 59.0), [
        "952,726 958,730 966,730 968,726 964,730 960,730",
        "928,694 924,702 924,716 926,726 932,736 924,716 924,702",
        "1268,642 1268,658 1270,670 1280,676 1286,672 1292,660 1280,670 1274,664 1270,664 1268,660",
        "1266,626 1256,630 1246,642 1244,654 1244,664 1246,676 1250,678 1246,672 1244,660 1246,646 1254,634 1264,628 1268,628"
    ]),
    evaEyeInk(rgba(20.0, 41.0, 68.0), rgba(0.0, 12.0, 44.0), [
        "1262,694 1258,698 1258,700 1258,698 1264,694 1266,696 1264,698 1268,704 1266,700 1266,694",
        "1240,636 1242,638 1242,640 1242,636"
    ]),
    evaEyeInk(rgba(250.0, 252.0, 252.0), rgba(253.0, 255.0, 255.0), [
        "924,772 938,774 932,770",
        "894,742 894,746 906,760 908,760 910,756 914,756 918,760 924,758 924,760 932,768 936,768 940,764 944,768 942,770 942,772 946,774 948,778 956,778 958,774 974,774 994,764 998,756 1002,752 1002,726 1006,724 1002,722 996,714 998,718 998,748 994,750 994,754 980,770 972,772 954,770 954,766 950,766 946,762 942,762 942,752 946,748 946,744 944,744 940,754 934,754 918,732 918,726 914,722 912,712 910,716 910,722 908,718 906,718 904,722 906,728 904,730 900,726 898,728 904,732 906,728 908,730 908,736 910,736 908,738 902,736 898,736 898,738 902,742 902,746 904,746 910,752 910,754 906,756 904,752 900,750 900,748 896,746 896,742",
        "950,770 952,770 956,774 952,774",
        "914,694 910,694 912,696",
        "960,690 962,696 964,710 982,710 982,704 978,698 974,698 972,694 966,694 964,690",
        "964,698 968,696 970,698 970,700 978,702 980,706 978,708 972,706 966,708",
        "1264,684 1258,688 1258,692 1264,686",
        "1342,664 1338,670 1334,666 1332,654 1330,652 1328,646 1324,644 1324,636 1320,634 1322,638 1322,672 1318,678 1318,686 1314,690 1314,694 1310,700 1294,714 1288,714 1282,718 1274,718 1260,710 1254,704 1254,698 1250,698 1246,694 1238,682 1238,678 1234,672 1232,658 1234,646 1226,654 1228,658 1218,676 1216,694 1220,700 1222,702 1226,706 1236,712 1242,714 1246,714 1248,720 1260,718 1266,722 1274,722 1286,718 1294,718 1298,714 1304,714 1306,720 1318,706 1322,706 1324,702 1330,702 1330,692 1338,682 1338,678 1342,674",
        "1248,700 1252,702 1250,706 1248,704",
        "1232,680 1234,680 1236,682 1234,684",
        "1218,632 1216,632 1208,640 1204,646 1200,650 1202,652 1206,650 1206,646",
        "1354,630 1356,634 1360,634",
        "1286,626 1282,630 1282,640 1286,642 1288,646 1292,646 1294,650 1300,650 1306,650 1306,648 1310,646 1310,634 1304,630 1302,630 1298,626",
        "1302,636 1306,642 1302,646 1300,646 1298,644 1302,642 1300,640",
        "1284,634 1290,632 1298,640 1290,642 1290,636 1288,638",
        "1336,616 1340,618 1338,616",
        "1276,604 1274,602 1258,606 1270,606"
    ]),
    evaEyeInk(rgba(59.0, 34.0, 32.0), rgba(77.0, 30.0, 22.0), [
        "896,754 894,756 898,758",
        "958,664 962,666 960,668 968,670 974,674 978,674 982,678 986,678 992,682 986,676 982,676 978,672 974,672 970,668 966,668 964,666",
        "1314,612 1314,610 1312,608 1312,610 1310,612 1304,610 1306,612"
    ]),
    evaEyeInk(rgba(28.0, 60.0, 150.0), rgba(50.0, 82.0, 169.0), [
        "946,690 934,694 926,708 928,718 930,702 932,702 934,704 940,704 944,696 946,702 942,704 942,708 946,722",
        "1264,634 1252,642 1248,650 1248,654 1250,650 1254,646 1254,642 1260,638 1264,642 1262,658 1268,670 1266,634"
    ]),
    evaEyeInk(rgba(191.0, 195.0, 212.0), rgba(153.0, 157.0, 200.0), [
        "982,710 976,714 966,712 976,714",
        "910,694 908,696 908,700 898,708 896,708 896,712 890,714 890,720 886,724 886,728 888,722 906,700 908,700 910,696 912,698 912,708 896,728 892,738 892,742 894,732 896,730 896,726 906,714 912,710 914,712 914,696 912,698 910,696",
        "1264,682 1258,690 1262,682 1266,684 1266,686 1258,692 1258,694 1266,688",
        "1228,650 1224,656 1224,662 1216,676 1226,658 1224,656",
        "1324,636 1330,640 1326,642 1330,644 1334,652 1338,664 1342,660 1344,666 1344,654 1344,656 1338,660 1332,646 1332,644 1330,638"
    ]),
    evaEyeInk(rgba(142.0, 196.0, 238.0), rgba(161.0, 223.0, 255.0), [
        "944,742 942,746 944,742 946,742 948,744 948,750 948,744",
        "1264,680 1258,688 1262,682 1266,684 1266,688 1260,692 1268,688 1266,682"
    ]),
    evaEyeInk(rgba(249.0, 229.0, 222.0), rgba(255.0, 255.0, 238.0), [
        "996,764 994,766 992,766 996,768",
        "908,760 920,774 948,776 946,774 926,774 924,772 930,770 920,762 916,762 910,756",
        "1000,754 998,760 1000,758",
        "1002,720 1006,724 1006,726 1002,726 1002,752 1004,726 1006,726 1006,728 1008,724",
        "1256,720 1252,720 1252,726 1252,722",
        "1236,714 1238,716 1242,716 1246,720 1248,720 1246,714 1242,716",
        "1006,706 1006,708 1012,712 1008,706",
        "1338,680 1332,692 1330,702 1324,704 1326,702 1330,702 1332,704 1332,694 1340,686",
        "892,680 890,680 882,688 880,694",
        "1218,672 1210,696 1218,704 1222,704 1224,706 1226,712 1234,712 1228,710 1228,708 1218,700 1216,694 1214,684",
        "1234,616 1220,626 1204,644 1216,632 1218,630 1218,634 1214,638",
        "1222,626 1222,628 1220,630 1218,628",
        "1226,624 1224,626 1222,626",
        "1272,602 1256,604 1254,606 1258,606 1256,606"
    ]),
    evaEyeInk(rgba(56.0, 0.0, 0.0), rgba(73.0, 0.0, 0.0), [
        "958,664 962,666 960,668 968,670 974,674 978,674 982,678 986,678 992,682 986,676 982,676 978,672 974,672 970,668 966,668 964,666"
    ]),
    evaEyeInk(rgba(72.0, 113.0, 173.0), rgba(45.0, 79.0, 150.0), [
        "936,736 940,742 940,738",
        "980,722 974,722 970,728 974,722",
        "986,720 984,722 986,726 986,748 982,754 974,762 986,750 988,738",
        "986,714 974,716 986,716",
        "1304,662 1296,660 1294,664 1300,660 1306,668 1306,682 1302,692 1290,702 1284,704 1270,704 1268,702 1270,704 1284,704 1294,700 1300,694 1306,684 1308,674"
    ]),
    evaEyeInk(rgba(22.0, 54.0, 100.0), rgba(38.0, 69.0, 125.0), [
        "980,718 974,718 974,720 970,724 974,720",
        "988,716 990,732 988,748 990,736 990,728",
        "1304,690 1298,698 1290,704 1296,700",
        "938,688 946,686 948,690 948,686 946,686",
        "1252,680 1252,682 1256,686",
        "1302,656 1308,668 1308,684 1308,666",
        "1296,654 1294,660 1296,656"
    ]),
    evaEyeInk(rgba(44.0, 130.0, 215.0), rgba(77.0, 155.0, 247.0), [
        "966,734 966,742 970,746 974,746 976,750 982,744 982,740 978,746 972,742 974,738 974,732 970,734",
        "938,732 940,736 940,734",
        "946,728 948,734 948,728",
        "978,724 976,728 974,728 978,728",
        "1258,678 1270,678 1272,682 1272,680 1266,676",
        "1298,664 1294,672 1286,682 1296,678 1298,670 1300,668"
    ]),
    evaEyeInk(rgba(69.0, 90.0, 114.0), rgba(67.0, 91.0, 116.0), [
        "1266,692 1262,692 1256,698 1256,700 1256,698 1262,692 1266,694 1268,700"
    ]),
    evaEyeInk(rgba(3.0, 40.0, 113.0), rgba(0.0, 73.0, 151.0), [
        "1268,668 1274,676 1282,678 1290,668 1292,660 1286,672 1280,676 1270,670 1268,658",
        "1266,628 1254,634 1248,646 1246,660 1250,680 1246,660 1248,648 1254,636 1264,630 1268,632 1268,648 1268,632"
    ]),
    evaEyeInk(rgba(183.0, 214.0, 239.0), rgba(188.0, 228.0, 255.0), [
        "1264,682 1258,688 1262,682 1266,684 1266,686 1258,694 1266,688"
    ]),
    evaEyeInk(rgba(93.0, 165.0, 214.0), rgba(115.0, 190.0, 233.0), [
        "954,748 956,756 962,758 956,754 956,750",
        "942,740 942,742 946,740 950,744 948,750 950,746 950,742 948,740",
        "1290,696 1290,698 1294,696",
        "1264,680 1268,686 1268,692 1270,700 1272,702 1282,702 1274,698 1272,690 1268,682"
    ]),
    evaEyeInk(rgba(6.0, 9.0, 47.0), rgba(39.0, 47.0, 85.0), [
        "990,718 992,724 992,740 990,746 992,740 992,722",
        "950,722 954,722 956,726 964,726 972,718 964,726 958,726 954,718 952,722 950,720",
        "946,684 944,684 936,686",
        "1242,650 1242,668 1244,670 1242,666",
        "1272,662 1274,660 1278,666 1282,666 1294,656 1280,664 1274,658 1274,648 1274,656 1272,658 1270,656",
        "1272,626 1268,624 1258,626 1248,634 1248,638 1244,638 1242,642 1246,642 1254,630 1260,626 1266,624 1272,632 1270,638 1270,648 1272,644 1274,646"
    ]),
    evaEyeInk(rgba(129.0, 151.0, 174.0), rgba(91.0, 113.0, 136.0), [
        "1262,692 1258,694 1256,692 1254,696 1250,694 1254,696 1256,700 1256,696"
    ]),
    evaEyeInk(rgba(196.0, 252.0, 255.0), rgba(158.0, 240.0, 244.0), [
        "944,744 942,748 944,746 946,748 946,744",
        "1264,684 1258,688 1258,692 1264,686"
    ]),
    evaEyeInk(rgba(229.0, 235.0, 243.0), rgba(255.0, 255.0, 255.0), [
        "950,770 950,772 954,772",
        "898,728 898,732 896,734 902,736 902,732",
        "898,726 900,726 904,728 906,730 906,724 904,726 902,724 904,720",
        "912,712 914,712 912,712 908,716 910,718 910,722 910,716",
        "970,710 974,712 982,710",
        "966,702 966,706 980,706 978,708 974,702 968,706",
        "1250,702 1248,702 1248,704",
        "1328,644 1330,648 1330,652 1334,654 1334,664 1334,652",
        "1286,634 1286,636 1292,636 1292,642 1292,636 1290,632"
    ]),
    evaEyeInk(rgba(2.0, 8.0, 43.0), rgba(0.0, 0.0, 5.0), [
        "958,762 960,766 964,764",
        "980,760 976,764 980,764",
        "994,724 992,740 990,746 994,740",
        "990,716 990,718 992,720",
        "922,710 922,716 918,716 922,720 924,720 922,718",
        "1274,708 1280,710 1286,708 1282,710",
        "956,704 952,708 952,716 950,714 952,720 954,718 958,726 964,726 966,722 968,722 960,724 956,720 954,712 954,708 956,706",
        "944,684 938,684 930,686 922,698 922,706 922,698 926,692 932,686",
        "1238,666 1242,672 1244,672",
        "1244,648 1240,648 1238,652",
        "1274,632 1274,646 1274,648 1272,646 1270,656 1272,658 1274,648 1276,660 1282,662 1290,658 1280,660 1278,658 1276,648 1274,646 1274,638 1276,636 1278,638 1278,634 1276,636",
        "1274,626 1270,624 1258,624 1244,636 1248,638 1248,634 1258,626 1268,624 1272,626 1274,628"
    ]),
    evaEyeInk(rgba(29.0, 90.0, 184.0), rgba(43.0, 103.0, 198.0), [
        "930,714 930,722 932,720 938,728 948,724 944,720 942,712 940,714 940,718 938,720 934,718",
        "1250,654 1250,666 1252,674 1254,670 1260,672 1262,668 1264,672 1268,674 1264,668 1260,662 1254,662"
    ]),
    evaEyeInk(rgba(36.0, 110.0, 198.0), rgba(61.0, 148.0, 236.0), [
        "978,728 972,730 970,734 972,732 976,734 976,738 974,742 978,744 982,736 982,732",
        "932,722 938,734 938,730 944,734 948,734 944,728 948,726 946,724 938,728",
        "1268,674 1264,674 1262,670 1260,674 1256,674 1256,672 1252,674 1256,678 1264,674",
        "1294,668 1292,670 1286,680"
    ]),
    evaEyeInk(rgba(0.0, 34.0, 131.0), rgba(0.0, 11.0, 113.0), [
        "946,702 944,708 946,718",
        "1266,638 1264,644 1264,658 1268,670"
    ]),
    evaEyeInk(rgba(45.0, 121.0, 186.0), rgba(11.0, 87.0, 148.0), [
        "984,744 980,748 972,756 964,754 962,748 960,748 962,754 966,756 974,756 978,754 978,756 978,754 984,748",
        "938,736 940,740 942,738 948,738 952,744 958,746 958,738 952,736 948,736 948,738 940,736",
        "950,730 950,732 960,734",
        "976,724 974,724 974,726",
        "1266,678 1272,686 1274,684 1280,684 1282,686 1282,684 1274,682 1270,682",
        "1298,662 1298,664 1300,662 1306,670 1306,678 1306,670 1302,664"
    ]),
    evaEyeInk(rgba(97.0, 152.0, 201.0), rgba(59.0, 114.0, 163.0), [
        "966,760 966,762 972,762 970,760",
        "954,754 956,758 964,758 962,756 962,758 958,758",
        "1302,686 1300,684 1302,688 1300,690 1300,686 1298,692 1294,694 1290,694 1294,696 1292,698 1290,698 1288,696 1284,700 1278,700 1274,694 1274,698 1282,700 1282,702 1272,702 1286,702 1294,698 1302,690",
        "1298,692 1298,694 1296,696 1294,694"
    ]),
]
