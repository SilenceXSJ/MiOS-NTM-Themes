// Generated Kit functions. Edit the scene source, then rebuild.
const mod=(v,d)=>v-d*Math.floor(v/d), divide=(v,d)=>Math.abs(d)<1e-4?0:v/d;
const layout={"normal":[0,0,0],"drive":[0,548,307],"art":[0,-63,-302],"power":[0,-619,0]};
const engine = (function engine(S,R,V) {
  const E={init:S.var('init'),last:S.var('last'),target:S.var('target'),stage:S.var('stage'),base:S.var('base'),direction:S.var('direction'),run:S.var('run'),secs:S.var('secs'),demand:S.var('demand'),regen:S.var('regen'),returnMix:S.var('returnMix'),burst:S.var('burst'),menu:S.var('menu'),cursor:S.var('cursor'),start:S.var('start'),pos:S.var('pos'),move:S.var('move'),turn:S.var('turn'),flash:S.var('flash'),left:S.var('left'),right:S.var('right'),hazard:S.var('hazard'),plug:S.var('plug'),reverse:S.var('reverse'),ready:S.var('ready'),launch:S.var('launch'),face:S.var('face'),gearLabel:S.var('gearLabel'),shift:S.var('shift'),speedFrac:S.var('speedFrac'),source:S.var('source'),paint:S.var('paint')};
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  // telemetry
  E.reverse=(R.IND_REVERSE??0); S.set('reverse',E.reverse); S._calls++;
  E.target=3; S.set('target',E.target); S._calls++;
  if (R.READY > 0.5) {
    if (R.GEAR_ID >= 1) {
      if (R.GEAR_ID <= 6) {
        E.target=R.GEAR_ID; S.set('target',E.target); S._calls++;
      }
    }
  }
  if (Math.abs(E.init - 0) < .01) {
    E.last=E.target; S.set('last',E.last); S._calls++;
    E.source=E.target; S.set('source',E.source); S._calls++;
    E.stage=E.target; S.set('stage',E.stage); S._calls++;
    E.direction=1; S.set('direction',E.direction); S._calls++;
    E.shift=1; S.set('shift',E.shift); S._calls++;
    E.cursor=R.DOCK_CURSOR; S.set('cursor',E.cursor); S._calls++;
    E.pos=R.DOCK_CURSOR; S.set('pos',E.pos); S._calls++;
    E.start=R.DOCK_CURSOR; S.set('start',E.start); S._calls++;
    E.move=1; S.set('move',E.move); S._calls++;
    E.menu=(1 - R.READY); S.set('menu',E.menu); S._calls++;
    E.plug=R.CHARGING; S.set('plug',E.plug); S._calls++;
    E.ready=R.READY; S.set('ready',E.ready); S._calls++;
    E.launch=1; S.set('launch',E.launch); S._calls++;
  }
  // edge
  if (Math.abs(E.last - E.target) >= .01) {
    E.direction=1; S.set('direction',E.direction); S._calls++;
    if (E.target < E.last) {
      E.direction=-1; S.set('direction',E.direction); S._calls++;
    }
    E.source=E.last; S.set('source',E.source); S._calls++;
    E.last=E.target; S.set('last',E.last); S._calls++;
    E.stage=E.source; S.set('stage',E.stage); S._calls++;
    E.shift=0; S.set('shift',E.shift); S._calls++;
  }
  if (Math.abs(E.ready - R.READY) >= .01) {
    E.ready=R.READY; S.set('ready',E.ready); S._calls++;
    E.launch=0; S.set('launch',E.launch); S._calls++;
    E.shift=1; S.set('shift',E.shift); S._calls++;
  }
  E.launch=Math.min(1.0,Math.max((E.launch + (Math.min(0.1,Math.max(R.DT,0)) * 1.1627907)),0.0)); S.set('launch',E.launch); S._calls++;
  E.shift=Math.min(1.0,Math.max((E.shift + (Math.min(0.1,Math.max(R.DT,0)) * 0.8474576)),0.0)); S.set('shift',E.shift); S._calls++;
  r0=E.shift;
  E.paint=0; S.set('paint',E.paint); S._calls++;
  if (r0 < 1) {
    if (Math.abs(E.target - 1) < .01) {
      if (r0 >= 0.4) {
        if (Math.abs(E.stage - 1) >= .01) {
          E.stage=1; S.set('stage',E.stage); S._calls++;
          E.face=0; S.set('face',E.face); S._calls++;
        }
      }
    }
    if (Math.abs(E.target - 2) < .01) {
      if (r0 >= 0.412) {
        if (Math.abs(E.stage - 2) >= .01) {
          E.stage=2; S.set('stage',E.stage); S._calls++;
          E.face=0; S.set('face',E.face); S._calls++;
        }
      }
      if (r0 > 0.23) {
        if (r0 < 0.6) {
          E.paint=1; S.set('paint',E.paint); S._calls++;
        }
      }
    }
    if (Math.abs(E.target - 3) < .01) {
      if (r0 >= 0.428) {
        if (Math.abs(E.stage - 3) >= .01) {
          E.stage=3; S.set('stage',E.stage); S._calls++;
          E.face=0; S.set('face',E.face); S._calls++;
        }
      }
      if (r0 > 0.035) {
        if (r0 < 0.75) {
          E.paint=1; S.set('paint',E.paint); S._calls++;
        }
      }
    }
    if (Math.abs(E.target - 4) < .01) {
      if (r0 >= 0.215) {
        if (Math.abs(E.stage - 4) >= .01) {
          E.stage=4; S.set('stage',E.stage); S._calls++;
          E.face=0; S.set('face',E.face); S._calls++;
        }
      }
      if (r0 > 0.001) {
        if (r0 < 0.46) {
          E.paint=1; S.set('paint',E.paint); S._calls++;
        }
      }
    }
    if (Math.abs(E.target - 5) < .01) {
      if (r0 >= 0.055) {
        if (Math.abs(E.stage - 5) >= .01) {
          E.stage=5; S.set('stage',E.stage); S._calls++;
          E.face=0; S.set('face',E.face); S._calls++;
        }
      }
      if (r0 > 0.001) {
        if (r0 < 0.21) {
          E.paint=1; S.set('paint',E.paint); S._calls++;
        }
      }
    }
    if (Math.abs(E.target - 6) < .01) {
      if (r0 > 0.2) {
        if (Math.abs(E.stage - 6) >= .01) {
          E.stage=6; S.set('stage',E.stage); S._calls++;
          E.face=0; S.set('face',E.face); S._calls++;
        }
      }
    }
  }
  if (r0 >= 1) {
    E.stage=E.target; S.set('stage',E.stage); S._calls++;
  }
  E.base=E.stage; S.set('base',E.base); S._calls++;
  if (Math.abs(E.paint - 1) < .01) {
    E.base=E.source; S.set('base',E.base); S._calls++;
  }
  // gear_label
  E.gearLabel=-1; S.set('gearLabel',E.gearLabel); S._calls++;
  if (R.GEAR_ID >= 1) {
    if (R.GEAR_ID <= 6) {
      E.gearLabel=R.GEAR_ID; S.set('gearLabel',E.gearLabel); S._calls++;
    }
  }
  if (Math.abs(R.GEAR_ID - 3) < .01) {
    if (Math.abs((R.EXT_199??0) - 1) < .01) {
      E.gearLabel=7; S.set('gearLabel',E.gearLabel); S._calls++;
    }
    if (Math.abs((R.EXT_199??0) - 6) < .01) {
      E.gearLabel=8; S.set('gearLabel',E.gearLabel); S._calls++;
    }
  }
  if (Math.abs(R.GEAR_ID - 4) < .01) {
    if (Math.abs((R.EXT_199??0) - 2) < .01) {
      E.gearLabel=9; S.set('gearLabel',E.gearLabel); S._calls++;
    }
    if (Math.abs((R.EXT_199??0) - 9) < .01) {
      E.gearLabel=9; S.set('gearLabel',E.gearLabel); S._calls++;
    }
  }
  if (R.READY < 0.5) {
    E.gearLabel=0; S.set('gearLabel',E.gearLabel); S._calls++;
    if (Math.abs(R.HILL_HOLD_TAG - 1) < .01) {
      E.gearLabel=10; S.set('gearLabel',E.gearLabel); S._calls++;
    }
    if (R.CHARGING > 0.5) {
      E.gearLabel=0; S.set('gearLabel',E.gearLabel); S._calls++;
    }
  }
  if (E.reverse > 0.5) {
    E.gearLabel=11; S.set('gearLabel',E.gearLabel); S._calls++;
  }
  // intensity
  E.demand=Math.min(1.0,Math.max(divide(R.POWER_W,Math.min(150000,Math.max(R.PEAK_PWR_W,1800))),0.0)); S.set('demand',E.demand); S._calls++;
  E.speedFrac=Math.min(1.0,Math.max((R.SPEED * 0.0125),0.0)); S.set('speedFrac',E.speedFrac); S._calls++;
  E.run=mod((E.run + (Math.min(0.1,Math.max(R.DT,0)) * (((E.speedFrac * 0.75) + 0.17) + (E.demand * 0.35)))),1.0); S.set('run',E.run); S._calls++;
  E.secs=mod((E.secs + Math.min(0.1,Math.max(R.DT,0))),86400.0); S.set('secs',E.secs); S._calls++;
  E.face=mod((E.face + Math.min(0.1,Math.max(R.DT,0))),5.0); S.set('face',E.face); S._calls++;
  if (Math.abs(E.stage - 5) < .01) {
    if (E.shift < 0.82) {
      E.face=0; S.set('face',E.face); S._calls++;
    }
  }
  if (R.POWER_W < -60) {
    E.regen=1; S.set('regen',E.regen); S._calls++;
  }
  if (R.POWER_W > -30) {
    E.regen=0; S.set('regen',E.regen); S._calls++;
  }
  r0=(((Math.min(1.0,Math.max(R.NITRO_ACT,0.0)) * R.READY) * (1 - E.reverse)) * (1 - R.CHARGING));
  r1=(1 - R.READY);
  if (R.MENU_POP_T > 0.001) {
    r1=1;
  }
  E.returnMix=Math.min(1.0,Math.max((E.returnMix + (Math.min(0.1,Math.max(R.DT,0)) * ((E.regen * 13.2478632) + -5.5555556))),0.0)); S.set('returnMix',E.returnMix); S._calls++;
  E.burst=Math.min(1.0,Math.max((E.burst + (Math.min(0.1,Math.max(R.DT,0)) * ((r0 * 8.6666667) + -2.0))),0.0)); S.set('burst',E.burst); S._calls++;
  E.plug=Math.min(1.0,Math.max((E.plug + (Math.min(0.1,Math.max(R.DT,0)) * ((R.CHARGING * 8.9285714) + -4.7619048))),0.0)); S.set('plug',E.plug); S._calls++;
  E.menu=Math.min(1.0,Math.max((E.menu + (Math.min(0.1,Math.max(R.DT,0)) * ((r1 * 6.25) + -3.125))),0.0)); S.set('menu',E.menu); S._calls++;
  if (Math.abs(E.cursor - R.DOCK_CURSOR) >= .01) {
    E.cursor=R.DOCK_CURSOR; S.set('cursor',E.cursor); S._calls++;
    E.start=E.pos; S.set('start',E.start); S._calls++;
    E.move=0; S.set('move',E.move); S._calls++;
  }
  E.move=Math.min(1.0,Math.max((E.move + (Math.min(0.1,Math.max(R.DT,0)) * 3.3333333)),0.0)); S.set('move',E.move); S._calls++;
  E.pos=(E.start + ((E.cursor - E.start) * NTM.eo4(E.move))); S.set('pos',E.pos); S._calls++;
  // indicators
  r2=((R.TURN_L + (R.TURN_R * 2)) + (R.HAZARD * 4));
  E.flash=mod((E.flash + Math.min(0.1,Math.max(R.DT,0))),0.84); S.set('flash',E.flash); S._calls++;
  if (Math.abs(E.turn - r2) >= .01) {
    E.turn=r2; S.set('turn',E.turn); S._calls++;
    E.flash=0; S.set('flash',E.flash); S._calls++;
    if (R.TURN_L > 0.5) {
      if (R.HAZARD < 0.5) {
        E.left=1; S.set('left',E.left); S._calls++;
      }
    }
    if (R.TURN_R > 0.5) {
      if (R.HAZARD < 0.5) {
        E.right=1; S.set('right',E.right); S._calls++;
      }
    }
    if (R.HAZARD > 0.5) {
      E.hazard=1; S.set('hazard',E.hazard); S._calls++;
    }
  }
  E.left=Math.min(1.0,Math.max((E.left + (Math.min(0.1,Math.max(R.DT,0)) * (((R.TURN_L * (1 - R.HAZARD)) * 12.1794872) + -3.8461538))),0.0)); S.set('left',E.left); S._calls++;
  E.right=Math.min(1.0,Math.max((E.right + (Math.min(0.1,Math.max(R.DT,0)) * (((R.TURN_R * (1 - R.HAZARD)) * 12.1794872) + -3.8461538))),0.0)); S.set('right',E.right); S._calls++;
  E.hazard=Math.min(1.0,Math.max((E.hazard + (Math.min(0.1,Math.max(R.DT,0)) * ((R.HAZARD * 12.1794872) + -3.8461538))),0.0)); S.set('hazard',E.hazard); S._calls++;
  E.init=1; S.set('init',E.init); S._calls++;
  return E;
});
const boot = (function boot(K,R,V) {
  const E={face:0,demand:0,speedFrac:0,stage:3,shift:1,gearLabel:0,plug:0};
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r0=R.BOOT_TIME;
  r1=(R.BOOT_TIME * 0.22);
  r2=0;
  r3=0;
  r4=0;
  r5=1;
  if (R.BOOT_TIME < 1.86) {
    K.rect(0,0,854,480,"BG",1);
    K.rect(12,43,1,372,"LINE",0.16);
    K.rect(71,43,1,372,"LINE",0.16);
    K.rect(130,43,1,372,"LINE",0.16);
    K.rect(189,43,1,372,"LINE",0.16);
    K.rect(248,43,1,372,"LINE",0.16);
    K.rect(307,43,1,372,"LINE",0.16);
    K.rect(366,43,1,372,"LINE",0.16);
    K.rect(425,43,1,372,"LINE",0.16);
    K.rect(484,43,1,372,"LINE",0.16);
    K.rect(543,43,1,372,"LINE",0.16);
    K.rect(602,43,1,372,"LINE",0.16);
    K.rect(661,43,1,372,"LINE",0.16);
    K.rect(720,43,1,372,"LINE",0.16);
    K.rect(779,43,1,372,"LINE",0.16);
    K.rect(838,43,1,372,"LINE",0.16);
    K.rect(12,57,830,1,"LINE",0.14);
    K.rect(12,100,830,1,"LINE",0.14);
    K.rect(12,143,830,1,"LINE",0.14);
    K.rect(12,186,830,1,"LINE",0.14);
    K.rect(12,229,830,1,"LINE",0.14);
    K.rect(12,272,830,1,"LINE",0.14);
    K.rect(12,315,830,1,"LINE",0.14);
    K.rect(12,358,830,1,"LINE",0.14);
    K.rect(12,401,830,1,"LINE",0.14);
    K.glow(427,237,200,"ACCENT",(NTM.smooth((R.BOOT_TIME * 1.8867925)) * 0.28));
    K.line((427 - (NTM.smooth((R.BOOT_TIME * 1.8867925)) * 379)),242,((NTM.smooth((R.BOOT_TIME * 1.8867925)) * 379) + 427),242,"ACCENT",3,(1 - NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758))));
    K.arc(427,242,138,-90,((NTM.smooth((R.BOOT_TIME * 1.8867925)) * 359.5) + -90),"ACCENT",2,NTM.smooth((R.BOOT_TIME * 1.8867925)));
    K.arc(427,242,154,-90,((NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758)) * 359.5) + -90),"ACCENT_2",6,NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758)));
    K.xform(dx + 0,((1 - NTM.smooth((R.BOOT_TIME * 1.8867925))) * 18),NTM.smooth((R.BOOT_TIME * 1.8867925)));
    K.text("F4",427,209,"EVA","INK",1);
    K.text("F1",427,269,"NERV   /   SYNCHRONIZATION","ACCENT",1);
    K.fmt("F2",427,313,2,(NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758)) * 100),"ACCENT_2",1);
    K.xform(dx + 0,0,1);
    K.rect(95,((NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758)) * 268) + 102),664,2,"ACCENT_2",((NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758)) * (1 - NTM.smooth(((R.BOOT_TIME + -0.38) * 0.7575758)))) * 4));
    if (R.SPEED > 0.1) {
      K.fmt("F3",30,420,14,R.SPEED,"INK",0);
    }
  }
  if (R.BOOT_TIME >= 1.86) {
    const drawSection = (function drawSection() {
      r0=0;
      r1=0;
      // backplate_3
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(465.5,233.992,470,"back3",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.72));
        K.hexGrid(0,"ACCENT","ACCENT",r0,0.31,0);
        if (Math.abs(E.paint - 0) < .01) {
        }
      }
      K.clipRect(0,0,854,5);
      K.xform(dx + mod(((r0 * 22.1556604) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p0",-23.1273585,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",194.4009434,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",411.9292453,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",629.4575472,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",846.9858491,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,475,854,5);
      K.xform(dx + mod((((r0 * 22.1556604) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p0",-23.1273585,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",194.4009434,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",411.9292453,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",629.4575472,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",846.9858491,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      dx=layout.art[V]; K.xform(dx,0,1);
      r4=mod((r0 * 0.5),6.2831853);
      r5=mod((r0 * 1.65),6.2831853);
      for (let i0=0; i0<18; ++i0) {
        K.poly("p1",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r5 - (i0 * 0.048)),mode:0,lw:1,alpha:((1 - (i0 * 0.0555556)) * 0.14)});
      }
      K.poly("p2",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:r5,mode:2,lw:1.6,alpha:0.59});
      K.arc(465.5,233.992,196,(0 - (r4 * 37.2422567)),((0 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(0 - (r4 * 37.2422567)),((0 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      K.arc(465.5,233.992,196,(90 - (r4 * 37.2422567)),((90 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(90 - (r4 * 37.2422567)),((90 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      K.arc(465.5,233.992,196,(180 - (r4 * 37.2422567)),((180 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(180 - (r4 * 37.2422567)),((180 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      K.arc(465.5,233.992,196,(270 - (r4 * 37.2422567)),((270 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(270 - (r4 * 37.2422567)),((270 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      for (let i0=0; i0<12; ++i0) {
        K.poly("p3",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:(r4 + (i0 * 0.5235988)),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.0872665),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.1745329),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.2617994),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.3490659),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.4363323),mode:2,lw:1.6,alpha:0.64});
      }
      K.poly("p5",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:11.5,alpha:0.3});
      K.poly("p5",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:3.8,alpha:0.98});
      K.poly("p5",465.5,233.992,"white3",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:2.7,alpha:0.35});
      K.poly("p5",465.5,233.992,"white3",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:1.4,alpha:0.92});
      K.poly("p6",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r4 * -0.73),mode:1,lw:6,alpha:0.22});
      K.poly("p6",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r4 * -0.73),mode:1,lw:3,alpha:0.52});
      K.poly("p6",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r4 * -0.73),mode:1,lw:1.4,alpha:0.86});
      K.xform(dx + 0,0,0.15);
      K.text("F5",332.5660377,123.992,"弐","ACCENT",1);
      K.text("F5",332.5660377,204.992,"号","ACCENT",1);
      K.text("F5",332.5660377,285.992,"機","ACCENT",1);
      K.xform(dx + 0,0,0.12);
      K.text("F7",595.4127358,267.992,"02","ACCENT_2",1);
      K.xform(dx + 0,0,1);
      K.clipRect(289,44,354,374.0);
      // portrait_3
      K.glow(465.5,230.08,172.64,"ACCENT",0.24);
      K.xform(dx + 0,0,1);
      K.sprite("mask08",302,84,"rgb_000000");
      K.sprite("mask09",302,84,"rgb_ff0000");
      K.sprite("mask10",302,84,"rgb_ffff00");
      K.clipRect(314,168,214,248);
      K.sprite("mask11",314,168,"rgb_0000ff");
      K.unclipRect();
      K.sprite("mask12",304,84,"rgb_ff00ff");
      K.clipRect(426,239,81,42);
      K.sprite("mask13",426,239,"rgb_00ff00");
      K.unclipRect();
      K.clipRect(315,171,213,242);
      K.sprite("mask11",101,171,"rgb_00ffff");
      K.unclipRect();
      K.sprite("mask14",302,84,"rgb_ffffff");
      K.clipRect(331,221,220,187);
      K.sprite("mask15",331,221,"rgb_de201b");
      K.unclipRect();
      K.clipRect(305,214,237,202);
      K.sprite("mask15",305,27,"rgb_711418");
      K.unclipRect();
      K.clipRect(424,162,77,69);
      K.sprite("mask16",424,162,"rgb_fcd7c5");
      K.unclipRect();
      K.clipRect(316,245,212,169);
      K.sprite("mask17",316,245,"rgb_1e202c");
      K.unclipRect();
      K.clipRect(403,95,166,144);
      K.sprite("mask16",326,95,"rgb_c85d24");
      K.unclipRect();
      K.clipRect(408,285,101,38);
      K.sprite("mask18",408,285,"rgb_f64818");
      K.unclipRect();
      K.clipRect(315,234,210,177);
      K.sprite("mask17",315,65,"rgb_050712");
      K.unclipRect();
      K.clipRect(428,248,77,31);
      K.sprite("mask13",428,206,"rgb_329c4e");
      K.unclipRect();
      K.clipRect(405,297,103,36);
      K.sprite("mask18",405,259,"rgb_b53112");
      K.unclipRect();
      if (r2 > 0.001) {
        K.glow(468.5608108,261.2162162,37.0135135,"REGEN",(r2 * 0.8));
        K.glow(387.8040541,237.6621622,29.722973,"EMBER",(r2 * 0.8));
        K.glow(543.1486486,247.1959459,25.7972973,"EMBER",(r2 * 0.8));
      }
      K.xform(dx + 0,0,1);
      K.linearGrad(295,396,343,22,"GLASS","BG",{dir:'v',alpha:0.94});
      K.unclipRect();
      dx=layout.normal[V]; K.xform(dx,0,1);
      dx=layout.drive[V]; K.xform(dx,0,1);
      r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.6396) + (E.demand * 0.19)),0.0));
      for (let i0=0; i0<8; ++i0) {
        K.poly("p7",((i0 * 14.529102) + 24),54,"ACCENT_2",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=8; i0<15; ++i0) {
        K.poly("p7",((i0 * 14.529102) + 24),54,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=15; i0<18; ++i0) {
        K.poly("p7",((i0 * 14.529102) + 24),54,"risk3",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      K.diag(80,16,9,"ACCENT",(r0 * 24),{x0:24,x1:63});
      K.clipRect(72,79,95,19);
      K.sprite("plates",72,41,"ACCENT");
      K.unclipRect();
      K.text("F1",176,88,"// EVA-02","ACCENT_2",0);
      r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
      K.arc(187.1130113,207.812,158.9199111,134.5,225.5,"ACCENT",1.5,0.42);
      r5=Math.floor(((r1 * 24) + 0.5));
      for (let i0=0; i0<24; ++i0) {
        K.poly("p8",187.1130113,207.812,"ACCENT",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.18});
        if (R.POWER_W >= 0) {
          if (r5 > i0) {
            if (i0 >= 0) {
              if (i0 < 11) {
                K.poly("p8",187.1130113,207.812,"ACCENT_2",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
              }
            }
            if (i0 >= 11) {
              if (i0 < 19) {
                K.poly("p8",187.1130113,207.812,"ACCENT",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
              }
            }
            if (i0 >= 19) {
              if (i0 < 24) {
                K.poly("p8",187.1130113,207.812,"risk3",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
              }
            }
          }
        }
        if (R.POWER_W < 0) {
          if (r5 > (23 - i0)) {
            K.poly("p8",187.1130113,207.812,"REGEN",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
          }
        }
      }
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(149,192,85,"ACCENT",0.19);
        K.glow(219,192,78,"ACCENT",0.23);
      }
      K.xform(dx + 0,0,0.08);
      if (R.SPEED >= 9.5) {
        K.text("F6",183,192,"88","ACCENT",1);
      }
      K.xform(dx + 0,0,1);
      if (R.SPEED < 99.5) {
        K.fmt("F6",183,192,0,R.SPEED,"white3",1);
      }
      if (R.SPEED >= 99.5) {
        K.fmt("F7",183,192,0,R.SPEED,"white3",1);
      }
      r2=0;
      if (R.POWER_W < -9999.49) {
        r2=-15;
      }
      if (R.POWER_W > 99999.49) {
        r2=-15;
      }
      K.xform(dx + r2,0,1);
      K.text("F2",171,269,"km/h","white3",2);
      if (R.POWER_W >= -30) {
        K.poly("p9",183,269,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
        K.fmt("F2",195,269,0,R.POWER_W,"ACCENT",0);
      }
      if (R.POWER_W < -30) {
        K.arc(183,269,7,-60,246,"REGEN",2.2,1);
        K.line(180,262,177,266,"REGEN",2,1);
        K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
      }
      r5=1;
      if (Math.abs(R.POWER_W) > 9.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 9999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99999.49) {
        r5=(r5 + 1);
      }
      if (R.POWER_W < -0.49) {
        r5=(r5 + 0.69);
      }
      K.xform(dx + ((r5 * 14) + r2),0,1);
      if (R.POWER_W >= -30) {
        K.text("F2",196,269,"W","ACCENT",0);
      }
      if (R.POWER_W < -30) {
        K.text("F2",196,269,"W","REGEN",0);
      }
      K.xform(dx + 0,0,1);
      r5=r4;
      r2=(((E.speedFrac * 0.24) + 0.5) + (r1 * 0.26));
      for (let i0=0; i0<18; ++i0) {
        r0=((Math.sin(((E.secs * 6.5) + (i0 * 0.72))*1.0 + 0.0) * 0.5) + 0.5);
        r4=((((r0 * 0.76) + 0.24) * 36.652) * r2);
        if (r0 > 0.62) {
          K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"risk3",0.95);
        }
        if (r0 <= 0.62) {
          if (Math.abs(mod(i0,4) - 0) < .01) {
            K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT_2",0.95);
          }
          if (Math.abs(mod(i0,4) - 0) >= .01) {
            K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT",0.95);
          }
        }
      }
      r0=E.secs;
      K.line(29.6012513,362.274,284.8789313,362.274,"ACCENT",1.4,0.24);
      r2=5;
      r2=divide((r0 * 26),r2);
      r4=0.1790708;
      r2=divide(r2,r4);
      {
        const points = [{op:"M",x:29.6012513,y:362.024}];
        for (let i0=1; i0<41; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.024)});
        }
        K.path(points,"risk3",{lw:4.4,alpha:0.15});
        K.path(points,"risk3",{lw:3,alpha:0.245});
        K.path(points,"risk3",{lw:1.35,alpha:0.74});
      }
      {
        const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.1790708 + 1.5707963) * 12.1499136) + 362.024)}];
        for (let i0=41; i0<81; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.024)});
        }
        K.path(points,"risk3",{lw:4.4,alpha:0.15});
        K.path(points,"risk3",{lw:3,alpha:0.245});
        K.path(points,"risk3",{lw:1.35,alpha:0.74});
      }
      {
        const points = [{op:"M",x:29.6012513,y:362.524}];
        for (let i0=1; i0<41; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.524)});
        }
        K.path(points,"risk3",{lw:4.4,alpha:0.15});
        K.path(points,"risk3",{lw:3,alpha:0.245});
        K.path(points,"risk3",{lw:1.35,alpha:0.74});
      }
      {
        const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.1790708 + 1.5707963) * 12.1499136) + 362.524)}];
        for (let i0=41; i0<81; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.524)});
        }
        K.path(points,"risk3",{lw:4.4,alpha:0.15});
        K.path(points,"risk3",{lw:3,alpha:0.245});
        K.path(points,"risk3",{lw:1.35,alpha:0.74});
      }
      r2=(r0 * -6.5);
      r4=0.2356194;
      r2=divide(r2,r4);
      {
        const points = [{op:"M",x:29.6012513,y:362.024}];
        for (let i0=1; i0<41; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.024)});
        }
        K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
        K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
        K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
      }
      {
        const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.2356194 + 0.0) * 16.87488) + 362.024)}];
        for (let i0=41; i0<81; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.024)});
        }
        K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
        K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
        K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
      }
      {
        const points = [{op:"M",x:29.6012513,y:362.524}];
        for (let i0=1; i0<41; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.524)});
        }
        K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
        K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
        K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
      }
      {
        const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.2356194 + 0.0) * 16.87488) + 362.524)}];
        for (let i0=41; i0<81; ++i0) {
          points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.524)});
        }
        K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
        K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
        K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
      }
      K.text("F0",62,394,"SYNC","ACCENT",0);
      K.fmt("F0",102,394,3,(r5 * 100),"ACCENT",0);
      K.text("F0",153,394,"// PLUG ACTIVE","ACCENT",0);
      dx=layout.power[V]; K.xform(dx,0,1);
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(760,331,93,"ACCENT",0.19);
      }
      K.text("F1",830,288,"内部電源 // DRIVE","ACCENT",2);
      K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white3",2);
      if ((R.BAT_VOLT_V??0) > 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",744,374,9,R.RANGE_KM,"ACCENT",2);
        }
        K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"ACCENT_2",2);
        K.text("F2",830,374,"V","ACCENT_2",2);
      }
      if ((R.BAT_VOLT_V??0) <= 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",830,374,9,R.RANGE_KM,"ACCENT",2);
        }
      }
      r0=100;
      r1=Math.floor(divide(((Math.min(100,Math.max(R.BAT_PCT,0)) * 20) + 50),r0));
      for (let i0=0; i0<4; ++i0) {
        if (r1 > i0) {
          K.rect(((i0 * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"risk3",0.96);
        }
        if (r1 <= i0) {
          K.rect(((i0 * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
        }
      }
      for (let i0=0; i0<9; ++i0) {
        if (r1 > (i0 + 4)) {
          K.rect((((i0 + 4) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.96);
        }
        if (r1 <= (i0 + 4)) {
          K.rect((((i0 + 4) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
        }
      }
      for (let i0=0; i0<7; ++i0) {
        if (r1 > (i0 + 13)) {
          K.rect((((i0 + 13) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT_2",0.96);
        }
        if (r1 <= (i0 + 13)) {
          K.rect((((i0 + 13) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
        }
      }
      dx=layout.normal[V]; K.xform(dx,0,1);
      if (R.READY < 0.5) {
        if (Math.abs(R.HILL_HOLD_TAG - 1) < .01) {
          K.text("F2",24,26,"H","AMBER",0);
          K.text("F1",64,26,"坡驻","AMBER",0);
        }
        if (Math.abs(R.HILL_HOLD_TAG - 1) >= .01) {
          K.text("F2",24,26,"P","AMBER",0);
          K.text("F1",64,26,"驻车","INK_DIM",0);
        }
      }
      if (R.READY < 0.5) {
        K.xform(dx + 0,0,1);
        K.rect(0,418,854,62,"DEEP",1);
        K.rect(17,419,820,1,"LINE",1);
        K.rect(((R.DOCK_CURSOR * 137) + 18),426,131,45,"ACCENT",0.15);
        K.rect(((R.DOCK_CURSOR * 137) + 18),468,131,3,"ACCENT",1);
        K.text("F0",30,447,"00","ACCENT",0);
        K.text("F2",70,447,"讯息","INK",0);
        K.rect(151,438,1,18,"LINE",1);
        K.text("F0",167,447,"01","ACCENT",0);
        K.text("F2",207,447,"导航","INK",0);
        K.rect(288,438,1,18,"LINE",1);
        K.text("F0",304,447,"02","ACCENT",0);
        K.text("F2",344,447,"功率","INK",0);
        K.rect(425,438,1,18,"LINE",1);
        K.text("F0",441,447,"03","ACCENT",0);
        K.text("F2",481,447,"音乐","INK",0);
        K.rect(562,438,1,18,"LINE",1);
        K.text("F0",578,447,"04","ACCENT",0);
        K.text("F2",618,447,"行程","INK",0);
        K.rect(699,438,1,18,"LINE",1);
        K.text("F0",715,447,"05","ACCENT",0);
        K.text("F2",755,447,"设置","INK",0);
        K.xform(dx + 0,0,1);
      }
      if (R.BOOT_TIME < 2.32) {
        K.rect(0,0,854,480,"DEEP",(1 - NTM.smooth(((R.BOOT_TIME + -1.86) * 2.173913))));
      }
    });
    drawSection();
  }
  if (R.BOOT_TIME < 1.86) {
    K.rect(0,40,854,366,"DEEP",NTM.smooth(((R.BOOT_TIME + -1.64) * 4.5454545)));
  }
});
const cockpit = (function cockpit(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  // render
  r5=1;
  if (R.CARD_ANIM >= 0.999) {
    r5=0;
  }
  if ((R.NAVI_VIDEO_BG??0) > 0.5) {
    if (R.CARD_ANIM > 0.001) {
      if (Math.abs(R.CUR_DOCK_BTN - 1) < .01) {
        r5=0;
      }
    }
  }
  if (r5 > 0.5) {
    r0=E.secs;
    r1=E.run;
    r2=NTM.smooth(E.burst);
    r3=NTM.smooth(E.returnMix);
    if (Math.abs(E.base - 1) < .01) {
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(487.0,233.992,(((Math.min(1.0,Math.max(((E.shift + -0.83) * 5.8823529),0.0)) * 0.68) + 0.32) * 470),"back1",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.72));
        K.clipRect(0,25,854,392);
        K.poly("p10",0,0,"ROSE",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p11",0,0,"ROSE",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p12",0,0,"ROSE",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.arc(492,193,158,0,360,"ICE",1.25,0.18);
        K.arc(492,193,163,0,360,"ICE",1,0.08);
        for (let i0=0; i0<8; ++i0) {
          r4=(i0 * 0.7853982);
          K.poly("p13",492,193,"ICE",{sx:1,sy:1,ang:r4,mode:2,lw:1.35,alpha:0.23});
          K.poly("p14",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.1308997),mode:2,lw:1.25,alpha:0.13});
          K.poly("p14",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.2617994),mode:2,lw:1.25,alpha:0.13});
          K.poly("p14",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:2,lw:1.25,alpha:0.13});
          K.poly("p14",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.5235988),mode:2,lw:1.25,alpha:0.13});
          K.poly("p14",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.6544985),mode:2,lw:1.25,alpha:0.13});
        }
        K.arc(492,193,204,0,360,"ICE",1.25,0.115);
        for (let i0=0; i0<8; ++i0) {
          r4=(i0 * 0.7853982);
          K.poly("p15",492,193,"ICE",{sx:1,sy:1,ang:r4,mode:2,lw:1.35,alpha:0.23});
          K.poly("p16",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.1308997),mode:2,lw:1.25,alpha:0.13});
          K.poly("p16",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.2617994),mode:2,lw:1.25,alpha:0.13});
          K.poly("p16",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:2,lw:1.25,alpha:0.13});
          K.poly("p16",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.5235988),mode:2,lw:1.25,alpha:0.13});
          K.poly("p16",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.6544985),mode:2,lw:1.25,alpha:0.13});
        }
        K.arc(492,193,250,0,360,"ICE",1.25,0.115);
        for (let i0=0; i0<8; ++i0) {
          r4=(i0 * 0.7853982);
          K.poly("p17",492,193,"ICE",{sx:1,sy:1,ang:r4,mode:2,lw:1.35,alpha:0.23});
          K.poly("p18",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.1308997),mode:2,lw:1.25,alpha:0.13});
          K.poly("p18",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.2617994),mode:2,lw:1.25,alpha:0.13});
          K.poly("p18",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:2,lw:1.25,alpha:0.13});
          K.poly("p18",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.5235988),mode:2,lw:1.25,alpha:0.13});
          K.poly("p18",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.6544985),mode:2,lw:1.25,alpha:0.13});
        }
        K.arc(492,193,296,0,360,"ICE",1.25,0.18);
        K.arc(492,193,301,0,360,"ICE",1,0.08);
        for (let i0=0; i0<8; ++i0) {
          r4=(i0 * 0.7853982);
          K.poly("p19",492,193,"ICE",{sx:1,sy:1,ang:r4,mode:2,lw:1.35,alpha:0.23});
          K.poly("p20",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.1308997),mode:2,lw:1.25,alpha:0.13});
          K.poly("p20",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.2617994),mode:2,lw:1.25,alpha:0.13});
          K.poly("p20",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:2,lw:1.25,alpha:0.13});
          K.poly("p20",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.5235988),mode:2,lw:1.25,alpha:0.13});
          K.poly("p20",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.6544985),mode:2,lw:1.25,alpha:0.13});
        }
        K.arc(492,193,342,0,360,"ICE",1.25,0.115);
        for (let i0=0; i0<8; ++i0) {
          r4=(i0 * 0.7853982);
          K.poly("p21",492,193,"ICE",{sx:1,sy:1,ang:r4,mode:2,lw:1.35,alpha:0.23});
          K.poly("p22",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.1308997),mode:2,lw:1.25,alpha:0.13});
          K.poly("p22",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.2617994),mode:2,lw:1.25,alpha:0.13});
          K.poly("p22",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:2,lw:1.25,alpha:0.13});
          K.poly("p22",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.5235988),mode:2,lw:1.25,alpha:0.13});
          K.poly("p22",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.6544985),mode:2,lw:1.25,alpha:0.13});
        }
        K.arc(492,193,388,0,360,"ICE",1.25,0.115);
        for (let i0=0; i0<8; ++i0) {
          r4=(i0 * 0.7853982);
          K.poly("p23",492,193,"ICE",{sx:1,sy:1,ang:r4,mode:2,lw:1.35,alpha:0.23});
          K.poly("p24",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.1308997),mode:2,lw:1.25,alpha:0.13});
          K.poly("p24",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.2617994),mode:2,lw:1.25,alpha:0.13});
          K.poly("p24",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:2,lw:1.25,alpha:0.13});
          K.poly("p24",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.5235988),mode:2,lw:1.25,alpha:0.13});
          K.poly("p24",492,193,"ICE",{sx:1,sy:1,ang:(r4 + 0.6544985),mode:2,lw:1.25,alpha:0.13});
        }
        for (let i0=0; i0<16; ++i0) {
          K.poly("p25",492,193,"ICE",{sx:1,sy:1,ang:(i0 * 0.3926991),mode:2,lw:1,alpha:0.085});
        }
        for (let i0=0; i0<13; ++i0) {
          r4=((i0 * 64) + 24);
          for (let i1=0; i1<6; ++i1) {
            r5=((i1 * 64) + 64);
            K.poly("p26",r4,r5,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:1.35,alpha:0.22});
            K.poly("p27",r4,r5,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:1.35,alpha:0.22});
          }
        }
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,25,854,40,"BG","GLASS",{dir:'v',alpha:0.8});
          K.linearGrad(0,368,854,49,"GLASS","BG",{dir:'v',alpha:0.88});
        }
        K.poly("p28",174,196,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.unclipRect();
        if (Math.abs(E.paint - 0) < .01) {
        }
      }
      K.rect(0,0,854,2,"ICE",((Math.sin(r0*0.8 + 0.0) * 0.1) + 0.64));
      K.rect(0,478,854,2,"ICE",((Math.sin(r0*0.8 + 0.0) * 0.1) + 0.64));
    }
    if (Math.abs(E.base - 2) < .01) {
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(487.0,233.992,(((Math.min(1.0,Math.max(((E.shift + -0.83) * 5.8823529),0.0)) * 0.68) + 0.32) * 470),"back2",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.72));
        K.clipRect(0,25,854,392);
        K.poly("p10",0,0,"PALE",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p11",0,0,"PALE",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p12",0,0,"PALE",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p32",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p33",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p34",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p35",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p36",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p37",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p38",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p39",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p40",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p41",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p42",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p43",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p44",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p45",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p46",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p47",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p48",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p49",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p50",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p51",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p52",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p53",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p54",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p55",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p56",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p57",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.7,alpha:0.145});
        K.poly("p58",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p59",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p60",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p61",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p62",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.poly("p63",0,0,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.25,alpha:0.095});
        K.arc(53,75,4,0,360,"PALE",1.3,0.2);
        K.arc(81,308,5,0,360,"PALE",1.3,0.2);
        K.arc(81,308,3,204,254,"PALE",1.2,0.27);
        K.arc(233,120,6,0,360,"PALE",1.3,0.2);
        K.arc(233,120,4,204,254,"PALE",1.2,0.27);
        K.arc(240,101,2,0,360,"PALE",1.3,0.2);
        K.arc(268,286,4,0,360,"PALE",1.3,0.2);
        K.arc(311,170,6,0,360,"PALE",1.3,0.2);
        K.arc(311,170,4,204,254,"PALE",1.2,0.27);
        K.arc(329,307,3,0,360,"PALE",1.3,0.2);
        K.arc(604,184,5,0,360,"PALE",1.3,0.2);
        K.arc(604,184,3,204,254,"PALE",1.2,0.27);
        K.arc(659,216,8,0,360,"PALE",1.3,0.2);
        K.arc(659,216,6,204,254,"PALE",1.2,0.27);
        K.arc(668,196,3,0,360,"PALE",1.3,0.2);
        K.arc(699,78,5,0,360,"PALE",1.3,0.2);
        K.arc(699,78,3,204,254,"PALE",1.2,0.27);
        K.arc(692,97,2,0,360,"PALE",1.3,0.2);
        K.arc(765,144,10,0,360,"PALE",1.3,0.2);
        K.arc(765,144,8,204,254,"PALE",1.2,0.27);
        K.arc(779,119,4,0,360,"PALE",1.3,0.2);
        K.arc(798,251,5,0,360,"PALE",1.3,0.2);
        K.arc(798,251,3,204,254,"PALE",1.2,0.27);
        K.arc(812,239,2,0,360,"PALE",1.3,0.2);
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,25,854,40,"BG","GLASS",{dir:'v',alpha:0.8});
          K.linearGrad(0,368,854,49,"GLASS","BG",{dir:'v',alpha:0.88});
        }
        K.poly("p28",174,196,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.unclipRect();
        if (Math.abs(E.paint - 0) < .01) {
        }
      }
      K.rect(0,0,854,2.6,"MINT",0.22);
      for (let i0=0; i0<26; ++i0) {
        K.rect(((mod((r0 * 8.0566038),34.240566) + -34.240566) + (i0 * 34.240566)),0,25.3380189,2.6,"MINT",0.84);
      }
      K.rect(0,477.4,854,2.6,"MINT",0.22);
      for (let i0=0; i0<26; ++i0) {
        K.rect(((mod((r0 * 8.0566038),34.240566) * -1) + (i0 * 34.240566)),477.4,25.3380189,2.6,"MINT",0.84);
      }
    }
    if (Math.abs(E.base - 3) < .01) {
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(465.5,233.992,(((Math.min(1.0,Math.max(((E.shift + -0.83) * 5.8823529),0.0)) * 0.68) + 0.32) * 470),"back3",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.72));
        K.hexGrid(0,"ACCENT","ACCENT",r0,0.31,0);
        if (Math.abs(E.paint - 0) < .01) {
        }
      }
      K.clipRect(0,0,854,5);
      K.xform(dx + mod(((r0 * 22.1556604) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p0",-23.1273585,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",194.4009434,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",411.9292453,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",629.4575472,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p0",846.9858491,0,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,475,854,5);
      K.xform(dx + mod((((r0 * 22.1556604) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p0",-23.1273585,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",194.4009434,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",411.9292453,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",629.4575472,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p0",846.9858491,475,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.xform(dx + 0,0,1);
      K.unclipRect();
    }
    if (Math.abs(E.base - 4) < .01) {
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(487.0,233.992,(((Math.min(1.0,Math.max(((E.shift + -0.83) * 5.8823529),0.0)) * 0.68) + 0.32) * 455),"back4",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.6));
        K.clipRect(0,25,854,392);
        K.poly("p10",0,0,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p11",0,0,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p12",0,0,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        for (let i0=0; i0<12; ++i0) {
          K.poly("p64",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:1.55,alpha:0.115});
          K.poly("p64",(((i0 + -1) * 82) + 25),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:1,alpha:0.07});
          if (Math.abs(mod(i0,3) - 1) < .01) {
            K.poly("p64",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:1.55,alpha:0.09});
          }
          K.poly("p65",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.23});
          K.poly("p66",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.23});
          K.poly("p67",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.23});
          K.poly("p68",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.23});
          K.poly("p69",(((i0 + -1) * 82) + 12),0,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.23});
        }
        K.line(0,74,854,74,"BLUE",1,0.075);
        K.line(0,147,854,147,"BLUE",1,0.075);
        K.line(0,219,854,219,"BLUE",1,0.075);
        K.line(0,293,854,293,"BLUE",1,0.075);
        K.line(0,365,854,365,"BLUE",1,0.075);
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,25,854,40,"BG","GLASS",{dir:'v',alpha:0.8});
          K.linearGrad(0,368,854,49,"GLASS","BG",{dir:'v',alpha:0.88});
        }
        K.poly("p28",174,196,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.unclipRect();
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,0,146.0259434,480,"risk4","GLASS",{dir:'h',alpha:((Math.sin(r0*6.5 + 0.0) * 0.04) + 0.14)});
          K.linearGrad(707.9740566,0,146.0259434,480,"GLASS","risk4",{dir:'h',alpha:((Math.sin(r0*6.5 + 0.0) * 0.04) + 0.14)});
          K.line((mod(((r0 * 14) + (r1 * 444.6666667)),1334) + -264.0),480,(mod(((r0 * 14) + (r1 * 444.6666667)),1334) + 33.6),0,"BLUE",38,0.085);
          K.line((mod(((r0 * 14) + ((r1 + 1) * 444.6666667)),1334) + -264.0),480,(mod(((r0 * 14) + ((r1 + 1) * 444.6666667)),1334) + 33.6),0,"BLUE",38,0.085);
          K.line((mod(((r0 * 14) + ((r1 + 2) * 444.6666667)),1334) + -264.0),480,(mod(((r0 * 14) + ((r1 + 2) * 444.6666667)),1334) + 33.6),0,"BLUE",38,0.085);
        }
      }
      K.clipRect(0,0,854,7);
      K.xform(dx + mod(((r0 * 48.3396226) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p70",-25.1273585,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p70",192.4009434,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p70",409.9292453,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p70",627.4575472,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p70",844.9858491,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,473,854,7);
      K.xform(dx + mod((((r0 * 48.3396226) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p70",-25.1273585,473,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p70",192.4009434,473,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p70",409.9292453,473,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p70",627.4575472,473,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p70",844.9858491,473,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.xform(dx + 0,0,1);
      K.unclipRect();
    }
    if (Math.abs(E.base - 5) < .01) {
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(444.5,233.992,(((Math.min(1.0,Math.max(((E.shift + -0.83) * 5.8823529),0.0)) * 0.68) + 0.32) * 470),"back5",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.72));
        K.clipRect(0,25,854,392);
        K.poly("p10",0,0,"LIME",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p11",0,0,"LIME",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p12",0,0,"LIME",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        for (let i0=0; i0<10; ++i0) {
          if (Math.abs(mod(i0,3) - 1) < .01) {
            K.poly("p71",416,195,"PURPLE",{sx:(((i0 * 39) + 89) * 0.015625),sy:(((i0 * 39) + 89) * 0.015625),ang:0,mode:1,lw:2.6,alpha:0.4});
          }
          if (Math.abs(mod(i0,3) - 1) >= .01) {
            K.poly("p71",416,195,"PURPLE",{sx:(((i0 * 39) + 89) * 0.015625),sy:(((i0 * 39) + 89) * 0.015625),ang:0,mode:1,lw:1.7,alpha:0.28});
          }
          K.poly("p71",416,195,"PURPLE",{sx:(((i0 * 39) + 95) * 0.015625),sy:(((i0 * 39) + 95) * 0.015625),ang:0,mode:1,lw:1.1,alpha:0.155});
          if (Math.abs(mod(i0,3) - 2) < .01) {
            K.poly("p71",416,195,"LIME",{sx:(((i0 * 39) + 103) * 0.015625),sy:(((i0 * 39) + 103) * 0.015625),ang:0,mode:1,lw:1,alpha:0.11});
          }
        }
        for (let i0=0; i0<8; ++i0) {
          K.poly("p72",416,195,"PURPLE",{sx:1,sy:1,ang:((i0 * 0.7853982) + 0.3926991),mode:2,lw:1.5,alpha:0.18});
        }
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,25,854,40,"BG","GLASS",{dir:'v',alpha:0.8});
          K.linearGrad(0,368,854,49,"GLASS","BG",{dir:'v',alpha:0.88});
        }
        K.poly("p28",174,196,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.unclipRect();
        if (Math.abs(E.paint - 0) < .01) {
          dx=layout.art[V]; K.xform(dx,0,1);
          K.poly("p73",444.5,236.5,"PURPLE",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.57)});
          K.poly("p74",444.5,236.5,"PURPLE",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.57)});
          K.poly("p75",444.5,236.5,"PURPLE",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p76",444.5,236.5,"PURPLE",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p77",444.5,236.5,"PURPLE",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p78",444.5,236.5,"LIME",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p79",444.5,236.5,"LIME",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p80",444.5,236.5,"LIME",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p81",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p82",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p83",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p84",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p85",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p86",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p87",444.5,236.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p88",444.5,236.5,"LIME",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p89",444.5,236.5,"LIME",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p90",444.5,236.5,"LIME",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.clipRect(301.4474444,50.3311627,327.1111111,368.0);
          r4=(((Math.min(1.0,Math.max(((E.speedFrac * 0.35) + (Math.min(1.0,Math.max((E.demand + r3),0.0)) * 0.65)),0.0)) * 0.38) + 0.62) * ((Math.sin(r0*2.4 + 0.0) * 0.19) + 0.76));
          K.poly("p91",393.0533333,201.0066667,"PURPLE",{sx:-0.4033333,sy:0.4033333,ang:0,mode:0,lw:1,alpha:(r4 * 0.38)});
          K.poly("p91",393.0533333,201.0066667,"LIME",{sx:-0.4033333,sy:0.4033333,ang:0,mode:1,lw:1.7343333333333333,alpha:r4});
          K.poly("p92",393.0533333,201.0066667,"LIME",{sx:-0.4033333,sy:0.4033333,ang:0,mode:0,lw:1,alpha:(r4 * 0.45)});
          K.poly("p92",393.0533333,201.0066667,"PURPLE",{sx:-0.4033333,sy:0.4033333,ang:0,mode:1,lw:1.4116666666666666,alpha:r4});
          K.poly("p93",473.72,172.37,"PURPLE",{sx:0.4033333,sy:0.4033333,ang:0,mode:0,lw:1,alpha:(r4 * 0.38)});
          K.poly("p93",473.72,172.37,"LIME",{sx:0.4033333,sy:0.4033333,ang:0,mode:1,lw:1.7343333333333333,alpha:r4});
          K.poly("p94",473.72,172.37,"LIME",{sx:0.4033333,sy:0.4033333,ang:0,mode:0,lw:1,alpha:(r4 * 0.45)});
          K.poly("p94",473.72,172.37,"PURPLE",{sx:0.4033333,sy:0.4033333,ang:0,mode:1,lw:1.4116666666666666,alpha:r4});
          for (let i0=0; i0<22; ++i0) {
            if (Math.abs(mod(i0,5) - 0) < .01) {
              K.poly("p95",(((211 - (i0 * 7.6666667)) * 0.4033333) + 314),((((i0 * 35.3333333) + 20) * 0.4033333) + 55),"risk5",{sx:1,sy:1,ang:0,mode:2,lw:1.5,alpha:0.69});
            }
            if (Math.abs(mod(i0,5) - 0) >= .01) {
              K.poly("p96",(((211 - (i0 * 7.6666667)) * 0.4033333) + 314),((((i0 * 35.3333333) + 20) * 0.4033333) + 55),"risk5",{sx:1,sy:1,ang:0,mode:2,lw:1.5,alpha:0.69});
            }
          }
          K.unclipRect();
          K.line(125,36,167,125,"BG",5,0.79);
          K.line(114,36,156,125,"BG",5,0.79);
          K.line(103,36,145,125,"BG",5,0.79);
          K.line(92,36,134,125,"BG",5,0.79);
          K.line(729,36,687,125,"BG",5,0.79);
          K.line(740,36,698,125,"BG",5,0.79);
          K.line(751,36,709,125,"BG",5,0.79);
          K.line(762,36,720,125,"BG",5,0.79);
          dx=layout.normal[V]; K.xform(dx,0,1);
          K.linearGrad(0,0,322.9328491,480,"BG","GLASS",{dir:'h',alpha:0.7});
          K.linearGrad(607.0731509,0,246.9268491,480,"GLASS","BG",{dir:'h',alpha:0.7});
        }
      }
      K.clipRect(0,0,854,9);
      K.xform(dx + mod(((r0 * 22.1556604) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p97",-27.1273585,0,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",190.4009434,0,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",407.9292453,0,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",625.4575472,0,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",842.9858491,0,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,471,854,9);
      K.xform(dx + mod((((r0 * 22.1556604) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p97",-27.1273585,471,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",190.4009434,471,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",407.9292453,471,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",625.4575472,471,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",842.9858491,471,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,0,204.96,9);
      K.xform(dx + mod(((r0 * 22.1556604) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p97",-27.1273585,0,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.poly("p97",190.4009434,0,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(649.04,471,204.96,9);
      K.xform(dx + mod((((r0 * 22.1556604) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p97",621.9126415,471,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.poly("p97",839.4409434,471,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.xform(dx + 0,0,1);
      K.unclipRect();
    }
    if (Math.abs(E.base - 6) < .01) {
      K.rect(0,0,854,480,"BG",1);
      if (R.CARD_ANIM < 0.001) {
        K.glow(487.0,233.992,(((Math.min(1.0,Math.max(((E.shift + -0.83) * 5.8823529),0.0)) * 0.68) + 0.32) * 470),"back6",((Math.sin(r0*2.8 + 0.0) * 0.08) + 0.72));
        K.clipRect(0,25,854,392);
        K.poly("p10",0,0,"REGEN",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p11",0,0,"REGEN",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        K.poly("p12",0,0,"REGEN",{sx:1,sy:1,ang:0,mode:2,lw:0.85,alpha:(((Math.sin(r0*1.3 + 0.0) * 0.02) + 0.048) * 0.35)});
        for (let i0=0; i0<4; ++i0) {
          r4=((((i0 * 111) + 72) * -1) + 450);
          K.poly("p98",r4,215,"RED",{sx:-1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.33});
          K.poly("p99",r4,215,"risk6",{sx:-1,sy:1,ang:0,mode:0,lw:1,alpha:0.23});
          K.poly("p99",(r4 + -7),215,"risk6",{sx:-1,sy:1,ang:0,mode:0,lw:1,alpha:0.23});
          K.poly("p99",(r4 + -14),215,"risk6",{sx:-1,sy:1,ang:0,mode:0,lw:1,alpha:0.23});
          K.poly("p98",(r4 + -37),215,"RED",{sx:-1,sy:1,ang:0,mode:2,lw:1.6,alpha:0.21});
          K.poly("p98",(r4 + -74),215,"RED",{sx:-1,sy:1,ang:0,mode:2,lw:1.6,alpha:0.21});
        }
        for (let i0=0; i0<4; ++i0) {
          r4=((i0 * 111) + 522);
          K.poly("p98",r4,215,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.3,alpha:0.33});
          K.poly("p99",r4,215,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.23});
          K.poly("p99",(r4 + 7),215,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.23});
          K.poly("p99",(r4 + 14),215,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.23});
          K.poly("p98",(r4 + 37),215,"RED",{sx:1,sy:1,ang:0,mode:2,lw:1.6,alpha:0.21});
          K.poly("p98",(r4 + 74),215,"RED",{sx:1,sy:1,ang:0,mode:2,lw:1.6,alpha:0.21});
        }
        for (let i0=0; i0<3; ++i0) {
          K.poly("p100",(i0 * 16),0,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.14});
          K.poly("p100",(i0 * 16),0,"risk6",{sx:1,sy:1,ang:0,mode:1,lw:1.1,alpha:0.14});
        }
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,25,854,40,"BG","GLASS",{dir:'v',alpha:0.8});
          K.linearGrad(0,368,854,49,"GLASS","BG",{dir:'v',alpha:0.88});
        }
        K.poly("p28",174,196,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p28",174,196,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p29",739,350,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p30",151,358,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.83,sy:0.83,ang:0,mode:0,lw:1,alpha:0.17});
        K.poly("p31",143,77,"BG",{sx:0.68,sy:0.68,ang:0,mode:0,lw:1,alpha:0.17});
        K.unclipRect();
        if (Math.abs(E.paint - 0) < .01) {
          K.linearGrad(0,0,146.0259434,480,"risk6","GLASS",{dir:'h',alpha:((Math.sin(r0*4 + 0.0) * 0.08) + 0.2)});
          K.linearGrad(707.9740566,0,146.0259434,480,"GLASS","risk6",{dir:'h',alpha:((Math.sin(r0*4 + 0.0) * 0.08) + 0.2)});
          dx=layout.art[V]; K.xform(dx,0,1);
          K.poly("p101",487.0,231.5,"RED",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.57)});
          K.poly("p102",487.0,231.5,"RED",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.57)});
          K.poly("p103",487.0,231.5,"risk6",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p104",487.0,231.5,"risk6",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p105",487.0,231.5,"risk6",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p106",487.0,231.5,"risk6",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p107",487.0,231.5,"risk6",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p108",487.0,231.5,"risk6",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:((r2 * 0.14) + 0.34)});
          K.poly("p109",487.0,231.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p110",487.0,231.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p111",487.0,231.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p112",487.0,231.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p113",487.0,231.5,"DEEP",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p114",487.0,231.5,"NITRO_FX",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p115",487.0,231.5,"NITRO_FX",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.poly("p116",487.0,231.5,"NITRO_FX",{sx:0.9075,sy:0.9075,ang:0,mode:0,lw:1,alpha:0.8});
          K.glow(383,255,106,"EMBER",((E.demand * 0.45) + 0.4));
          K.line(0,306,373,215,"risk6",2,((r2 * 0.29) + 0.52));
          K.line(125,36,167,125,"BG",5,0.79);
          K.line(114,36,156,125,"BG",5,0.79);
          K.line(103,36,145,125,"BG",5,0.79);
          K.line(92,36,134,125,"BG",5,0.79);
          K.line(729,36,687,125,"BG",5,0.79);
          K.line(740,36,698,125,"BG",5,0.79);
          K.line(751,36,709,125,"BG",5,0.79);
          K.line(762,36,720,125,"BG",5,0.79);
          dx=layout.normal[V]; K.xform(dx,0,1);
          K.linearGrad(0,0,322.9328491,480,"BG","GLASS",{dir:'h',alpha:0.7});
          K.linearGrad(607.0731509,0,246.9268491,480,"GLASS","BG",{dir:'h',alpha:0.7});
        }
      }
      K.clipRect(0,0,854,9);
      K.xform(dx + mod(((r0 * 76.5377358) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p97",-27.1273585,0,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",190.4009434,0,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",407.9292453,0,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",625.4575472,0,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.poly("p97",842.9858491,0,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.88});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,471,854,9);
      K.xform(dx + mod((((r0 * 76.5377358) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p97",-27.1273585,471,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",190.4009434,471,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",407.9292453,471,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",625.4575472,471,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.poly("p97",842.9858491,471,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.9});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(0,0,204.96,9);
      K.xform(dx + mod(((r0 * 76.5377358) + (r1 * 18.1273585)),18.1273585),0,1);
      K.poly("p97",-27.1273585,0,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.poly("p97",190.4009434,0,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.clipRect(649.04,471,204.96,9);
      K.xform(dx + mod((((r0 * 76.5377358) + (r1 * 18.1273585)) * -1),18.1273585),0,1);
      K.poly("p97",621.9126415,471,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.poly("p97",839.4409434,471,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.xform(dx + 0,0,1);
      K.unclipRect();
    }
    if (Math.abs(E.paint - 1) < .01) {
      if (Math.abs(E.target - 5) < .01) {
        if (Math.abs(E.stage - 5) < .01) {
          r2=(NTM.eo4((E.shift * 1.25)) * 607.3835941);
          K.poly("p117",427,240,"SHADE",{sx:(r2 * 0.0078125),sy:(r2 * 0.0078125),ang:(((1 - NTM.eo4((E.shift * 1.25))) * 1.15) + 0.3926991),mode:0,lw:1,alpha:1});
          r4=(r2 * 0.94);
          K.clipRect((427 - r4),(240 - r4),(r4 * 2),(r4 * 2));
        }
      }
    }
    r0=E.secs;
    r1=E.run;
    r2=NTM.smooth(E.burst);
    r3=NTM.smooth(E.returnMix);
    if (Math.abs(E.stage - 1) < .01) {
      dx=layout.art[V]; K.xform(dx,0,1);
      K.clipRect(300,44,331,374);
      K.circle(492.1111111,193.4422738,132.8888889,"FROST",((((Math.sin(r0*0.8293805 + 0.0) * 0.5) + 0.5) * 0.05) + 0.15));
      K.arc(492.1111111,193.4422738,132.8888889,0,360,"FROST",1.6355556,0.79);
      K.arc(492.1111111,193.4422738,104.2666667,0,360,"FROST",1.3288889,0.28);
      r4=mod(((r0 * 4.5) + ((E.speedFrac * 9) - (Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0)) * 4))),360);
      r5=(mod(((r0 * 1.08) + (((E.speedFrac * 9) - (Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0)) * 4)) * 0.24)),360) * 0.0174533);
      for (let i0=0; i0<6; ++i0) {
        K.poly("p118",492.1111111,193.4422738,"FROST",{sx:1.0222222,sy:1.0222222,ang:(r5 + (i0 * 1.0471976)),mode:2,lw:1.4,alpha:0.28});
      }
      K.arc(492.1111111,193.4422738,142.0888889,r4,(r4 + 63),"ROSE",2,0.74);
      K.arc(492.1111111,193.4422738,125.7333333,(14 - r4),(65 - r4),"FROST",1.5,0.65);
      K.arc(492.1111111,193.4422738,142.0888889,(r4 + 180),(r4 + 243),"ROSE",2,0.74);
      K.arc(492.1111111,193.4422738,125.7333333,(14 - (r4 + 180)),(65 - (r4 + 180)),"FROST",1.5,0.65);
      K.poly("p119",0,0,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.77});
      K.poly("p119",0,0,"FROST",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.62});
      K.poly("p120",0,0,"FROST",{sx:1,sy:1,ang:0,mode:2,lw:1.3,alpha:0.48});
      K.poly("p121",315.7585556,158.6867183,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.58});
      K.xform(dx + ((((Math.sin(r0*0.8293805 + 0.0) * 0.5) + 0.5) * 3) + (E.demand * 2)),0,1);
      K.poly("p122",315.7585556,158.6867183,"SURFACE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1.5,alpha:0.91});
      K.poly("p122",315.7585556,158.6867183,"ICE",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.5,alpha:0.83});
      K.circle(327.7585556,158.6867183,3,"ROSE",1);
      K.xform(dx + 0,0,1);
      K.poly("p123",0,0,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.77});
      K.poly("p123",0,0,"FROST",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.62});
      K.poly("p124",0,0,"FROST",{sx:1,sy:1,ang:0,mode:2,lw:1.3,alpha:0.48});
      K.poly("p121",614.2474444,223.0867183,"ICE",{sx:-1,sy:1,ang:0,mode:0,lw:1,alpha:0.58});
      K.xform(dx + (((((Math.sin(r0*0.8293805 + 0.0) * 0.5) + 0.5) * 3) + (E.demand * 2)) * -1),0,1);
      K.poly("p122",614.2474444,223.0867183,"SURFACE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:0,lw:1.5,alpha:0.91});
      K.poly("p122",614.2474444,223.0867183,"ICE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.5,alpha:0.83});
      K.circle(602.2474444,223.0867183,3,"ROSE",1);
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.xform(dx + 0,0,0.065);
      K.text("F5",354.0660377,123.992,"零","ICE",1);
      K.text("F5",354.0660377,204.992,"号","ICE",1);
      K.text("F5",354.0660377,285.992,"機","ICE",1);
      K.text("F7",616.9127358,267.992,"00","ROSE",1);
      K.xform(dx + 0,0,1);
      K.clipRect(289,44,354,374.0);
      // portrait_1
      K.glow(487.0,217.76,(((Math.min(1.0,Math.max(((E.shift + -0.78) * 4.5454545),0.0)) * 0.7) + 0.3) * 197.08),"ICE",0.24);
      K.xform(dx + 0,Math.floor(((Math.sin(r0*1.05 + 0.0) * 1.2) + 0.5)),1);
      K.clipRect(403,54,187,376);
      K.sprite("mask00",403,54,"rgb_ffffff");
      K.unclipRect();
      K.clipRect(406,72,175,358);
      K.sprite("mask01",406,72,"rgb_ffff00");
      K.unclipRect();
      K.clipRect(403,54,187,376);
      K.sprite("mask02",403,54,"rgb_0000ff");
      K.unclipRect();
      K.sprite("mask03",404,72,"rgb_ff00ff");
      K.clipRect(406,75,176,354);
      K.sprite("mask04",406,75,"rgb_00ff00");
      K.unclipRect();
      K.clipRect(405,54,184,376);
      K.sprite("mask00",218,54,"rgb_00ffff");
      K.unclipRect();
      K.clipRect(406,72,175,358);
      K.sprite("mask01",231,72,"rgb_ff0000");
      K.unclipRect();
      K.clipRect(403,54,187,376);
      K.sprite("mask02",216,54,"rgb_000000");
      K.unclipRect();
      K.clipRect(406,199,176,231);
      K.sprite("mask05",406,199,"rgb_f4f3ef");
      K.unclipRect();
      K.clipRect(406,200,172,230);
      K.sprite("mask06",406,200,"rgb_dae1e9");
      K.unclipRect();
      K.clipRect(414,199,174,231);
      K.sprite("mask05",238,199,"rgb_b3bfd0");
      K.unclipRect();
      K.clipRect(411,75,174,355);
      K.sprite("mask04",235,75,"rgb_242431");
      K.unclipRect();
      K.clipRect(462,118,70,75);
      K.sprite("mask07",462,118,"rgb_ffe1cd");
      K.unclipRect();
      K.clipRect(414,201,158,229);
      K.sprite("mask06",242,201,"rgb_fffdf7");
      K.unclipRect();
      K.clipRect(432,60,94,80);
      K.sprite("mask07",362,60,"rgb_9ab9e5");
      K.unclipRect();
      r4=(NTM.smooth(((mod(r0,5.8) + -1) * 7.1428571)) * (1 - NTM.smooth(((mod(r0,5.8) + -1.26) * 5.0))));
      if (r4 > 0.001) {
        K.poly("p125",461.5554054,133.9702703,"SKIN",{sx:0.5761824,sy:0.5121622,ang:0,mode:0,lw:1,alpha:r4});
        K.poly("p126",461.5554054,133.9702703,"EYE",{sx:0.5121622,sy:0.5121622,ang:0,mode:2,lw:2.2,alpha:r4});
        K.poly("p125",527.9828378,131.6655405,"SKIN",{sx:-0.5672196,sy:0.5121622,ang:0,mode:0,lw:1,alpha:r4});
        K.poly("p127",527.9828378,131.6655405,"EYE",{sx:0.5121622,sy:0.5121622,ang:0,mode:2,lw:2.2,alpha:r4});
      }
      r4=((Math.sin(r0*1.16 + 0.0) * 0.13) + 0.25);
      K.glow(452.3364865,86.8513514,(((r2 * 17) + 19) * 0.5121622),"ICE",(r4 + ((0.92 - r4) * r2)));
      K.glow(531.7216216,80.1932432,(((r2 * 17) + 19) * 0.5121622),"ICE",(r4 + ((0.92 - r4) * r2)));
      K.glow(482.0418919,292.7405405,(((r2 * 35) + 23) * 0.5121622),"ICE",(r4 + ((0.94 - r4) * r2)));
      K.xform(dx + 0,0,1);
      K.linearGrad(295,372,343,46,"GLASS","BG",{dir:'v',alpha:0.94});
      K.unclipRect();
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.stage - 2) < .01) {
      dx=layout.art[V]; K.xform(dx,0,1);
      K.clipRect(300,44,331,374);
      r5=NTM.smooth(((Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0)) + -0.05) * 1.25));
      K.clipRect(339.2696667,64.6422738,251.4666667,338.3555556);
      K.linearGrad(339.2696667,64.6422738,125.7333333,338.3555556,"MINT","GLASS",{dir:'h',alpha:0.23});
      K.linearGrad(465.003,64.6422738,125.7333333,338.3555556,"GLASS","MINT",{dir:'h',alpha:0.23});
      r4=(((E.speedFrac * 3) + 6) * Math.sin(((r0 * 0.44) + (E.demand * 0.25))*1.0 + 0.0));
      K.poly("p128",(((r4 + -197) * 1.0222222) + 465.003),50.3311627,"PALE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:((Math.sin(r0*0.63 + 0) * 0.025) + 0.075)});
      K.poly("p128",(((r4 + -111) * 1.0222222) + 465.003),50.3311627,"PALE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:((Math.sin(r0*0.63 + 1) * 0.025) + 0.075)});
      K.poly("p128",(((r4 + -25) * 1.0222222) + 465.003),50.3311627,"PALE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:((Math.sin(r0*0.63 + 2) * 0.025) + 0.075)});
      K.poly("p128",(((r4 + 61) * 1.0222222) + 465.003),50.3311627,"PALE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:((Math.sin(r0*0.63 + 3) * 0.025) + 0.075)});
      K.poly("p129",465.003,((((Math.sin(r0*0.7 + 0.0) * 3) + 45) * 1.0222222) + 50.3311627),"MINT",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.5,alpha:0.32});
      K.poly("p129",465.003,((((Math.sin(r0*0.7 + 0.0) * 3) + 45) * 1.0222222) + 50.3311627),"REGEN",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.5,alpha:(r5 * 0.32)});
      K.poly("p129",465.003,((((Math.sin(r0*0.7 + 0.0) * 3) + 53) * 1.0222222) + 50.3311627),"MINT",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.5,alpha:0.18});
      K.poly("p129",465.003,((((Math.sin(r0*0.7 + 0.0) * 3) + 53) * 1.0222222) + 50.3311627),"REGEN",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.5,alpha:(r5 * 0.18)});
      r4=mod((r0 * 0.082),1);
      K.arc(((((Math.sin(r4*6.2831853 + 0) * 7) + -95) * 1.0222222) + 465.003),(((1 - r4) * 338.3555556) + 64.6422738),4.0888889,0,360,"PALE",1.5,(((r5 * 0.22) + 0.45) * Math.sin(r4*3.1415927 + 0.0)));
      r4=mod(((r0 * 0.082) + 0.618),1);
      K.arc(((((Math.sin(r4*6.2831853 + 1) * 7) + 97) * 1.0222222) + 465.003),(((1 - r4) * 338.3555556) + 64.6422738),7.1555556,0,360,"PALE",1.5,(((r5 * 0.22) + 0.45) * Math.sin(r4*3.1415927 + 0.0)));
      r4=mod(((r0 * 0.082) + 1.236),1);
      K.arc(((((Math.sin(r4*6.2831853 + 2) * 7) + -95) * 1.0222222) + 465.003),(((1 - r4) * 338.3555556) + 64.6422738),10.2222222,0,360,"PALE",1.5,(((r5 * 0.22) + 0.45) * Math.sin(r4*3.1415927 + 0.0)));
      r4=mod(((r0 * 0.082) + 1.854),1);
      K.arc(((((Math.sin(r4*6.2831853 + 3) * 7) + 97) * 1.0222222) + 465.003),(((1 - r4) * 338.3555556) + 64.6422738),6.1333333,0,360,"PALE",1.5,(((r5 * 0.22) + 0.45) * Math.sin(r4*3.1415927 + 0.0)));
      r4=mod(((r0 * 0.082) + 2.472),1);
      K.arc(((((Math.sin(r4*6.2831853 + 4) * 7) + -95) * 1.0222222) + 465.003),(((1 - r4) * 338.3555556) + 64.6422738),9.2,0,360,"PALE",1.5,(((r5 * 0.22) + 0.45) * Math.sin(r4*3.1415927 + 0.0)));
      r4=mod(((r0 * 0.082) + 3.09),1);
      K.arc(((((Math.sin(r4*6.2831853 + 5) * 7) + 97) * 1.0222222) + 465.003),(((1 - r4) * 338.3555556) + 64.6422738),5.1111111,0,360,"PALE",1.5,(((r5 * 0.22) + 0.45) * Math.sin(r4*3.1415927 + 0.0)));
      K.unclipRect();
      K.poly("p130",465.003,50.3311627,"MINT",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.6,alpha:0.26});
      K.rect(338.7585556,65.6644961,3.0666667,336.3111111,"MINT",0.71);
      K.poly("p131",465.003,50.3311627,"DUCT",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:6.644444444444444,alpha:1});
      K.poly("p131",465.003,50.3311627,"MINT",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2.2488888888888887,alpha:0.59});
      K.poly("p131",465.003,50.3311627,"REGEN",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2.2488888888888887,alpha:(r5 * 0.98)});
      K.rect(316.7807778,137.2200516,10.2222222,5.6222222,"MINT",0.86);
      K.rect(316.7807778,137.2200516,10.2222222,5.6222222,"REGEN",(r5 * 0.86));
      K.rect(316.7807778,159.7089405,10.2222222,5.6222222,"MINT",0.86);
      K.rect(316.7807778,159.7089405,10.2222222,5.6222222,"REGEN",(r5 * 0.86));
      K.rect(316.7807778,182.1978294,10.2222222,5.6222222,"MINT",0.86);
      K.rect(316.7807778,182.1978294,10.2222222,5.6222222,"REGEN",(r5 * 0.86));
      for (let i0=0; i0<5; ++i0) {
        r4=((i0 * 60.5155556) + 93.2644961);
        K.line(343.3585556,r4,353.5807778,r4,"MINT",1.45,0.34);
        K.line(343.3585556,r4,353.5807778,r4,"REGEN",1.45,(r5 * 0.99));
        r4=((i0 * 60.5155556) + 108.393385);
        K.line(343.3585556,r4,348.4696667,r4,"MINT",1.45,0.34);
        K.line(343.3585556,r4,348.4696667,r4,"REGEN",1.45,(r5 * 0.99));
        r4=((i0 * 60.5155556) + 123.5222738);
        K.line(343.3585556,r4,348.4696667,r4,"MINT",1.45,0.34);
        K.line(343.3585556,r4,348.4696667,r4,"REGEN",1.45,(r5 * 0.99));
        r4=((i0 * 60.5155556) + 138.6511627);
        K.line(343.3585556,r4,348.4696667,r4,"MINT",1.45,0.34);
        K.line(343.3585556,r4,348.4696667,r4,"REGEN",1.45,(r5 * 0.99));
      }
      K.rect(319.8474444,((((mod((r0 * 0.55),1) * 111) + 53) * 1.0222222) + 50.3311627),4.0888889,12.2666667,"REGEN",r5);
      K.poly("p130",465.003,50.3311627,"MINT",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.6,alpha:0.26});
      K.rect(588.1807778,65.6644961,3.0666667,336.3111111,"MINT",0.71);
      K.poly("p131",465.003,50.3311627,"DUCT",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:6.644444444444444,alpha:1});
      K.poly("p131",465.003,50.3311627,"MINT",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2.2488888888888887,alpha:0.59});
      K.poly("p131",465.003,50.3311627,"REGEN",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2.2488888888888887,alpha:(r5 * 0.98)});
      K.rect(603.003,137.2200516,10.2222222,5.6222222,"MINT",0.86);
      K.rect(603.003,137.2200516,10.2222222,5.6222222,"REGEN",(r5 * 0.86));
      K.rect(603.003,159.7089405,10.2222222,5.6222222,"MINT",0.86);
      K.rect(603.003,159.7089405,10.2222222,5.6222222,"REGEN",(r5 * 0.86));
      K.rect(603.003,182.1978294,10.2222222,5.6222222,"MINT",0.86);
      K.rect(603.003,182.1978294,10.2222222,5.6222222,"REGEN",(r5 * 0.86));
      for (let i0=0; i0<5; ++i0) {
        r4=((i0 * 60.5155556) + 93.2644961);
        K.line(586.6474444,r4,576.4252222,r4,"MINT",1.45,0.34);
        K.line(586.6474444,r4,576.4252222,r4,"REGEN",1.45,(r5 * 0.99));
        r4=((i0 * 60.5155556) + 108.393385);
        K.line(586.6474444,r4,581.5363333,r4,"MINT",1.45,0.34);
        K.line(586.6474444,r4,581.5363333,r4,"REGEN",1.45,(r5 * 0.99));
        r4=((i0 * 60.5155556) + 123.5222738);
        K.line(586.6474444,r4,581.5363333,r4,"MINT",1.45,0.34);
        K.line(586.6474444,r4,581.5363333,r4,"REGEN",1.45,(r5 * 0.99));
        r4=((i0 * 60.5155556) + 138.6511627);
        K.line(586.6474444,r4,581.5363333,r4,"MINT",1.45,0.34);
        K.line(586.6474444,r4,581.5363333,r4,"REGEN",1.45,(r5 * 0.99));
      }
      K.rect(606.0696667,((((mod(((r0 * 0.55) + 0.5),1) * 111) + 53) * 1.0222222) + 50.3311627),4.0888889,12.2666667,"REGEN",r5);
      K.rect(329.0474444,55.4422738,271.9111111,10.2222222,"FLANGE",1);
      K.poly("p132",465.003,55.4422738,"MINT",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.7,alpha:0.83});
      for (let i0=0; i0<7; ++i0) {
        K.rect(((((i0 * 41) + -125) * 1.0222222) + 465.003),58.5089405,5.1111111,4.0888889,"PALE",1);
      }
      K.rect(329.0474444,401.9756072,271.9111111,10.2222222,"FLANGE",1);
      K.poly("p132",465.003,401.9756072,"MINT",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.7,alpha:0.83});
      for (let i0=0; i0<7; ++i0) {
        K.rect(((((i0 * 41) + -125) * 1.0222222) + 465.003),405.0422738,5.1111111,4.0888889,"PALE",1);
      }
      K.unclipRect();
      K.xform(dx + 0,0,0.065);
      K.text("F5",354.0660377,123.992,"零","MINT",1);
      K.text("F5",354.0660377,204.992,"号","MINT",1);
      K.text("F5",354.0660377,285.992,"機","MINT",1);
      K.text("F7",616.9127358,267.992,"00","PALE",1);
      K.xform(dx + 0,0,1);
      K.clipRect(289,44,354,374.0);
      // portrait_2
      K.glow(487.0,217.76,(((Math.min(1.0,Math.max(((E.shift + -0.78) * 4.5454545),0.0)) * 0.7) + 0.3) * 197.08),"MINT",0.24);
      K.xform(dx + 0,Math.floor(((Math.sin(r0*1.05 + 0.0) * 1.2) + 0.5)),1);
      K.clipRect(403,54,187,376);
      K.sprite("mask00",403,54,"rgb_ffffff");
      K.unclipRect();
      K.clipRect(406,72,175,358);
      K.sprite("mask01",406,72,"rgb_ffff00");
      K.unclipRect();
      K.clipRect(403,54,187,376);
      K.sprite("mask02",403,54,"rgb_0000ff");
      K.unclipRect();
      K.sprite("mask03",404,72,"rgb_ff00ff");
      K.clipRect(406,75,176,354);
      K.sprite("mask04",406,75,"rgb_00ff00");
      K.unclipRect();
      K.clipRect(405,54,184,376);
      K.sprite("mask00",218,54,"rgb_00ffff");
      K.unclipRect();
      K.clipRect(406,72,175,358);
      K.sprite("mask01",231,72,"rgb_ff0000");
      K.unclipRect();
      K.clipRect(403,54,187,376);
      K.sprite("mask02",216,54,"rgb_000000");
      K.unclipRect();
      K.clipRect(406,199,176,231);
      K.sprite("mask05",406,199,"rgb_f4f3ef");
      K.unclipRect();
      K.clipRect(406,200,172,230);
      K.sprite("mask06",406,200,"rgb_dae1e9");
      K.unclipRect();
      K.clipRect(414,199,174,231);
      K.sprite("mask05",238,199,"rgb_b3bfd0");
      K.unclipRect();
      K.clipRect(411,75,174,355);
      K.sprite("mask04",235,75,"rgb_242431");
      K.unclipRect();
      K.clipRect(462,118,70,75);
      K.sprite("mask07",462,118,"rgb_ffe1cd");
      K.unclipRect();
      K.clipRect(414,201,158,229);
      K.sprite("mask06",242,201,"rgb_fffdf7");
      K.unclipRect();
      K.clipRect(432,60,94,80);
      K.sprite("mask07",362,60,"rgb_9ab9e5");
      K.unclipRect();
      r4=(NTM.smooth(((mod(r0,5.8) + -1) * 7.1428571)) * (1 - NTM.smooth(((mod(r0,5.8) + -1.26) * 5.0))));
      if (r4 > 0.001) {
        K.poly("p125",461.5554054,133.9702703,"SKIN",{sx:0.5761824,sy:0.5121622,ang:0,mode:0,lw:1,alpha:r4});
        K.poly("p126",461.5554054,133.9702703,"EYE",{sx:0.5121622,sy:0.5121622,ang:0,mode:2,lw:2.2,alpha:r4});
        K.poly("p125",527.9828378,131.6655405,"SKIN",{sx:-0.5672196,sy:0.5121622,ang:0,mode:0,lw:1,alpha:r4});
        K.poly("p127",527.9828378,131.6655405,"EYE",{sx:0.5121622,sy:0.5121622,ang:0,mode:2,lw:2.2,alpha:r4});
      }
      r4=((Math.sin(r0*1.16 + 0.0) * 0.13) + 0.25);
      K.glow(452.3364865,86.8513514,(((r2 * 17) + 19) * 0.5121622),"MINT",(r4 + ((0.92 - r4) * r2)));
      K.glow(531.7216216,80.1932432,(((r2 * 17) + 19) * 0.5121622),"MINT",(r4 + ((0.92 - r4) * r2)));
      K.glow(482.0418919,292.7405405,(((r2 * 35) + 23) * 0.5121622),"MINT",((r4 + (r3 * 0.24)) + ((0.94 - (r4 + (r3 * 0.24))) * r2)));
      K.xform(dx + 0,0,1);
      K.linearGrad(295,372,343,46,"GLASS","BG",{dir:'v',alpha:0.94});
      K.unclipRect();
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.stage - 3) < .01) {
      dx=layout.art[V]; K.xform(dx,0,1);
      r4=mod((r0 * 0.5),6.2831853);
      r5=mod((r0 * 1.65),6.2831853);
      for (let i0=0; i0<18; ++i0) {
        K.poly("p1",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r5 - (i0 * 0.048)),mode:0,lw:1,alpha:((1 - (i0 * 0.0555556)) * 0.14)});
      }
      K.poly("p2",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:r5,mode:2,lw:1.6,alpha:0.59});
      K.arc(465.5,233.992,196,(0 - (r4 * 37.2422567)),((0 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(0 - (r4 * 37.2422567)),((0 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      K.arc(465.5,233.992,196,(90 - (r4 * 37.2422567)),((90 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(90 - (r4 * 37.2422567)),((90 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      K.arc(465.5,233.992,196,(180 - (r4 * 37.2422567)),((180 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(180 - (r4 * 37.2422567)),((180 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      K.arc(465.5,233.992,196,(270 - (r4 * 37.2422567)),((270 - (r4 * 37.2422567)) + 52),"ACCENT",10,0.22);
      K.arc(465.5,233.992,196,(270 - (r4 * 37.2422567)),((270 - (r4 * 37.2422567)) + 52),"ACCENT",4.4,0.86);
      for (let i0=0; i0<12; ++i0) {
        K.poly("p3",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:(r4 + (i0 * 0.5235988)),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.0872665),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.1745329),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.2617994),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.3490659),mode:2,lw:1.6,alpha:0.64});
        K.poly("p4",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:((r4 + (i0 * 0.5235988)) + 0.4363323),mode:2,lw:1.6,alpha:0.64});
      }
      K.poly("p5",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:11.5,alpha:0.3});
      K.poly("p5",465.5,233.992,"ACCENT",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:3.8,alpha:0.98});
      K.poly("p5",465.5,233.992,"white3",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:2.7,alpha:0.35});
      K.poly("p5",465.5,233.992,"white3",{sx:1,sy:1,ang:(r4 + 0.3926991),mode:1,lw:1.4,alpha:0.92});
      K.poly("p6",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r4 * -0.73),mode:1,lw:6,alpha:0.22});
      K.poly("p6",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r4 * -0.73),mode:1,lw:3,alpha:0.52});
      K.poly("p6",465.5,233.992,"ACCENT_2",{sx:1,sy:1,ang:(r4 * -0.73),mode:1,lw:1.4,alpha:0.86});
      K.xform(dx + 0,0,0.15);
      K.text("F5",332.5660377,123.992,"弐","ACCENT",1);
      K.text("F5",332.5660377,204.992,"号","ACCENT",1);
      K.text("F5",332.5660377,285.992,"機","ACCENT",1);
      K.xform(dx + 0,0,0.12);
      K.text("F7",595.4127358,267.992,"02","ACCENT_2",1);
      K.xform(dx + 0,0,1);
      K.clipRect(289,44,354,374.0);
      // portrait_3
      K.glow(465.5,230.08,(((Math.min(1.0,Math.max(((E.shift + -0.78) * 4.5454545),0.0)) * 0.7) + 0.3) * 172.64),"ACCENT",0.24);
      K.xform(dx + 0,Math.floor(((Math.sin(r0*2.4 + 0.0) * 2.6) + 0.5)),1);
      K.sprite("mask08",302,84,"rgb_000000");
      K.sprite("mask09",302,84,"rgb_ff0000");
      K.sprite("mask10",302,84,"rgb_ffff00");
      K.clipRect(314,168,214,248);
      K.sprite("mask11",314,168,"rgb_0000ff");
      K.unclipRect();
      K.sprite("mask12",304,84,"rgb_ff00ff");
      K.clipRect(426,239,81,42);
      K.sprite("mask13",426,239,"rgb_00ff00");
      K.unclipRect();
      K.clipRect(315,171,213,242);
      K.sprite("mask11",101,171,"rgb_00ffff");
      K.unclipRect();
      K.sprite("mask14",302,84,"rgb_ffffff");
      K.clipRect(331,221,220,187);
      K.sprite("mask15",331,221,"rgb_de201b");
      K.unclipRect();
      K.clipRect(305,214,237,202);
      K.sprite("mask15",305,27,"rgb_711418");
      K.unclipRect();
      K.clipRect(424,162,77,69);
      K.sprite("mask16",424,162,"rgb_fcd7c5");
      K.unclipRect();
      K.clipRect(316,245,212,169);
      K.sprite("mask17",316,245,"rgb_1e202c");
      K.unclipRect();
      K.clipRect(403,95,166,144);
      K.sprite("mask16",326,95,"rgb_c85d24");
      K.unclipRect();
      K.clipRect(408,285,101,38);
      K.sprite("mask18",408,285,"rgb_f64818");
      K.unclipRect();
      K.clipRect(315,234,210,177);
      K.sprite("mask17",315,65,"rgb_050712");
      K.unclipRect();
      K.clipRect(428,248,77,31);
      K.sprite("mask13",428,206,"rgb_329c4e");
      K.unclipRect();
      K.clipRect(405,297,103,36);
      K.sprite("mask18",405,259,"rgb_b53112");
      K.unclipRect();
      r4=((NTM.smooth(((mod(r0,10) + -1) * 9.5238095)) * (1 - NTM.smooth(((mod(r0,10) + -1.3) * 6.25)))) + (NTM.smooth(((mod(r0,10) + -4.9) * 9.5238095)) * (1 - NTM.smooth(((mod(r0,10) + -5.14) * 6.25)))));
      if (r4 > 0.001) {
        K.poly("p125",422.4621622,184.7216216,"SKIN",{sx:0.5608108,sy:0.5608108,ang:0,mode:0,lw:1,alpha:r4});
        K.poly("p133",422.4621622,184.7216216,"DARK",{sx:0.5608108,sy:0.5608108,ang:0,mode:2,lw:2.2,alpha:r4});
        K.poly("p125",494.1898649,173.897973,"SKIN",{sx:-0.6168919,sy:0.5608108,ang:0,mode:0,lw:1,alpha:r4});
        K.poly("p134",494.1898649,173.897973,"DARK",{sx:0.5608108,sy:0.5608108,ang:0,mode:2,lw:2.2,alpha:r4});
      }
      if (r2 > 0.001) {
        K.glow(468.5608108,261.2162162,37.0135135,"REGEN",(r2 * 0.8));
        K.glow(387.8040541,237.6621622,29.722973,"EMBER",(r2 * 0.8));
        K.glow(543.1486486,247.1959459,25.7972973,"EMBER",(r2 * 0.8));
      }
      K.xform(dx + 0,0,1);
      K.linearGrad(295,396,343,22,"GLASS","BG",{dir:'v',alpha:0.94});
      K.unclipRect();
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.stage - 4) < .01) {
      dx=layout.art[V]; K.xform(dx,0,1);
      K.clipRect(300,44,331,374);
      r4=((E.demand * ((Math.sin(r0*6.4 + 0.0) * 0.17) + 0.36)) + 0.47);
      K.poly("p135",492.1111111,50.3311627,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:0.13});
      K.poly("p135",492.1111111,50.3311627,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.6,alpha:0.79});
      K.poly("p136",492.1111111,50.3311627,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:0.72});
      K.poly("p137",465.003,50.3311627,"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:0.11});
      K.poly("p137",465.003,50.3311627,"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:1,lw:2.1,alpha:0.85});
      K.poly("p138",465.003,50.3311627,"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.35,alpha:0.66});
      K.line(333.1363333,261.9311627,359.7141111,274.1978294,"BLUE",1.6,0.44);
      K.line(335.1807778,275.2200516,361.7585556,287.4867183,"BLUE",1.6,0.44);
      K.line(337.2252222,288.5089405,363.803,300.7756072,"BLUE",1.6,0.44);
      K.poly("p139",465.003,50.3311627,"AMBER",{sx:-1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:(r4 * 0.2)});
      K.poly("p139",465.003,50.3311627,"AMBER",{sx:-1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.7,alpha:r4});
      K.glow(396.0222222,187.3089405,13,"AMBER",(r4 * 0.34));
      K.poly("p140",492.1111111,50.3311627,"AMBER",{sx:-1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:r4});
      K.line(398.0666667,187.3089405,343.8888889,152.553385,"AMBER",1.5,(r4 * 0.7));
      K.poly("p141",(((163 - ((((1 - r1) * 23) + 7) * 0.32)) * -1.0222222) + 465.003),(((((1 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((2 - r1) * 23) + 7) * 0.32)) * -1.0222222) + 465.003),(((((2 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((3 - r1) * 23) + 7) * 0.32)) * -1.0222222) + 465.003),(((((3 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((4 - r1) * 23) + 7) * 0.32)) * -1.0222222) + 465.003),(((((4 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((5 - r1) * 23) + 7) * 0.32)) * -1.0222222) + 465.003),(((((5 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p121",311.6696667,244.553385,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.58});
      K.xform(dx + (9 - (E.demand * 7)),0,1);
      K.poly("p122",311.6696667,244.553385,"SURFACE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1.5,alpha:0.91});
      K.poly("p122",311.6696667,244.553385,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.5,alpha:0.83});
      K.circle(323.6696667,244.553385,3,"AMBER",1);
      K.xform(dx + 0,0,1);
      K.poly("p137",465.003,50.3311627,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:0.11});
      K.poly("p137",465.003,50.3311627,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:2.1,alpha:0.85});
      K.poly("p138",465.003,50.3311627,"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:1.35,alpha:0.66});
      K.line(596.8696667,261.9311627,570.2918889,274.1978294,"BLUE",1.6,0.44);
      K.line(594.8252222,275.2200516,568.2474444,287.4867183,"BLUE",1.6,0.44);
      K.line(592.7807778,288.5089405,566.203,300.7756072,"BLUE",1.6,0.44);
      K.poly("p139",465.003,50.3311627,"AMBER",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:(r4 * 0.2)});
      K.poly("p139",465.003,50.3311627,"AMBER",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.7,alpha:r4});
      K.glow(588.2,187.3089405,13,"AMBER",(r4 * 0.34));
      K.poly("p140",492.1111111,50.3311627,"AMBER",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:r4});
      K.line(586.1555556,187.3089405,640.3333333,152.553385,"AMBER",1.5,(r4 * 0.7));
      K.poly("p141",(((163 - ((((1 - r1) * 23) + 7) * 0.32)) * 1.0222222) + 465.003),(((((1 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((2 - r1) * 23) + 7) * 0.32)) * 1.0222222) + 465.003),(((((2 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((3 - r1) * 23) + 7) * 0.32)) * 1.0222222) + 465.003),(((((3 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((4 - r1) * 23) + 7) * 0.32)) * 1.0222222) + 465.003),(((((4 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p141",(((163 - ((((5 - r1) * 23) + 7) * 0.32)) * 1.0222222) + 465.003),(((((5 - r1) * 23) + 199) * 1.0222222) + 50.3311627),"BLUE",{sx:1.0222222,sy:1.0222222,ang:0,mode:2,lw:2,alpha:((E.speedFrac * 0.24) + 0.52)});
      K.poly("p121",618.3363333,244.553385,"BLUE",{sx:-1,sy:1,ang:0,mode:0,lw:1,alpha:0.58});
      K.xform(dx + ((9 - (E.demand * 7)) * -1),0,1);
      K.poly("p122",618.3363333,244.553385,"SURFACE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:0,lw:1.5,alpha:0.91});
      K.poly("p122",618.3363333,244.553385,"BLUE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.5,alpha:0.83});
      K.circle(606.3363333,244.553385,3,"AMBER",1);
      K.xform(dx + 0,0,1);
      K.unclipRect();
      K.xform(dx + 0,0,0.065);
      K.text("F5",354.0660377,123.992,"初","BLUE",1);
      K.text("F5",354.0660377,204.992,"号","BLUE",1);
      K.text("F5",354.0660377,285.992,"機","BLUE",1);
      K.text("F7",616.9127358,267.992,"01","AMBER",1);
      K.xform(dx + 0,0,1);
      K.clipRect(289,44,354,374.0);
      // portrait_4
      K.glow(487.0,218.96,(((Math.min(1.0,Math.max(((E.shift + -0.78) * 4.5454545),0.0)) * 0.7) + 0.3) * 199.68),"BLUE",0.24);
      r4=NTM.smooth((0.5 - (Math.sin(r0*1.6534698 + 1.5707963) * 0.5)));
      r5=((r4 * 0.62) + (E.demand * 0.38));
      K.xform(dx + 0,Math.floor(((((((r5 * 0.035) + -0.008) * 531) + (r5 * 4)) * 0.4363636) + 0.5)),1);
      K.clipRect(392,53,205,381);
      K.sprite("mask19",392,53,"rgb_ffffff");
      K.unclipRect();
      K.clipRect(400,55,193,265);
      K.sprite("mask20",400,55,"rgb_ffff00");
      K.unclipRect();
      K.clipRect(392,79,205,355);
      K.sprite("mask21",392,79,"rgb_0000ff");
      K.unclipRect();
      K.clipRect(446,78,129,243);
      K.sprite("mask22",446,78,"rgb_ff00ff");
      K.unclipRect();
      K.clipRect(396,79,198,284);
      K.sprite("mask20",203,79,"rgb_00ff00");
      K.unclipRect();
      K.clipRect(392,79,205,355);
      K.sprite("mask21",187,79,"rgb_00ffff");
      K.unclipRect();
      K.clipRect(444,54,143,267);
      K.sprite("mask22",315,54,"rgb_ff0000");
      K.unclipRect();
      K.clipRect(392,53,205,381);
      K.sprite("mask19",187,53,"rgb_000000");
      K.unclipRect();
      K.clipRect(483,281,61,87);
      K.sprite("mask23",483,281,"rgb_3e60a0");
      K.unclipRect();
      K.clipRect(406,317,175,117);
      K.sprite("mask24",406,317,"rgb_222c40");
      K.unclipRect();
      K.clipRect(453,355,130,79);
      K.sprite("mask24",453,238,"rgb_273144");
      K.unclipRect();
      K.clipRect(469,117,69,45);
      K.sprite("mask23",469,30,"rgb_fee0c7");
      K.unclipRect();
      r5=Math.min(1.0,Math.max((NTM.smooth(((E.demand + -0.55) * 2.2222222)) + r2),0.0));
      r4=(((r4 * 0.14) + 0.14) * ((E.demand * 0.52) + 0.48));
      K.circle(492.76,131.9054545,1.6145455,"white4",(r5 * 0.8));
      K.circle(535.6109091,134.7418182,1.44,"white4",(r5 * 0.8));
      K.glow(517.5454545,297.4181818,(((r2 * 33) + 36) * 0.4363636),"BLUE",(r4 + (r2 * 0.68)));
      K.glow(517.5454545,296.1090909,(((r2 * 6) + 19) * 0.4363636),"AMBER",((r4 + (r5 * 0.22)) + (r2 * 0.45)));
      K.glow(480.8909091,96.2545455,7.4181818,"BLUE",(r4 + (r5 * 0.3)));
      K.glow(563.8,101.0545455,7.4181818,"AMBER",(r4 + (r5 * 0.26)));
      K.xform(dx + 0,0,1);
      K.linearGrad(295,372,343,46,"GLASS","BG",{dir:'v',alpha:0.94});
      K.unclipRect();
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.stage - 5) < .01) {
      dx=layout.art[V]; K.xform(dx,0,1);
      K.clipRect(300,44,331,374);
      r4=((Math.min(1.0,Math.max(((E.speedFrac * 0.35) + (Math.min(1.0,Math.max((E.demand + r3),0.0)) * 0.65)),0.0)) * 0.38) + 0.62);
      r5=((Math.sin(r0*2.7 + 0.0) * 1.7) * r4);
      K.poly("p142",0,0,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.77});
      K.poly("p142",0,0,"PURPLE",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.62});
      K.poly("p143",0,0,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:1.3,alpha:0.48});
      K.poly("p144",0,0,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.77});
      K.poly("p144",0,0,"PURPLE",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.62});
      K.poly("p145",0,0,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:1.3,alpha:0.48});
      K.poly("p121",318.8252222,(204.6867183 - r5),"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.58});
      K.xform(dx + 9,0,1);
      K.poly("p122",318.8252222,(204.6867183 - r5),"SURFACE",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1.5,alpha:0.91});
      K.poly("p122",318.8252222,(204.6867183 - r5),"PURPLE",{sx:1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.5,alpha:0.83});
      K.circle(330.8252222,(204.6867183 - r5),3,"risk5",1);
      K.xform(dx + 0,0,1);
      K.poly("p121",607.0918889,(235.353385 - (r5 * -1)),"PURPLE",{sx:-1,sy:1,ang:0,mode:0,lw:1,alpha:0.58});
      K.xform(dx + -6,0,1);
      K.poly("p122",607.0918889,(235.353385 - (r5 * -1)),"SURFACE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:0,lw:1.5,alpha:0.91});
      K.poly("p122",607.0918889,(235.353385 - (r5 * -1)),"PURPLE",{sx:-1.0222222,sy:1.0222222,ang:0,mode:1,lw:1.5,alpha:0.83});
      K.circle(595.0918889,(235.353385 - (r5 * -1)),3,"risk5",1);
      K.xform(dx + 0,0,1);
      K.poly("p146",465.003,50.3311627,"LIME",{sx:1.0222222,sy:1.0222222,ang:0,mode:0,lw:1,alpha:0.75});
      K.unclipRect();
      K.xform(dx + 0,0,0.065);
      K.text("F5",311.5660377,123.992,"初","PURPLE",1);
      K.text("F5",311.5660377,204.992,"号","PURPLE",1);
      K.text("F5",311.5660377,285.992,"機","PURPLE",1);
      K.text("F7",574.4127358,267.992,"01","LIME",1);
      K.xform(dx + 0,0,1);
      K.clipRect(0,44,854,374.0);
      // portrait_5
      K.glow(444.5,214.72,(((Math.min(1.0,Math.max(((E.shift + -0.78) * 4.5454545),0.0)) * 0.7) + 0.3) * 137.94),"PURPLE",0.24);
      // x1_impact
      K.linearGrad(0,286,854,132,"HORIZON","STONE",{dir:'v',alpha:0.43});
      if (E.shift >= 0.82) {
        K.glow(405.96,386.3383333,60.0,"VIOLET",0.29);
        K.poly("p147",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p148",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p149",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p150",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p151",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p152",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p153",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p154",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p155",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p156",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p157",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p158",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p159",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p160",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p161",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p162",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p163",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p164",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p165",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.94});
        K.poly("p166",405.96,385.5383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:1.2,alpha:0.59});
        K.poly("p167",405.96,387.6383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p168",405.96,386.3383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p168",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p169",405.96,386.3383333,"STONE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p169",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p170",405.96,386.3383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p170",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p171",405.96,386.3383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p171",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p172",405.96,386.3383333,"STONE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p172",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p173",405.96,386.3383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p173",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p174",405.96,386.3383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p174",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p175",405.96,386.3383333,"STONE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p175",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p176",405.96,386.3383333,"STONE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p176",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p177",405.96,386.3383333,"ROCK",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p177",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p178",405.96,386.3383333,"STONE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p178",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p179",405.96,386.3383333,"SHADE",{sx:0.9595506,sy:0.7363178,ang:0,mode:0,lw:1,alpha:0.9});
        K.poly("p179",405.96,386.3383333,"DEEP",{sx:0.9595506,sy:0.7363178,ang:0,mode:1,lw:1,alpha:0.82});
        K.glow(463.8383333,311.7216667,43.2,"VIOLET",0.2088);
        K.poly("p180",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.6768});
        K.poly("p181",463.8383333,310.9216667,"ROCK",{sx:0.6908764,sy:0.6534,ang:0,mode:2,lw:1.2,alpha:0.4248});
        K.poly("p182",463.8383333,313.0216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p183",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.6768});
        K.poly("p184",463.8383333,310.9216667,"ROCK",{sx:0.6908764,sy:0.6534,ang:0,mode:2,lw:1.2,alpha:0.4248});
        K.poly("p185",463.8383333,313.0216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p186",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.6768});
        K.poly("p187",463.8383333,310.9216667,"ROCK",{sx:0.6908764,sy:0.6534,ang:0,mode:2,lw:1.2,alpha:0.4248});
        K.poly("p188",463.8383333,313.0216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:2,lw:2.5,alpha:0.94});
        K.poly("p189",463.8383333,311.7216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p189",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p190",463.8383333,311.7216667,"STONE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p190",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p191",463.8383333,311.7216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p191",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p192",463.8383333,311.7216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p192",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p193",463.8383333,311.7216667,"STONE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p193",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p194",463.8383333,311.7216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p194",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p195",463.8383333,311.7216667,"ROCK",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p195",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p196",463.8383333,311.7216667,"STONE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p196",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p197",463.8383333,311.7216667,"STONE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p197",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p198",463.8383333,311.7216667,"ROCK",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p198",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p199",463.8383333,311.7216667,"STONE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p199",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p200",463.8383333,311.7216667,"SHADE",{sx:0.6908764,sy:0.6534,ang:0,mode:0,lw:1,alpha:0.648});
        K.poly("p200",463.8383333,311.7216667,"DEEP",{sx:0.6908764,sy:0.6534,ang:0,mode:1,lw:1,alpha:0.82});
        K.poly("p201",0,0,"DEEP",{sx:1,sy:1,ang:0,mode:2,lw:7,alpha:1});
        K.poly("p202",0,0,"ROCK",{sx:1,sy:1,ang:0,mode:2,lw:2,alpha:1});
      }
      K.xform(dx + 0,0,1);
      K.sprite("mask25",315,57,"rgb_ffffff");
      K.sprite("mask26",316,57,"rgb_ffff00");
      K.sprite("mask27",316,61,"rgb_0000ff");
      K.sprite("mask28",316,57,"rgb_ff00ff");
      K.sprite("mask29",316,65,"rgb_00ff00");
      K.clipRect(320,122,226,230);
      K.sprite("mask30",320,122,"rgb_00ffff");
      K.unclipRect();
      K.sprite("mask31",316,57,"rgb_ff0000");
      K.sprite("mask32",315,57,"rgb_000000");
      K.clipRect(317,129,241,255);
      K.sprite("mask30",91,129,"rgb_0e0c0d");
      K.unclipRect();
      K.clipRect(425,64,34,85);
      K.sprite("mask33",425,64,"rgb_302f37");
      K.unclipRect();
      K.clipRect(343,164,98,202);
      K.sprite("mask34",343,164,"rgb_302e37");
      K.unclipRect();
      K.clipRect(342,236,159,127);
      K.sprite("mask35",342,236,"rgb_9b64db");
      K.unclipRect();
      K.clipRect(364,184,144,100);
      K.sprite("mask35",364,57,"rgb_542f7b");
      K.unclipRect();
      K.clipRect(377,143,176,183);
      K.sprite("mask34",279,143,"rgb_351f49");
      K.unclipRect();
      K.clipRect(370,170,88,81);
      K.sprite("mask33",336,170,"rgb_3a8b0c");
      K.unclipRect();
      K.xform(dx + 0,0,1);
      r4=((Math.min(1.0,Math.max(((E.speedFrac * 0.35) + (Math.min(1.0,Math.max((E.demand + E.regen),0.0)) * 0.65)),0.0)) * 0.38) + 0.62);
      r5=((((((r4 * ((Math.sin(r0*4.2 + 0.0) * 0.15) + 0.73)) * (1 - r2)) + r2) * 0.55) + 0.65) * 12.88408);
      K.glow(406.99,58.2266667,(r5 * 0.68),"HOT",0.86);
      K.poly("p203",406.99,58.2266667,"PEACH",{sx:(r5 * 0.015625),sy:(r5 * 0.015625),ang:0,mode:0,lw:1,alpha:1});
      K.poly("p204",406.99,58.2266667,"PEACH",{sx:(r5 * 0.015625),sy:(r5 * 0.015625),ang:0,mode:0,lw:1,alpha:1});
      K.circle(406.99,58.2266667,(r5 * 0.041),"white6",1);
      r0=E.face;
      r1=(NTM.smooth(((r0 + -2.36) * 12.5)) * (1 - NTM.smooth(((r0 + -2.46) * 3.3333333))));
      r2=(Math.sin(Math.min(0.38,Math.max((r0 + -2.36),0))*106.8141502 + 0.0) * (1 - NTM.smooth(((r0 + -2.36) * 2.6315789))));
      r3=((NTM.smooth(((r0 + -0.18) * 0.6756757)) * (1 - NTM.smooth(((r0 + -2.65) * 0.9345794)))) - (r1 * 0.17));
      r4=(NTM.smooth(((r0 + -0.52) * 0.6451613)) * (1 - NTM.smooth(((r0 + -2.66) * 1.3157895))));
      r5=((((r3 * 0.65) - (r1 * 0.3)) + (r2 * 0.12)) * 0.0174533);
      if (r4 > 0.01) {
        K.xform(dx + (r3 * -0.1411667),(((r3 * -3.7) + (r1 * 0.65)) * 0.4033333),1);
        K.poly("p205",413,185,"DARK",{sx:1,sy:r4,ang:0,mode:0,lw:1,alpha:1});
        K.line(406,186,418,187,"PEACH",1.6,r4);
        K.glow(410,188,12,"HOT",(r4 * 0.55));
      }
      K.xform(dx + (r3 * -0.1411667),(((r3 * -3.7) + (r1 * 0.65)) * 0.4033333),1);
      K.spriteRot("mask36",407.775,155.0266667,"rgb_000000",{ang:r5,pivX:-0.7250000000000085,pivY:-0.9733333333333292,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask37",407.775,155.0266667,"rgb_ff0000",{ang:r5,pivX:-0.7250000000000085,pivY:-8.97333333333333,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask38",407.775,155.0266667,"rgb_ffff00",{ang:r5,pivX:-0.7250000000000085,pivY:-21.97333333333333,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask39",407.775,155.0266667,"rgb_0000ff",{ang:r5,pivX:-0.22500000000000853,pivY:-1.4733333333333292,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask40",407.775,155.0266667,"rgb_ff00ff",{ang:r5,pivX:-0.22500000000000853,pivY:-1.4733333333333292,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask41",407.775,155.0266667,"rgb_00ff00",{ang:r5,pivX:-0.7250000000000085,pivY:-21.97333333333333,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask42",407.775,155.0266667,"rgb_00ffff",{ang:r5,pivX:7.2749999999999915,pivY:-0.47333333333332916,sx:1,sy:(1 - (r3 * 0.044))});
      K.spriteRot("mask43",407.775,155.0266667,"rgb_ffffff",{ang:r5,pivX:-0.7250000000000085,pivY:-0.9733333333333292,sx:1,sy:(1 - (r3 * 0.044))});
      K.glow(403.3786667,(179.025 - (r3 * 1.4)),(((r3 * 0.35) + 0.7) * 11),"AMBER",(((r3 * 0.45) + 0.3) + (E.burst * 0.25)));
      K.glow(420.722,(177.1293333 - (r3 * 1.4)),(((r3 * 0.35) + 0.7) * 9),"AMBER",(((r3 * 0.45) + 0.3) + (E.burst * 0.25)));
      K.xform(dx + ((((r3 * -0.1411667) + ((((r4 * 1.1) + 37.0) * 0.4033333) * Math.sin(r5*1.0 + 1.5707963))) - (((((((r4 * 20) + 76.2) + (r1 * 0.55)) + (r2 * 1.25)) * 0.4033333) * (1 - (r3 * 0.044))) * Math.sin(r5*1.0 + 0.0))) + -14.9233333),((((((r3 * -3.7) + (r1 * 0.65)) * 0.4033333) + ((((r4 * 1.1) + 37.0) * 0.4033333) * Math.sin(r5*1.0 + 0.0))) + (((((((r4 * 20) + 76.2) + (r1 * 0.55)) + (r2 * 1.25)) * 0.4033333) * (1 - (r3 * 0.044))) * Math.sin(r5*1.0 + 1.5707963))) + -30.734),1);
      r5=(r5 - (((r4 * 1.25) + (r2 * 0.24)) * 0.0174533));
      r1=(1 - (r4 * 0.035));
      r2=((r1 * (1 - (r3 * 0.044))) * (1 - (r4 * 0.07)));
      K.spriteRot("mask44",422.6983333,185.7606667,"rgb_000000",{ang:r5,pivX:11.198333333333323,pivY:-16.23933333333335,sx:r1,sy:r2});
      K.spriteRot("mask45",422.6983333,185.7606667,"rgb_ff0000",{ang:r5,pivX:11.198333333333323,pivY:-15.739333333333349,sx:r1,sy:r2});
      K.spriteRot("mask46",422.6983333,185.7606667,"rgb_ffff00",{ang:r5,pivX:6.1983333333333235,pivY:-26.23933333333335,sx:r1,sy:r2});
      K.spriteRot("mask47",422.6983333,185.7606667,"rgb_0000ff",{ang:r5,pivX:11.198333333333323,pivY:-13.739333333333349,sx:r1,sy:r2});
      K.spriteRot("mask48",422.6983333,185.7606667,"rgb_ff00ff",{ang:r5,pivX:8.198333333333323,pivY:-16.73933333333335,sx:r1,sy:r2});
      K.spriteRot("mask49",422.6983333,185.7606667,"rgb_00ff00",{ang:r5,pivX:6.1983333333333235,pivY:-26.23933333333335,sx:r1,sy:r2});
      K.spriteRot("mask50",422.6983333,185.7606667,"rgb_00ffff",{ang:r5,pivX:11.198333333333323,pivY:-13.739333333333349,sx:r1,sy:r2});
      K.spriteRot("mask51",422.6983333,185.7606667,"rgb_ffffff",{ang:r5,pivX:11.198333333333323,pivY:-16.23933333333335,sx:r1,sy:r2});
      K.xform(dx + 0,0,1);
      if ((r0 + -2.36) > 0) {
        if ((r0 + -2.36) < 1.45) {
          r1=((r0 + -2.36) * 1.0416667);
          if (r1 > 0) {
            if (r1 < 1) {
              r2=(NTM.smooth((r1 * 22.2222222)) * (1 - NTM.smooth(((r1 + -0.6) * 2.5))));
              r3=((NTM.eo4((r1 * 0.92)) * 0.72) + (r1 * 0.28));
              r4=((r1 * 74.0) + 34.0);
              r5=((r3 * 648.3241165) + (r4 * 0.33));
              K.poly("p206",410,188,"ICE",{sx:(((r5 - (r4 * 0.57)) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 - (r4 * 0.57)) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:27.88,alpha:(r2 * 0.15)});
              K.poly("p206",410,188,"PURPLE",{sx:(((r5 + -5) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + -5) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.2,alpha:(r2 * 0.42)});
              K.poly("p206",410,188,"LIME",{sx:(((r5 + 4) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + 4) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:1.55,alpha:(r2 * 0.32)});
              K.poly("p206",410,188,"white5",{sx:((r5 * 0.015625) * (1.04 - (r3 * 0.04))),sy:((r5 * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.65,alpha:(r2 * 0.78)});
              K.poly("p207",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p208",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.2585508)});
              K.poly("p209",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.476863)});
              K.poly("p210",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.4955726)});
              K.poly("p211",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.2962411)});
              K.poly("p212",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p213",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
            }
          }
          r1=((r0 + -2.48) * 1.0204082);
          if (r1 > 0) {
            if (r1 < 1) {
              r2=((NTM.smooth((r1 * 22.2222222)) * 0.78) * (1 - NTM.smooth(((r1 + -0.6) * 2.5))));
              r3=((NTM.eo4(r1) * 0.64) + (r1 * 0.36));
              r4=((r1 * 58.0) + 26.0);
              r5=((r3 * 637.6958523) + (r4 * 0.33));
              K.poly("p214",410,188,"ICE",{sx:(((r5 - (r4 * 0.57)) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 - (r4 * 0.57)) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:21.32,alpha:(r2 * 0.15)});
              K.poly("p214",410,188,"PURPLE",{sx:(((r5 + -5) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + -5) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.2,alpha:(r2 * 0.42)});
              K.poly("p214",410,188,"LIME",{sx:(((r5 + 4) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + 4) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:1.55,alpha:(r2 * 0.32)});
              K.poly("p214",410,188,"white5",{sx:((r5 * 0.015625) * (1.04 - (r3 * 0.04))),sy:((r5 * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.65,alpha:(r2 * 0.78)});
              K.poly("p215",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p216",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.3693765)});
              K.poly("p217",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.5123359)});
              K.poly("p218",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.4273566)});
              K.poly("p219",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p220",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p221",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
            }
          }
          r1=((r0 + -2.62) * 0.9803922);
          if (r1 > 0) {
            if (r1 < 1) {
              r2=((NTM.smooth((r1 * 22.2222222)) * 0.57) * (1 - NTM.smooth(((r1 + -0.6) * 2.5))));
              r3=((NTM.eo4(r1) * 0.55) + (r1 * 0.45));
              r4=((r1 * 44.0) + 20.0);
              r5=((r3 * 627.0675881) + (r4 * 0.33));
              K.poly("p222",410,188,"ICE",{sx:(((r5 - (r4 * 0.57)) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 - (r4 * 0.57)) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:16.4,alpha:(r2 * 0.15)});
              K.poly("p222",410,188,"PURPLE",{sx:(((r5 + -5) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + -5) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.2,alpha:(r2 * 0.42)});
              K.poly("p222",410,188,"LIME",{sx:(((r5 + 4) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + 4) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:1.55,alpha:(r2 * 0.32)});
              K.poly("p222",410,188,"white5",{sx:((r5 * 0.015625) * (1.04 - (r3 * 0.04))),sy:((r5 * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.65,alpha:(r2 * 0.78)});
              K.poly("p223",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p224",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.4519959)});
              K.poly("p225",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.5078692)});
              K.poly("p226",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.3356587)});
              K.poly("p227",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p228",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p229",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
            }
          }
          r1=((r0 + -2.78) * 0.9708738);
          if (r1 > 0) {
            if (r1 < 1) {
              r2=((NTM.smooth((r1 * 22.2222222)) * 0.4) * (1 - NTM.smooth(((r1 + -0.6) * 2.5))));
              r3=((NTM.eo4(r1) * 0.46) + (r1 * 0.54));
              r4=((r1 * 31.0) + 15.0);
              r5=((r3 * 616.4393239) + (r4 * 0.33));
              K.poly("p230",410,188,"ICE",{sx:(((r5 - (r4 * 0.57)) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 - (r4 * 0.57)) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:12.299999999999999,alpha:(r2 * 0.15)});
              K.poly("p230",410,188,"PURPLE",{sx:(((r5 + -5) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + -5) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.2,alpha:(r2 * 0.42)});
              K.poly("p230",410,188,"LIME",{sx:(((r5 + 4) * 0.015625) * (1.04 - (r3 * 0.04))),sy:(((r5 + 4) * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:1.55,alpha:(r2 * 0.32)});
              K.poly("p230",410,188,"white5",{sx:((r5 * 0.015625) * (1.04 - (r3 * 0.04))),sy:((r5 * 0.015625) * ((r3 * 0.06) + 0.94)),ang:0,mode:1,lw:2.65,alpha:(r2 * 0.78)});
              K.poly("p231",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.3334536)});
              K.poly("p232",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.5117095)});
              K.poly("p233",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.4567338)});
              K.poly("p234",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p235",410,188,"white5",{sx:((r5 - (r4 * 0.32)) * 0.015625),sy:((r5 - (r4 * 0.32)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p236",410,188,"white5",{sx:((r5 - (r4 * 0.44)) * 0.015625),sy:((r5 - (r4 * 0.44)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
              K.poly("p237",410,188,"white5",{sx:((r5 - (r4 * 0.2)) * 0.015625),sy:((r5 - (r4 * 0.2)) * 0.015625),ang:0,mode:2,lw:1.9,alpha:(r2 * 0.22)});
            }
          }
          K.glow(409,186,24,"MINT",(1 - Math.min(1.0,Math.max(((r0 + -2.36) * 2.6315789),0.0))));
        }
      }
      K.unclipRect();
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.stage - 6) < .01) {
      const drawSection = (function drawSection() {
        dx=layout.art[V]; K.xform(dx,0,1);
        K.clipRect(300,44,331,374);
        r4=((Math.min(1.0,Math.max(((E.speedFrac * 0.35) + (Math.min(1.0,Math.max((E.demand + r3),0.0)) * 0.65)),0.0)) * 0.38) + 0.62);
        K.poly("p238",0,0,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.77});
        K.poly("p238",0,0,"RED",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.62});
        K.poly("p239",0,0,"RED",{sx:1,sy:1,ang:0,mode:2,lw:1.3,alpha:0.48});
        K.poly("p240",0,0,"BG",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.77});
        K.poly("p240",0,0,"RED",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.62});
        K.poly("p241",0,0,"RED",{sx:1,sy:1,ang:0,mode:2,lw:1.3,alpha:0.48});
        r5=(((Math.sin(r0*3.8 + 0.0) * 3.8) + (Math.sin(r0*29 + 0) * 0.65)) * r4);
        K.xform(dx + (r5 * 0.8678192),(r5 * -0.4968801),1);
        K.poly("p242",348.4696667,85.0867183,"risk6",{sx:1,sy:1,ang:-0.52,mode:0,lw:1,alpha:0.65});
        K.poly("p243",348.4696667,85.0867183,"DEEP",{sx:1,sy:1,ang:-0.52,mode:0,lw:2,alpha:0.97});
        K.poly("p243",348.4696667,85.0867183,"risk6",{sx:1,sy:1,ang:-0.52,mode:1,lw:2,alpha:0.97});
        K.poly("p244",348.4696667,85.0867183,"REGEN",{sx:1,sy:1,ang:-0.52,mode:0,lw:1,alpha:1});
        K.poly("p245",348.4696667,85.0867183,"risk6",{sx:1,sy:1,ang:-0.52,mode:2,lw:1.5,alpha:1});
        K.poly("p246",348.4696667,85.0867183,"risk6",{sx:1,sy:1,ang:-0.52,mode:2,lw:1.5,alpha:1});
        K.poly("p247",348.4696667,85.0867183,"risk6",{sx:1,sy:1,ang:-0.52,mode:2,lw:1.5,alpha:1});
        K.xform(dx + 0,0,1);
        r5=(((Math.sin(r0*3.8 + 2.1) * 3.8) + (Math.sin(r0*29 + 1) * 0.65)) * r4);
        K.xform(dx + (r5 * 0.9047517),(r5 * 0.4259395),1);
        K.poly("p242",594.8252222,79.9756072,"risk6",{sx:1,sy:1,ang:0.44,mode:0,lw:1,alpha:0.65});
        K.poly("p243",594.8252222,79.9756072,"DEEP",{sx:1,sy:1,ang:0.44,mode:0,lw:2,alpha:0.97});
        K.poly("p243",594.8252222,79.9756072,"risk6",{sx:1,sy:1,ang:0.44,mode:1,lw:2,alpha:0.97});
        K.poly("p244",594.8252222,79.9756072,"REGEN",{sx:1,sy:1,ang:0.44,mode:0,lw:1,alpha:1});
        K.poly("p245",594.8252222,79.9756072,"risk6",{sx:1,sy:1,ang:0.44,mode:2,lw:1.5,alpha:1});
        K.poly("p246",594.8252222,79.9756072,"risk6",{sx:1,sy:1,ang:0.44,mode:2,lw:1.5,alpha:1});
        K.poly("p247",594.8252222,79.9756072,"risk6",{sx:1,sy:1,ang:0.44,mode:2,lw:1.5,alpha:1});
        K.xform(dx + 0,0,1);
        r5=(((Math.sin(r0*3.8 + 4.2) * 3.8) + (Math.sin(r0*29 + 2) * 0.65)) * r4);
        K.xform(dx + (r5 * 0.96639),(r5 * -0.2570806),1);
        K.poly("p242",334.1585556,294.6422738,"risk6",{sx:1,sy:1,ang:-0.26,mode:0,lw:1,alpha:0.65});
        K.poly("p243",334.1585556,294.6422738,"DEEP",{sx:1,sy:1,ang:-0.26,mode:0,lw:2,alpha:0.97});
        K.poly("p243",334.1585556,294.6422738,"risk6",{sx:1,sy:1,ang:-0.26,mode:1,lw:2,alpha:0.97});
        K.poly("p244",334.1585556,294.6422738,"REGEN",{sx:1,sy:1,ang:-0.26,mode:0,lw:1,alpha:1});
        K.poly("p245",334.1585556,294.6422738,"risk6",{sx:1,sy:1,ang:-0.26,mode:2,lw:1.5,alpha:1});
        K.poly("p246",334.1585556,294.6422738,"risk6",{sx:1,sy:1,ang:-0.26,mode:2,lw:1.5,alpha:1});
        K.poly("p247",334.1585556,294.6422738,"risk6",{sx:1,sy:1,ang:-0.26,mode:2,lw:1.5,alpha:1});
        K.xform(dx + 0,0,1);
        r5=(((Math.sin(r0*3.8 + 6.3) * 3.8) + (Math.sin(r0*29 + 3) * 0.65)) * r4);
        K.xform(dx + (r5 * 0.9610554),(r5 * 0.2763556),1);
        K.poly("p242",605.0474444,149.4867183,"risk6",{sx:1,sy:1,ang:0.28,mode:0,lw:1,alpha:0.65});
        K.poly("p243",605.0474444,149.4867183,"DEEP",{sx:1,sy:1,ang:0.28,mode:0,lw:2,alpha:0.97});
        K.poly("p243",605.0474444,149.4867183,"risk6",{sx:1,sy:1,ang:0.28,mode:1,lw:2,alpha:0.97});
        K.poly("p244",605.0474444,149.4867183,"REGEN",{sx:1,sy:1,ang:0.28,mode:0,lw:1,alpha:1});
        K.poly("p245",605.0474444,149.4867183,"risk6",{sx:1,sy:1,ang:0.28,mode:2,lw:1.5,alpha:1});
        K.poly("p246",605.0474444,149.4867183,"risk6",{sx:1,sy:1,ang:0.28,mode:2,lw:1.5,alpha:1});
        K.poly("p247",605.0474444,149.4867183,"risk6",{sx:1,sy:1,ang:0.28,mode:2,lw:1.5,alpha:1});
        K.xform(dx + 0,0,1);
        r5=(((Math.sin(r0*3.8 + 8.4) * 3.8) + (Math.sin(r0*29 + 4) * 0.65)) * r4);
        K.xform(dx + (r5 * 0.9089657),(r5 * -0.4168708),1);
        K.poly("p242",593.803,350.8644961,"risk6",{sx:1,sy:1,ang:-0.43,mode:0,lw:1,alpha:0.65});
        K.poly("p243",593.803,350.8644961,"DEEP",{sx:1,sy:1,ang:-0.43,mode:0,lw:2,alpha:0.97});
        K.poly("p243",593.803,350.8644961,"risk6",{sx:1,sy:1,ang:-0.43,mode:1,lw:2,alpha:0.97});
        K.poly("p244",593.803,350.8644961,"REGEN",{sx:1,sy:1,ang:-0.43,mode:0,lw:1,alpha:1});
        K.poly("p245",593.803,350.8644961,"risk6",{sx:1,sy:1,ang:-0.43,mode:2,lw:1.5,alpha:1});
        K.poly("p246",593.803,350.8644961,"risk6",{sx:1,sy:1,ang:-0.43,mode:2,lw:1.5,alpha:1});
        K.poly("p247",593.803,350.8644961,"risk6",{sx:1,sy:1,ang:-0.43,mode:2,lw:1.5,alpha:1});
        K.xform(dx + 0,0,1);
        r5=(r4 * ((Math.sin(r0*29 + 0.0) * 0.29) + 0.68));
        K.path([{op:"M",x:310.6474444,y:((((((Math.sin(r0*25 + 0) * 3.6) + 7) * -1) + 96.0) * 1.0222222) + 50.3311627)},{op:"L",x:323.9363333,y:((((Math.sin(r0*25 + 1) * 3.6) + 105.6) * 1.0222222) + 50.3311627)},{op:"L",x:337.2252222,y:((((((Math.sin(r0*25 + 2) * 3.6) + 7) * -1) + 101.2) * 1.0222222) + 50.3311627)},{op:"L",x:350.5141111,y:((((Math.sin(r0*25 + 3) * 3.6) + 110.8) * 1.0222222) + 50.3311627)},{op:"L",x:363.803,y:((((((Math.sin(r0*25 + 4) * 3.6) + 7) * -1) + 106.4) * 1.0222222) + 50.3311627)},{op:"L",x:377.0918889,y:((((Math.sin(r0*25 + 5) * 3.6) + 116.0) * 1.0222222) + 50.3311627)},{op:"L",x:390.3807778,y:((((((Math.sin(r0*25 + 6) * 3.6) + 7) * -1) + 111.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:5.4177778,alpha:(r5 * 0.31),fill:false});
        K.path([{op:"M",x:310.6474444,y:((((((Math.sin(r0*25 + 0) * 3.6) + 7) * -1) + 96.0) * 1.0222222) + 50.3311627)},{op:"L",x:323.9363333,y:((((Math.sin(r0*25 + 1) * 3.6) + 105.6) * 1.0222222) + 50.3311627)},{op:"L",x:337.2252222,y:((((((Math.sin(r0*25 + 2) * 3.6) + 7) * -1) + 101.2) * 1.0222222) + 50.3311627)},{op:"L",x:350.5141111,y:((((Math.sin(r0*25 + 3) * 3.6) + 110.8) * 1.0222222) + 50.3311627)},{op:"L",x:363.803,y:((((((Math.sin(r0*25 + 4) * 3.6) + 7) * -1) + 106.4) * 1.0222222) + 50.3311627)},{op:"L",x:377.0918889,y:((((Math.sin(r0*25 + 5) * 3.6) + 116.0) * 1.0222222) + 50.3311627)},{op:"L",x:390.3807778,y:((((((Math.sin(r0*25 + 6) * 3.6) + 7) * -1) + 111.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:2.2488889,alpha:r5,fill:false});
        r5=(r4 * ((Math.sin(r0*29 + 2.3) * 0.29) + 0.68));
        K.path([{op:"M",x:619.3585556,y:((((((Math.sin(r0*25 + 1) * 3.6) + 7) * -1) + 152.0) * 1.0222222) + 50.3311627)},{op:"L",x:606.0696667,y:((((Math.sin(r0*25 + 2) * 3.6) + 161.6) * 1.0222222) + 50.3311627)},{op:"L",x:592.7807778,y:((((((Math.sin(r0*25 + 3) * 3.6) + 7) * -1) + 157.2) * 1.0222222) + 50.3311627)},{op:"L",x:579.4918889,y:((((Math.sin(r0*25 + 4) * 3.6) + 166.8) * 1.0222222) + 50.3311627)},{op:"L",x:566.203,y:((((((Math.sin(r0*25 + 5) * 3.6) + 7) * -1) + 162.4) * 1.0222222) + 50.3311627)},{op:"L",x:552.9141111,y:((((Math.sin(r0*25 + 6) * 3.6) + 172.0) * 1.0222222) + 50.3311627)},{op:"L",x:539.6252222,y:((((((Math.sin(r0*25 + 7) * 3.6) + 7) * -1) + 167.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:5.4177778,alpha:(r5 * 0.31),fill:false});
        K.path([{op:"M",x:619.3585556,y:((((((Math.sin(r0*25 + 1) * 3.6) + 7) * -1) + 152.0) * 1.0222222) + 50.3311627)},{op:"L",x:606.0696667,y:((((Math.sin(r0*25 + 2) * 3.6) + 161.6) * 1.0222222) + 50.3311627)},{op:"L",x:592.7807778,y:((((((Math.sin(r0*25 + 3) * 3.6) + 7) * -1) + 157.2) * 1.0222222) + 50.3311627)},{op:"L",x:579.4918889,y:((((Math.sin(r0*25 + 4) * 3.6) + 166.8) * 1.0222222) + 50.3311627)},{op:"L",x:566.203,y:((((((Math.sin(r0*25 + 5) * 3.6) + 7) * -1) + 162.4) * 1.0222222) + 50.3311627)},{op:"L",x:552.9141111,y:((((Math.sin(r0*25 + 6) * 3.6) + 172.0) * 1.0222222) + 50.3311627)},{op:"L",x:539.6252222,y:((((((Math.sin(r0*25 + 7) * 3.6) + 7) * -1) + 167.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:2.2488889,alpha:r5,fill:false});
        r5=(r4 * ((Math.sin(r0*29 + 4.6) * 0.29) + 0.68));
        K.path([{op:"M",x:310.6474444,y:((((((Math.sin(r0*25 + 2) * 3.6) + 7) * -1) + 208.0) * 1.0222222) + 50.3311627)},{op:"L",x:323.9363333,y:((((Math.sin(r0*25 + 3) * 3.6) + 217.6) * 1.0222222) + 50.3311627)},{op:"L",x:337.2252222,y:((((((Math.sin(r0*25 + 4) * 3.6) + 7) * -1) + 213.2) * 1.0222222) + 50.3311627)},{op:"L",x:350.5141111,y:((((Math.sin(r0*25 + 5) * 3.6) + 222.8) * 1.0222222) + 50.3311627)},{op:"L",x:363.803,y:((((((Math.sin(r0*25 + 6) * 3.6) + 7) * -1) + 218.4) * 1.0222222) + 50.3311627)},{op:"L",x:377.0918889,y:((((Math.sin(r0*25 + 7) * 3.6) + 228.0) * 1.0222222) + 50.3311627)},{op:"L",x:390.3807778,y:((((((Math.sin(r0*25 + 8) * 3.6) + 7) * -1) + 223.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:5.4177778,alpha:(r5 * 0.31),fill:false});
        K.path([{op:"M",x:310.6474444,y:((((((Math.sin(r0*25 + 2) * 3.6) + 7) * -1) + 208.0) * 1.0222222) + 50.3311627)},{op:"L",x:323.9363333,y:((((Math.sin(r0*25 + 3) * 3.6) + 217.6) * 1.0222222) + 50.3311627)},{op:"L",x:337.2252222,y:((((((Math.sin(r0*25 + 4) * 3.6) + 7) * -1) + 213.2) * 1.0222222) + 50.3311627)},{op:"L",x:350.5141111,y:((((Math.sin(r0*25 + 5) * 3.6) + 222.8) * 1.0222222) + 50.3311627)},{op:"L",x:363.803,y:((((((Math.sin(r0*25 + 6) * 3.6) + 7) * -1) + 218.4) * 1.0222222) + 50.3311627)},{op:"L",x:377.0918889,y:((((Math.sin(r0*25 + 7) * 3.6) + 228.0) * 1.0222222) + 50.3311627)},{op:"L",x:390.3807778,y:((((((Math.sin(r0*25 + 8) * 3.6) + 7) * -1) + 223.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:2.2488889,alpha:r5,fill:false});
        r5=(r4 * ((Math.sin(r0*29 + 6.9) * 0.29) + 0.68));
        K.path([{op:"M",x:619.3585556,y:((((((Math.sin(r0*25 + 3) * 3.6) + 7) * -1) + 264.0) * 1.0222222) + 50.3311627)},{op:"L",x:606.0696667,y:((((Math.sin(r0*25 + 4) * 3.6) + 273.6) * 1.0222222) + 50.3311627)},{op:"L",x:592.7807778,y:((((((Math.sin(r0*25 + 5) * 3.6) + 7) * -1) + 269.2) * 1.0222222) + 50.3311627)},{op:"L",x:579.4918889,y:((((Math.sin(r0*25 + 6) * 3.6) + 278.8) * 1.0222222) + 50.3311627)},{op:"L",x:566.203,y:((((((Math.sin(r0*25 + 7) * 3.6) + 7) * -1) + 274.4) * 1.0222222) + 50.3311627)},{op:"L",x:552.9141111,y:((((Math.sin(r0*25 + 8) * 3.6) + 284.0) * 1.0222222) + 50.3311627)},{op:"L",x:539.6252222,y:((((((Math.sin(r0*25 + 9) * 3.6) + 7) * -1) + 279.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:5.4177778,alpha:(r5 * 0.31),fill:false});
        K.path([{op:"M",x:619.3585556,y:((((((Math.sin(r0*25 + 3) * 3.6) + 7) * -1) + 264.0) * 1.0222222) + 50.3311627)},{op:"L",x:606.0696667,y:((((Math.sin(r0*25 + 4) * 3.6) + 273.6) * 1.0222222) + 50.3311627)},{op:"L",x:592.7807778,y:((((((Math.sin(r0*25 + 5) * 3.6) + 7) * -1) + 269.2) * 1.0222222) + 50.3311627)},{op:"L",x:579.4918889,y:((((Math.sin(r0*25 + 6) * 3.6) + 278.8) * 1.0222222) + 50.3311627)},{op:"L",x:566.203,y:((((((Math.sin(r0*25 + 7) * 3.6) + 7) * -1) + 274.4) * 1.0222222) + 50.3311627)},{op:"L",x:552.9141111,y:((((Math.sin(r0*25 + 8) * 3.6) + 284.0) * 1.0222222) + 50.3311627)},{op:"L",x:539.6252222,y:((((((Math.sin(r0*25 + 9) * 3.6) + 7) * -1) + 279.6) * 1.0222222) + 50.3311627)}],"REGEN",{lw:2.2488889,alpha:r5,fill:false});
        K.unclipRect();
        K.xform(dx + 0,0,0.065);
        K.text("F5",354.0660377,123.992,"暴","RED",1);
        K.text("F5",354.0660377,204.992,"走","RED",1);
        K.text("F5",354.0660377,285.992,"極","RED",1);
        K.text("F7",616.9127358,267.992,"777","REGEN",1);
        K.xform(dx + 0,0,1);
        K.clipRect(289,44,354,374.0);
        // portrait_6
        K.glow(487.0,209.72,(((Math.min(1.0,Math.max(((E.shift + -0.78) * 4.5454545),0.0)) * 0.7) + 0.3) * 188.76),"RED",0.24);
        r4=(Math.min(1.0,Math.max(((0.72 - E.shift) * 1.7857143),0.0)) * 7);
        K.xform(dx + Math.floor(((r4 * Math.sin(r0*110 + 0.0)) + 0.5)),Math.floor((((Math.sin(r0*1.8479957 + 0.0) * -2.16) + (r4 * Math.sin(r0*128 + 1.5707963))) + 0.5)),1);
        K.sprite("mask52",354,52,"rgb_ffffff");
        K.sprite("mask53",357,53,"rgb_ffff00");
        K.sprite("mask54",354,132,"rgb_0000ff");
        K.sprite("mask55",354,52,"rgb_ff00ff");
        K.clipRect(357,148,192,122);
        K.sprite("mask56",357,148,"rgb_00ff00");
        K.unclipRect();
        K.clipRect(358,133,239,273);
        K.sprite("mask57",358,133,"rgb_00ffff");
        K.unclipRect();
        K.sprite("mask58",357,52,"rgb_ff0000");
        K.sprite("mask59",354,52,"rgb_000000");
        K.clipRect(467,132,103,278);
        K.sprite("mask60",467,132,"rgb_ee1e1c");
        K.unclipRect();
        K.clipRect(475,60,59,67);
        K.sprite("mask61",475,60,"rgb_8a0a0e");
        K.unclipRect();
        K.clipRect(383,88,97,56);
        K.sprite("mask62",383,88,"rgb_8b0a0f");
        K.unclipRect();
        K.clipRect(395,318,102,76);
        K.sprite("mask62",395,262,"rgb_fb1f1b");
        K.unclipRect();
        K.clipRect(392,88,149,281);
        K.sprite("mask60",289,88,"rgb_bc181a");
        K.unclipRect();
        K.clipRect(408,184,177,107);
        K.sprite("mask56",408,62,"rgb_090505");
        K.unclipRect();
        K.clipRect(404,243,199,168);
        K.sprite("mask57",404,-30,"rgb_0b0505");
        K.unclipRect();
        K.clipRect(577,210,25,76);
        K.sprite("mask61",518,210,"rgb_3f3c43");
        K.unclipRect();
        K.glow(415.99,172.331,(((r2 * 1.1) + 1.32) * 3.993),"REGEN",(((E.demand * 0.36) + 0.4) + (r2 * 0.28)));
        K.glow(420.58,178.865,(((r2 * 1.1) + 1.32) * 3.993),"REGEN",(((E.demand * 0.36) + 0.4) + (r2 * 0.28)));
        K.glow(435.43,165.434,(((r2 * 1.1) + 1.32) * 5.808),"REGEN",(((E.demand * 0.36) + 0.4) + (r2 * 0.28)));
        K.glow(441.37,170.879,(((r2 * 1.1) + 1.32) * 5.082),"REGEN",(((E.demand * 0.36) + 0.4) + (r2 * 0.28)));
        r4=((Math.min(1.0,Math.max(((E.speedFrac * 0.35) + (Math.min(1.0,Math.max((E.demand + E.regen),0.0)) * 0.65)),0.0)) * 0.38) + 0.62);
        r5=((((((r4 * ((Math.sin(r0*6.2 + 0.0) * 0.15) + 0.73)) * (1 - r2)) + r2) * 0.55) + 0.65) * 19.61894);
        K.glow(355.9166667,269.4133333,(r5 * 0.68),"EMBER",0.86);
        K.poly("p248",355.9166667,269.4133333,"PEACH",{sx:(r5 * 0.015625),sy:(r5 * 0.015625),ang:0,mode:0,lw:1,alpha:1});
        K.poly("p249",355.9166667,269.4133333,"PEACH",{sx:(r5 * 0.015625),sy:(r5 * 0.015625),ang:0,mode:0,lw:1,alpha:1});
        K.circle(355.9166667,269.4133333,(r5 * 0.041),"white6",1);
        K.xform(dx + 0,0,1);
        K.linearGrad(295,396,343,22,"GLASS","BG",{dir:'v',alpha:0.94});
        K.unclipRect();
        dx=layout.normal[V]; K.xform(dx,0,1);
      });
      drawSection();
    }
    if (Math.abs(E.paint - 1) < .01) {
      if (Math.abs(E.target - 5) < .01) {
        if (Math.abs(E.stage - 5) < .01) {
          K.unclipRect();
        }
      }
    }
    if (Math.abs(E.paint - 1) < .01) {
      if (Math.abs(E.target - 2) < .01) {
        r2=Math.min(1.0,Math.max((E.shift * 1.1904762),0.0));
        r3=(((r2 * 4) * r2) * r2);
        if (r2 >= 0.5) {
          r3=(1 - ((((1 - r2) * 4) * (1 - r2)) * (1 - r2)));
        }
        r2=((1.08 - (r3 * 1.18)) * 480);
        K.clipRect(0,0,854,Math.min(480,Math.max(r2,0)));
      }
      if (Math.abs(E.target - 3) < .01) {
        r3=Math.min(854,Math.max(((Math.min(1.0,Math.max((E.shift * 1.2195122),0.0)) * 1214) + -158),0));
        K.clipRect(r3,0,(854 - r3),480);
      }
    }
    r0=E.secs;
    r1=E.run;
    r2=NTM.smooth(E.burst);
    r3=NTM.smooth(E.returnMix);
    if (Math.abs(E.base - 1) < .01) {
      // instrument_1
      dx=layout.drive[V]; K.xform(dx,0,1);
      r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.2652) + (E.demand * 0.19)),0.0));
      K.line(24,70,285.523836,70,"ICE",1.5,0.83);
      for (let i0=0; i0<25; ++i0) {
        if (Math.abs(mod(i0,6) - 0) < .01) {
          K.line(((i0 * 10.8968265) + 24),70,((i0 * 10.8968265) + 24),57,"ICE",1.5,0.83);
        }
        if (Math.abs(mod(i0,6) - 0) >= .01) {
          K.line(((i0 * 10.8968265) + 24),70,((i0 * 10.8968265) + 24),64,"ICE",1.5,0.83);
        }
      }
      K.poly("p250",((r4 * 249.523836) + 30),70,"ROSE",{sx:6,sy:6,ang:0,mode:0,lw:1,alpha:1});
      K.poly("p250",43,88,"ROSE",{sx:4,sy:4,ang:0,mode:0,lw:1,alpha:1});
      K.clipRect(72,79,95,19);
      K.sprite("plates",72,79,"ICE");
      K.unclipRect();
      K.text("F1",176,88,"// EVA-00","ROSE",0);
      r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
      K.arc(187.1130113,207.812,152.8849778,138,222,"ICE",1.55,0.88);
      K.arc(187.1130113,207.812,141.4186044,138,222,"ICE",1.55,0.48);
      for (let i0=0; i0<25; ++i0) {
        if (Math.abs(mod(i0,6) - 0) < .01) {
          K.poly("p251",187.1130113,207.812,"ICE",{sx:1,sy:1,ang:((i0 * 0.0610865) + 2.4085544),mode:2,lw:1.55,alpha:0.72});
        }
        if (Math.abs(mod(i0,6) - 0) >= .01) {
          K.poly("p252",187.1130113,207.812,"ICE",{sx:1,sy:1,ang:((i0 * 0.0610865) + 2.4085544),mode:2,lw:1.55,alpha:0.72});
        }
      }
      r5=(((E.demand - Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))) * 0.7330383) + 3.1415927);
      K.poly("p250",((Math.sin(r5*1.0 + 1.5707963) * 152.8849778) + 187.1130113),((Math.sin(r5*1.0 + 0.0) * 152.8849778) + 207.812),"ROSE",{sx:6.726939,sy:6.726939,ang:0,mode:0,lw:1,alpha:1});
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(149,192,85,"ICE",0.19);
        K.glow(219,192,78,"ICE",0.23);
      }
      K.xform(dx + 0,0,0.08);
      if (R.SPEED >= 9.5) {
        K.text("F6",183,192,"88","ICE",1);
      }
      K.xform(dx + 0,0,1);
      if (R.SPEED < 99.5) {
        K.fmt("F6",183,192,0,R.SPEED,"white1",1);
      }
      if (R.SPEED >= 99.5) {
        K.fmt("F7",183,192,0,R.SPEED,"white1",1);
      }
      r2=0;
      if (R.POWER_W < -9999.49) {
        r2=-15;
      }
      if (R.POWER_W > 99999.49) {
        r2=-15;
      }
      K.xform(dx + r2,0,1);
      K.text("F2",171,269,"km/h","white1",2);
      if (R.POWER_W >= -30) {
        K.poly("p9",183,269,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
        K.fmt("F2",195,269,0,R.POWER_W,"ICE",0);
      }
      if (R.POWER_W < -30) {
        K.arc(183,269,7,-60,246,"REGEN",2.2,1);
        K.line(180,262,177,266,"REGEN",2,1);
        K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
      }
      r5=1;
      if (Math.abs(R.POWER_W) > 9.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 9999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99999.49) {
        r5=(r5 + 1);
      }
      if (R.POWER_W < -0.49) {
        r5=(r5 + 0.69);
      }
      K.xform(dx + ((r5 * 14) + r2),0,1);
      if (R.POWER_W >= -30) {
        K.text("F2",196,269,"W","ICE",0);
      }
      if (R.POWER_W < -30) {
        K.text("F2",196,269,"W","REGEN",0);
      }
      K.xform(dx + 0,0,1);
      r5=r4;
      K.clipRect(30.9591113,311.784,252.56196,62.084);
      r2=(((E.demand * 0.12) + 0.3) * 0.9700625);
      K.poly("p253",((((mod((r0 * 0.16),1) * 1.32) + -0.16) * 252.56196) + 30.9591113),342.826,"ROSE",{sx:1,sy:r2,ang:0,mode:2,lw:3,alpha:0.36});
      K.poly("p253",((((mod((r0 * 0.16),1) * 1.32) + -0.16) * 252.56196) + 30.9591113),342.826,"ROSE",{sx:1,sy:r2,ang:0,mode:2,lw:1.3,alpha:0.92});
      K.circle(((((mod((r0 * 0.16),1) * 1.32) + -0.16) * 252.56196) + 53.9422497),342.826,2.9,"white1",1);
      K.unclipRect();
      K.text("F0",48,394,"SYNC","ICE",0);
      K.fmt("F0",88,394,3,(r5 * 100),"ICE",0);
      K.text("F0",139,394,"// SILENT STANDBY","ICE",0);
      dx=layout.power[V]; K.xform(dx,0,1);
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(760,331,93,"ICE",0.19);
      }
      K.text("F1",830,288,"補助電源 // ASSIST","ICE",2);
      K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white1",2);
      if ((R.BAT_VOLT_V??0) > 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",744,374,9,R.RANGE_KM,"ICE",2);
        }
        K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"ROSE",2);
        K.text("F2",830,374,"V","ROSE",2);
      }
      if ((R.BAT_VOLT_V??0) <= 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",830,374,9,R.RANGE_KM,"ICE",2);
        }
      }
      r0=Math.min(1.0,Math.max((R.BAT_PCT * 0.01),0.0));
      K.poly("p254",640.1311687,392.7176,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.1});
      if (r0 > 0) {
        r5=(r0 * 184.89902);
        K.linearGrad(642.5311687,395.1176,(Math.floor(((r5 * 0.84) + 643.0311687)) + -642.5311687),5.2548,"A_START","A_MID",{dir:'h',alpha:1});
        K.linearGrad(Math.floor(((r5 * 0.84) + 643.0311687)),395.1176,((r5 + 642.5311687) - Math.floor(((r5 * 0.84) + 643.0311687))),5.2548,"A_MID","ROSE",{dir:'h',alpha:1});
      }
      for (let i0=0; i0<8; ++i0) {
        K.line((((i0 + 1) * 21.0776689) + 640.1311687),394.2176,(((i0 + 1) * 21.0776689) + 640.1311687),397.543904,"ROSE",1.5,0.74);
      }
      K.poly("p254",640.1311687,392.7176,"ICE",{sx:1,sy:1,ang:0,mode:1,lw:1.5,alpha:0.76});
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.base - 2) < .01) {
      const drawSection = (function drawSection() {
        // instrument_2
        dx=layout.drive[V]; K.xform(dx,0,1);
        r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.4212) + (E.demand * 0.19)),0.0));
        K.poly("p255",24.1698113,54,"MINT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.1});
        if (r4 > 0) {
          r5=(r4 * 256.723836);
          K.linearGrad(26.5698113,56.4,(Math.floor(((r5 * 0.84) + 27.0698113)) + -26.5698113),11.2,"ECO_START","ECO_MID",{dir:'h',alpha:1});
          K.linearGrad(Math.floor(((r5 * 0.84) + 27.0698113)),56.4,((r5 + 26.5698113) - Math.floor(((r5 * 0.84) + 27.0698113))),11.2,"ECO_MID","white2",{dir:'h',alpha:1});
        }
        K.poly("p255",24.1698113,54,"MINT",{sx:1,sy:1,ang:0,mode:1,lw:1.5,alpha:0.76});
        K.poly("p256",24.1698113,85.12,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.9,alpha:1});
        K.poly("p256",24.1698113,90.88,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.9,alpha:1});
        K.clipRect(72,79,95,19);
        K.sprite("plates",72,60,"MINT");
        K.unclipRect();
        K.text("F1",176,88,"// LCL-00","PALE",0);
        r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
        K.text("F0",53.3638013,124.3467449,"OUT","MINT",1);
        K.text("F0",53.3638013,291.2772551,"RGN","REGEN",1);
        K.rect(42.7317575,134.3467449,21.2640876,146.9305102,"MINT",0.1);
        K.poly("p257",42.7317575,134.3467449,"MINT",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.82});
        r5=(E.demand * 71.8652551);
        if (r5 > 0) {
          K.linearGrad(44.9717575,(207.812 - r5),16.7840876,r5,"MINT","BG",{dir:'v',alpha:0.92});
          K.rect(44.9717575,((r5 * -1) + 206.812),16.7840876,2,"white2",1);
          if (r5 > 1) {
            K.clipRect(44.9717575,(207.812 - r5),16.7840876,r5);
            for (let i0=0; i0<3; ++i0) {
              K.circle(((((i0 * 0.22) + 0.27) * 16.7840876) + 44.9717575),(((r5 * -1) * mod(((r0 * 0.43) + (i0 * 0.38)),1)) + 207.812),1.5105679,"white2",0.84);
            }
            K.unclipRect();
          }
        }
        K.rect(35.2748313,132.7467449,36.17794,3.2,"MINT",1);
        r5=(Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0)) * 71.8652551);
        if (r5 > 0) {
          K.linearGrad(44.9717575,207.812,16.7840876,r5,"BG","REGEN",{dir:'v',alpha:0.92});
          K.rect(44.9717575,(r5 + 206.812),16.7840876,2,"white2",1);
          if (r5 > 1) {
            K.clipRect(44.9717575,207.812,16.7840876,r5);
            for (let i0=0; i0<3; ++i0) {
              K.circle(((((i0 * 0.22) + 0.27) * 16.7840876) + 44.9717575),((r5 * mod(((r0 * 0.43) + (i0 * 0.38)),1)) + 207.812),1.5105679,"white2",0.84);
            }
            K.unclipRect();
          }
        }
        K.rect(35.2748313,279.6772551,36.17794,3.2,"REGEN",1);
        K.line(63.9958451,149.0397959,69.5087567,149.0397959,"PALE",1.6,0.87);
        K.line(63.9958451,163.7328469,69.5087567,163.7328469,"PALE",1.6,0.87);
        K.line(63.9958451,178.425898,69.5087567,178.425898,"PALE",1.6,0.87);
        K.line(63.9958451,193.118949,69.5087567,193.118949,"PALE",1.6,0.87);
        K.line(33.6748313,207.812,73.0527713,207.812,"PALE",1.6,0.87);
        K.line(63.9958451,222.505051,69.5087567,222.505051,"PALE",1.6,0.87);
        K.line(63.9958451,237.198102,69.5087567,237.198102,"PALE",1.6,0.87);
        K.line(63.9958451,251.8911531,69.5087567,251.8911531,"PALE",1.6,0.87);
        K.line(63.9958451,266.5842041,69.5087567,266.5842041,"PALE",1.6,0.87);
        if (Math.abs(E.paint - 0) < .01) {
          K.glow(149,192,85,"MINT",0.19);
          K.glow(219,192,78,"MINT",0.23);
        }
        K.xform(dx + 0,0,0.08);
        if (R.SPEED >= 9.5) {
          K.text("F6",183,192,"88","MINT",1);
        }
        K.xform(dx + 0,0,1);
        if (R.SPEED < 99.5) {
          K.fmt("F6",183,192,0,R.SPEED,"white2",1);
        }
        if (R.SPEED >= 99.5) {
          K.fmt("F7",183,192,0,R.SPEED,"white2",1);
        }
        r2=0;
        if (R.POWER_W < -9999.49) {
          r2=-15;
        }
        if (R.POWER_W > 99999.49) {
          r2=-15;
        }
        K.xform(dx + r2,0,1);
        K.text("F2",171,269,"km/h","white2",2);
        if (R.POWER_W >= -30) {
          K.poly("p9",183,269,"MINT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.fmt("F2",195,269,0,R.POWER_W,"MINT",0);
        }
        if (R.POWER_W < -30) {
          K.arc(183,269,7,-60,246,"REGEN",2.2,1);
          K.line(180,262,177,266,"REGEN",2,1);
          K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
        }
        r5=1;
        if (Math.abs(R.POWER_W) > 9.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 99.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 999.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 9999.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 99999.49) {
          r5=(r5 + 1);
        }
        if (R.POWER_W < -0.49) {
          r5=(r5 + 0.69);
        }
        K.xform(dx + ((r5 * 14) + r2),0,1);
        if (R.POWER_W >= -30) {
          K.text("F2",196,269,"W","MINT",0);
        }
        if (R.POWER_W < -30) {
          K.text("F2",196,269,"W","REGEN",0);
        }
        K.xform(dx + 0,0,1);
        r5=r4;
        if (Math.abs(E.paint - 0) < .01) {
          r2=100;
          r2=(1.9 - divide((r0 * 91),r2));
          r4=0.1014473;
          r2=divide(r2,r4);
          {
            const points = [{op:"M",x:30.9591113,y:342.576}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 342.576)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.245});
            K.path(points,"PALE",{lw:1.35,alpha:0.74});
          }
          {
            const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1014473 + 0.0) * 12.1376323) + 342.576)}];
            for (let i0=41; i0<81; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 342.576)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.245});
            K.path(points,"PALE",{lw:1.35,alpha:0.74});
          }
          {
            const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1014473 + 0.0) * 6.2829008) + 342.576)}];
            for (let i0=81; i0<97; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 342.576)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.245});
            K.path(points,"PALE",{lw:1.35,alpha:0.74});
          }
          {
            const points = [{op:"M",x:30.9591113,y:343.076}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 343.076)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.245});
            K.path(points,"PALE",{lw:1.35,alpha:0.74});
          }
          {
            const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1014473 + 0.0) * 12.1376323) + 343.076)}];
            for (let i0=41; i0<81; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 343.076)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.245});
            K.path(points,"PALE",{lw:1.35,alpha:0.74});
          }
          {
            const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1014473 + 0.0) * 6.2829008) + 343.076)}];
            for (let i0=81; i0<97; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 343.076)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.245});
            K.path(points,"PALE",{lw:1.35,alpha:0.74});
          }
          r2=100;
          r2=(0 - divide((r0 * 91),r2));
          r4=0.1014473;
          r2=divide(r2,r4);
          {
            const points = [{op:"M",x:30.9591113,y:342.576}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 342.576)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.32});
            K.path(points,"MINT",{lw:1.35,alpha:0.89});
          }
          {
            const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1014473 + 0.0) * 13.792764) + 342.576)}];
            for (let i0=41; i0<81; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 342.576)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.32});
            K.path(points,"MINT",{lw:1.35,alpha:0.89});
          }
          {
            const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1014473 + 0.0) * 7.13966) + 342.576)}];
            for (let i0=81; i0<97; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 342.576)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.32});
            K.path(points,"MINT",{lw:1.35,alpha:0.89});
          }
          {
            const points = [{op:"M",x:30.9591113,y:343.076}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 343.076)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.32});
            K.path(points,"MINT",{lw:1.35,alpha:0.89});
          }
          {
            const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1014473 + 0.0) * 13.792764) + 343.076)}];
            for (let i0=41; i0<81; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 343.076)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.32});
            K.path(points,"MINT",{lw:1.35,alpha:0.89});
          }
          {
            const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1014473 + 0.0) * 7.13966) + 343.076)}];
            for (let i0=81; i0<97; ++i0) {
              points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.1014473 + 0.0)) + 343.076)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.32});
            K.path(points,"MINT",{lw:1.35,alpha:0.89});
          }
          if (r3 < 0.5) {
            K.text("F0",157,394,"LCL // ECO FLOW","MINT",1);
          }
          if (r3 >= 0.5) {
            K.text("F0",157,394,"LCL // REGEN FLOW","REGEN",1);
          }
        }
        if (Math.abs(E.paint - 1) < .01) {
          r2=100;
          r2=(1.9 - divide((r0 * 91),r2));
          r4=0.2434734;
          r2=divide(r2,r4);
          {
            const points = [{op:"M",x:30.9591113,y:342.826}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 6.314049) + 30.9591113),y:(((Math.sin(i0*0.0785398 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.2434734 + 0.0)) + 342.826)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.52});
            K.path(points,"PALE",{lw:1.4,alpha:0.9});
          }
          r2=100;
          r2=(0 - divide((r0 * 91),r2));
          r4=0.2434734;
          r2=divide(r2,r4);
          {
            const points = [{op:"M",x:30.9591113,y:342.826}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 6.314049) + 30.9591113),y:(((Math.sin(i0*0.0785398 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.2434734 + 0.0)) + 342.826)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.73});
            K.path(points,"MINT",{lw:1.4,alpha:1});
          }
          if (r3 < 0.5) {
            K.text("F0",157,394,"LCL // ECO FLOW","MINT",1);
          }
          if (r3 >= 0.5) {
            K.text("F0",157,394,"LCL // REGEN FLOW","REGEN",1);
          }
        }
        dx=layout.power[V]; K.xform(dx,0,1);
        if (Math.abs(E.paint - 0) < .01) {
          K.glow(760,331,93,"MINT",0.19);
        }
        K.text("F1",830,288,"省電運転 // ECO","MINT",2);
        K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white2",2);
        if ((R.BAT_VOLT_V??0) > 0) {
          if (R.RANGE_KM >= 0) {
            K.fmt("F2",744,374,9,R.RANGE_KM,"MINT",2);
          }
          K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"PALE",2);
          K.text("F2",830,374,"V","PALE",2);
        }
        if ((R.BAT_VOLT_V??0) <= 0) {
          if (R.RANGE_KM >= 0) {
            K.fmt("F2",830,374,9,R.RANGE_KM,"MINT",2);
          }
        }
        r0=Math.min(1.0,Math.max((R.BAT_PCT * 0.01),0.0));
        K.rect(639,390,1,1,"MINT",0.2915933);
        K.rect(639,391,1,1,"MINT",0.4703118);
        K.rect(639,392,1,11,"MINT",0.4703118);
        K.rect(639,403,1,1,"MINT",0.4703118);
        K.rect(639,404,1,1,"MINT",0.4703118);
        K.rect(639,405,1,1,"MINT",0.0517343);
        K.rect(640,390,1,1,"MINT",0.4712);
        K.rect(640,391,1,1,"MINT",0.768123);
        K.rect(640,392,1,11,"MINT",0.6983867);
        K.rect(640,403,1,1,"MINT",0.7305482);
        K.rect(640,404,1,1,"MINT",0.7675067);
        K.rect(640,405,1,1,"MINT",0.0836);
        K.rect(641,390,188,1,"MINT",0.4712);
        K.rect(641,391,188,1,"MINT",0.6976144);
        K.rect(641,392,188,11,"MINT",0.1);
        K.rect(641,403,188,1,"MINT",0.36676);
        K.rect(641,404,188,1,"MINT",0.76864);
        K.rect(641,405,188,1,"MINT",0.0836);
        K.rect(829,390,1,1,"MINT",0.4712);
        K.rect(829,391,1,1,"MINT",0.7705493);
        K.rect(829,392,1,11,"MINT",0.7240406);
        K.rect(829,403,1,1,"MINT",0.7458353);
        K.rect(829,404,1,1,"MINT",0.7671728);
        K.rect(829,405,1,1,"MINT",0.0836);
        K.rect(830,390,1,1,"MINT",0.2733849);
        K.rect(830,391,1,1,"MINT",0.4409434);
        K.rect(830,392,1,11,"MINT",0.4409434);
        K.rect(830,403,1,1,"MINT",0.4409434);
        K.rect(830,404,1,1,"MINT",0.4409434);
        K.rect(830,405,1,1,"MINT",0.0485038);
        if (r0 > 0) {
          r1=(r0 * 184.89902);
          r2=Math.floor((r1 + 642.5311687));
          r3=(Math.min(0.4688313,Math.max(r1,0)) * 0.42);
          K.rect(642,393,1,1,"MINT",(r3 * 0.47));
          K.rect(642,394,1,7,"MINT",r3);
          K.rect(642,401,1,1,"MINT",(r3 * 0.96));
          if (r2 >= 643) {
            r3=Math.floor(((r1 * 0.84) + 643.0311687));
            if (r3 > r2) {
              r3=r2;
            }
            r4=((r1 + 642.5311687) - r2);
            K.linearGrad(643,393,(r3 + -643),1,"ECO_START","ECO_MID",{dir:'h',alpha:0.47});
            K.linearGrad(r3,393,(r2 - r3),1,"ECO_MID","REGEN",{dir:'h',alpha:0.47});
            K.rect(r2,393,1,1,"REGEN",(r4 * 0.47));
            K.linearGrad(643,394,(r3 + -643),7,"ECO_START","ECO_MID",{dir:'h',alpha:1.0});
            K.linearGrad(r3,394,(r2 - r3),7,"ECO_MID","REGEN",{dir:'h',alpha:1.0});
            K.rect(r2,394,1,7,"REGEN",r4);
            K.linearGrad(643,401,(r3 + -643),1,"ECO_START","ECO_MID",{dir:'h',alpha:0.96});
            K.linearGrad(r3,401,(r2 - r3),1,"ECO_MID","REGEN",{dir:'h',alpha:0.96});
            K.rect(r2,401,1,1,"REGEN",(r4 * 0.96));
          }
        }
        K.rect(670,392,1,1,"REGEN",0.0006374);
        K.rect(670,393,1,9,"REGEN",0.0017227);
        K.rect(670,402,1,1,"REGEN",0.0008748);
        K.rect(671,392,1,1,"REGEN",0.2738);
        K.rect(671,393,1,9,"REGEN",0.74);
        K.rect(671,402,1,1,"REGEN",0.375772);
        K.rect(672,392,1,1,"REGEN",0.1362626);
        K.rect(672,393,1,9,"REGEN",0.3682773);
        K.rect(672,402,1,1,"REGEN",0.1870112);
        K.rect(702,392,1,1,"REGEN",0.1056388);
        K.rect(702,393,1,9,"REGEN",0.2855102);
        K.rect(702,402,1,1,"REGEN",0.1449821);
        K.rect(703,392,1,1,"REGEN",0.2738);
        K.rect(703,393,1,9,"REGEN",0.74);
        K.rect(703,402,1,1,"REGEN",0.375772);
        K.rect(704,392,1,1,"REGEN",0.0312612);
        K.rect(704,393,1,9,"REGEN",0.0844898);
        K.rect(704,402,1,1,"REGEN",0.0429039);
        K.rect(734,392,1,1,"REGEN",0.2106402);
        K.rect(734,393,1,9,"REGEN",0.5692978);
        K.rect(734,402,1,1,"REGEN",0.2890894);
        K.rect(735,392,1,1,"REGEN",0.2000598);
        K.rect(735,393,1,9,"REGEN",0.5407022);
        K.rect(735,402,1,1,"REGEN",0.2745686);
        K.rect(765,392,1,1,"REGEN",0.0418416);
        K.rect(765,393,1,9,"REGEN",0.1130853);
        K.rect(765,402,1,1,"REGEN",0.0574247);
        K.rect(766,392,1,1,"REGEN",0.2738);
        K.rect(766,393,1,9,"REGEN",0.74);
        K.rect(766,402,1,1,"REGEN",0.375772);
        K.rect(767,392,1,1,"REGEN",0.0950584);
        K.rect(767,393,1,9,"REGEN",0.2569147);
        K.rect(767,402,1,1,"REGEN",0.1304613);
        K.rect(797,392,1,1,"REGEN",0.146843);
        K.rect(797,393,1,9,"REGEN",0.3968728);
        K.rect(797,402,1,1,"REGEN",0.201532);
        K.rect(798,392,1,1,"REGEN",0.263857);
        K.rect(798,393,1,9,"REGEN",0.7131272);
        K.rect(798,402,1,1,"REGEN",0.362126);
        dx=layout.normal[V]; K.xform(dx,0,1);
      });
      drawSection();
    }
    if (Math.abs(E.base - 3) < .01) {
      // instrument_3
      dx=layout.drive[V]; K.xform(dx,0,1);
      r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.6396) + (E.demand * 0.19)),0.0));
      for (let i0=0; i0<8; ++i0) {
        K.poly("p7",((i0 * 14.529102) + 24),54,"ACCENT_2",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=8; i0<15; ++i0) {
        K.poly("p7",((i0 * 14.529102) + 24),54,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=15; i0<18; ++i0) {
        K.poly("p7",((i0 * 14.529102) + 24),54,"risk3",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      K.diag(80,16,9,"ACCENT",(r0 * 24),{x0:24,x1:63});
      K.clipRect(72,79,95,19);
      K.sprite("plates",72,41,"ACCENT");
      K.unclipRect();
      K.text("F1",176,88,"// EVA-02","ACCENT_2",0);
      r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
      K.arc(187.1130113,207.812,158.9199111,134.5,225.5,"ACCENT",1.5,0.42);
      r5=Math.floor(((r1 * 24) + 0.5));
      for (let i0=0; i0<24; ++i0) {
        K.poly("p8",187.1130113,207.812,"ACCENT",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.18});
        if (R.POWER_W >= 0) {
          if (r5 > i0) {
            if (i0 >= 0) {
              if (i0 < 11) {
                K.poly("p8",187.1130113,207.812,"ACCENT_2",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
              }
            }
            if (i0 >= 11) {
              if (i0 < 19) {
                K.poly("p8",187.1130113,207.812,"ACCENT",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
              }
            }
            if (i0 >= 19) {
              if (i0 < 24) {
                K.poly("p8",187.1130113,207.812,"risk3",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
              }
            }
          }
        }
        if (R.POWER_W < 0) {
          if (r5 > (23 - i0)) {
            K.poly("p8",187.1130113,207.812,"REGEN",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
          }
        }
      }
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(149,192,85,"ACCENT",0.19);
        K.glow(219,192,78,"ACCENT",0.23);
      }
      K.xform(dx + 0,0,0.08);
      if (R.SPEED >= 9.5) {
        K.text("F6",183,192,"88","ACCENT",1);
      }
      K.xform(dx + 0,0,1);
      if (R.SPEED < 99.5) {
        K.fmt("F6",183,192,0,R.SPEED,"white3",1);
      }
      if (R.SPEED >= 99.5) {
        K.fmt("F7",183,192,0,R.SPEED,"white3",1);
      }
      r2=0;
      if (R.POWER_W < -9999.49) {
        r2=-15;
      }
      if (R.POWER_W > 99999.49) {
        r2=-15;
      }
      K.xform(dx + r2,0,1);
      K.text("F2",171,269,"km/h","white3",2);
      if (R.POWER_W >= -30) {
        K.poly("p9",183,269,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
        K.fmt("F2",195,269,0,R.POWER_W,"ACCENT",0);
      }
      if (R.POWER_W < -30) {
        K.arc(183,269,7,-60,246,"REGEN",2.2,1);
        K.line(180,262,177,266,"REGEN",2,1);
        K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
      }
      r5=1;
      if (Math.abs(R.POWER_W) > 9.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 9999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99999.49) {
        r5=(r5 + 1);
      }
      if (R.POWER_W < -0.49) {
        r5=(r5 + 0.69);
      }
      K.xform(dx + ((r5 * 14) + r2),0,1);
      if (R.POWER_W >= -30) {
        K.text("F2",196,269,"W","ACCENT",0);
      }
      if (R.POWER_W < -30) {
        K.text("F2",196,269,"W","REGEN",0);
      }
      K.xform(dx + 0,0,1);
      r5=r4;
      if (Math.abs(E.paint - 0) < .01) {
        r2=(((E.speedFrac * 0.24) + 0.5) + (r1 * 0.26));
        for (let i0=0; i0<18; ++i0) {
          r0=((Math.sin(((E.secs * 6.5) + (i0 * 0.72))*1.0 + 0.0) * 0.5) + 0.5);
          r4=((((r0 * 0.76) + 0.24) * 36.652) * r2);
          if (r0 > 0.62) {
            K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"risk3",0.95);
          }
          if (r0 <= 0.62) {
            if (Math.abs(mod(i0,4) - 0) < .01) {
              K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT_2",0.95);
            }
            if (Math.abs(mod(i0,4) - 0) >= .01) {
              K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT",0.95);
            }
          }
        }
        r0=E.secs;
        K.line(29.6012513,362.274,284.8789313,362.274,"ACCENT",1.4,0.24);
        r2=5;
        r2=divide((r0 * 26),r2);
        r4=0.1790708;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:29.6012513,y:362.024}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.024)});
          }
          K.path(points,"risk3",{lw:4.4,alpha:0.15});
          K.path(points,"risk3",{lw:3,alpha:0.245});
          K.path(points,"risk3",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.1790708 + 1.5707963) * 12.1499136) + 362.024)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.024)});
          }
          K.path(points,"risk3",{lw:4.4,alpha:0.15});
          K.path(points,"risk3",{lw:3,alpha:0.245});
          K.path(points,"risk3",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:29.6012513,y:362.524}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.524)});
          }
          K.path(points,"risk3",{lw:4.4,alpha:0.15});
          K.path(points,"risk3",{lw:3,alpha:0.245});
          K.path(points,"risk3",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.1790708 + 1.5707963) * 12.1499136) + 362.524)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.1790708 + 1.5707963)) + 362.524)});
          }
          K.path(points,"risk3",{lw:4.4,alpha:0.15});
          K.path(points,"risk3",{lw:3,alpha:0.245});
          K.path(points,"risk3",{lw:1.35,alpha:0.74});
        }
        r2=(r0 * -6.5);
        r4=0.2356194;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:29.6012513,y:362.024}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.024)});
          }
          K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
          K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
          K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.2356194 + 0.0) * 16.87488) + 362.024)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.024)});
          }
          K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
          K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
          K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:29.6012513,y:362.524}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.524)});
          }
          K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
          K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
          K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:157.2400913,y:((Math.sin((r2 + 40)*0.2356194 + 0.0) * 16.87488) + 362.524)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 3.190971) + 29.6012513),y:(((Math.sin(i0*0.0392699 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.2356194 + 0.0)) + 362.524)});
          }
          K.path(points,"ACCENT_2",{lw:4.6,alpha:0.15});
          K.path(points,"ACCENT_2",{lw:3,alpha:0.32});
          K.path(points,"ACCENT_2",{lw:1.35,alpha:0.89});
        }
        K.text("F0",62,394,"SYNC","ACCENT",0);
        K.fmt("F0",102,394,3,(r5 * 100),"ACCENT",0);
        K.text("F0",153,394,"// PLUG ACTIVE","ACCENT",0);
      }
      if (Math.abs(E.paint - 1) < .01) {
        r2=(((E.speedFrac * 0.24) + 0.5) + (r1 * 0.26));
        for (let i0=0; i0<18; ++i0) {
          r0=((Math.sin(((E.secs * 6.5) + (i0 * 0.72))*1.0 + 0.0) * 0.5) + 0.5);
          r4=((((r0 * 0.76) + 0.24) * 36.652) * r2);
          if (r0 > 0.62) {
            K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"risk3",0.95);
          }
          if (r0 <= 0.62) {
            if (Math.abs(mod(i0,4) - 0) < .01) {
              K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT_2",0.95);
            }
            if (Math.abs(mod(i0,4) - 0) >= .01) {
              K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT",0.95);
            }
          }
        }
        r0=E.secs;
        K.line(29.6012513,362.274,284.8789313,362.274,"ACCENT",1.4,0.24);
        r2=5;
        r2=divide((r0 * 26),r2);
        r4=0.3581416;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:29.6012513,y:362.274}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 6.381942) + 29.6012513),y:(((Math.sin(i0*0.0785398 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.3581416 + 1.5707963)) + 362.274)});
          }
          K.path(points,"risk3",{lw:3,alpha:0.52});
          K.path(points,"risk3",{lw:1.4,alpha:0.9});
        }
        r2=(r0 * -6.5);
        r4=0.4712389;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:29.6012513,y:362.274}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 6.381942) + 29.6012513),y:(((Math.sin(i0*0.0785398 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.4712389 + 0.0)) + 362.274)});
          }
          K.path(points,"ACCENT_2",{lw:3,alpha:0.73});
          K.path(points,"ACCENT_2",{lw:1.4,alpha:1});
        }
        K.text("F0",62,394,"SYNC","ACCENT",0);
        K.fmt("F0",102,394,3,(r5 * 100),"ACCENT",0);
        K.text("F0",153,394,"// PLUG ACTIVE","ACCENT",0);
      }
      dx=layout.power[V]; K.xform(dx,0,1);
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(760,331,93,"ACCENT",0.19);
      }
      K.text("F1",830,288,"内部電源 // DRIVE","ACCENT",2);
      K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white3",2);
      if ((R.BAT_VOLT_V??0) > 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",744,374,9,R.RANGE_KM,"ACCENT",2);
        }
        K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"ACCENT_2",2);
        K.text("F2",830,374,"V","ACCENT_2",2);
      }
      if ((R.BAT_VOLT_V??0) <= 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",830,374,9,R.RANGE_KM,"ACCENT",2);
        }
      }
      r0=100;
      r1=Math.floor(divide(((Math.min(100,Math.max(R.BAT_PCT,0)) * 20) + 50),r0));
      for (let i0=0; i0<4; ++i0) {
        if (r1 > i0) {
          K.rect(((i0 * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"risk3",0.96);
        }
        if (r1 <= i0) {
          K.rect(((i0 * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
        }
      }
      for (let i0=0; i0<9; ++i0) {
        if (r1 > (i0 + 4)) {
          K.rect((((i0 + 4) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.96);
        }
        if (r1 <= (i0 + 4)) {
          K.rect((((i0 + 4) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
        }
      }
      for (let i0=0; i0<7; ++i0) {
        if (r1 > (i0 + 13)) {
          K.rect((((i0 + 13) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT_2",0.96);
        }
        if (r1 <= (i0 + 13)) {
          K.rect((((i0 + 13) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
        }
      }
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.base - 4) < .01) {
      // instrument_4
      dx=layout.drive[V]; K.xform(dx,0,1);
      r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.7332) + (E.demand * 0.19)),0.0));
      for (let i0=0; i0<9; ++i0) {
        K.poly("p258",((i0 * 14.529102) + 24),54,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=9; i0<15; ++i0) {
        K.poly("p258",((i0 * 14.529102) + 24),54,"AMBER",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=15; i0<18; ++i0) {
        K.poly("p258",((i0 * 14.529102) + 24),54,"risk4",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      K.diag(80,16,9,"BLUE",(r0 * 24),{x0:24,x1:63});
      K.clipRect(72,79,95,19);
      K.sprite("plates",72,22,"BLUE");
      K.unclipRect();
      K.text("F1",176,88,"// SHINJI","AMBER",0);
      r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
      r5=Math.floor(((r1 * 14) + 0.5));
      for (let i0=0; i0<14; ++i0) {
        r2=0.42;
        if (Math.abs(mod(i0,3) - 0) < .01) {
          r2=0.67;
        }
        if (R.POWER_W >= 0) {
          if ((i0 * 0.0769231) < 0.64) {
            K.poly("p259",33.6748313,(296.3243556 - ((i0 + 1) * 12.6446222)),"BLUE",{sx:r2,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - i0),0.0)) * 0.72) + 0.26)});
          }
          if ((i0 * 0.0769231) >= 0.64) {
            K.poly("p259",33.6748313,(296.3243556 - ((i0 + 1) * 12.6446222)),"AMBER",{sx:r2,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - i0),0.0)) * 0.72) + 0.26)});
          }
        }
        if (R.POWER_W < 0) {
          K.poly("p259",33.6748313,(296.3243556 - ((i0 + 1) * 12.6446222)),"REGEN",{sx:r2,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - (13 - i0)),0.0)) * 0.72) + 0.26)});
        }
      }
      K.poly("p260",61.2393893,((296.3243556 - ((r1 + ((1 - (r1 * 2)) * r3)) * 164.3800889)) + -6.3223111),"AMBER",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
      K.poly("p260",61.2393893,((296.3243556 - ((r1 + ((1 - (r1 * 2)) * r3)) * 164.3800889)) + -6.3223111),"REGEN",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:r3});
      r5=124;
      if (R.SPEED >= 99.5) {
        r5=102.5704158;
      }
      if (R.SPEED < 9.5) {
        r5=124;
      }
      K.path([{op:"M",x:84.4527713,y:(191.812 - (r5 * 0.52))},{op:"L",x:75.4527713,y:((191.812 - (r5 * 0.52)) + 9)},{op:"L",x:75.4527713,y:((r5 * 0.62) + 197.812)},{op:"L",x:84.4527713,y:((r5 * 0.62) + 206.812)}],"BLUE",{lw:2.2,alpha:0.89,fill:false});
      K.path([{op:"M",x:284.3418113,y:(191.812 - (r5 * 0.52))},{op:"L",x:293.3418113,y:((191.812 - (r5 * 0.52)) + 9)},{op:"L",x:293.3418113,y:((r5 * 0.62) + 197.812)},{op:"L",x:284.3418113,y:((r5 * 0.62) + 206.812)}],"BLUE",{lw:2.2,alpha:0.89,fill:false});
      for (let i0=0; i0<5; ++i0) {
        K.line(288.6618113,((191.812 - (r5 * 0.52)) + (((((r5 * 0.62) + 206.812) - (191.812 - (r5 * 0.52))) * (i0 + 1)) * 0.1666667)),293.3418113,((191.812 - (r5 * 0.52)) + (((((r5 * 0.62) + 206.812) - (191.812 - (r5 * 0.52))) * (i0 + 1)) * 0.1666667)),"AMBER",1.5,1);
      }
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(149,192,85,"BLUE",0.19);
        K.glow(219,192,78,"BLUE",0.23);
      }
      K.xform(dx + 0,0,0.08);
      if (R.SPEED >= 9.5) {
        K.text("F6",183,192,"88","BLUE",1);
      }
      K.xform(dx + 0,0,1);
      if (R.SPEED < 99.5) {
        K.xform(dx + 0,0,0.6);
        K.fmt("F6",180,192,0,R.SPEED,"risk4",1);
        K.fmt("F6",186,192,0,R.SPEED,"AMBER",1);
        K.xform(dx + 0,0,1);
        K.fmt("F6",183,192,0,R.SPEED,"white4",1);
      }
      if (R.SPEED >= 99.5) {
        K.xform(dx + 0,0,0.6);
        K.fmt("F7",180,192,0,R.SPEED,"risk4",1);
        K.fmt("F7",186,192,0,R.SPEED,"AMBER",1);
        K.xform(dx + 0,0,1);
        K.fmt("F7",183,192,0,R.SPEED,"white4",1);
      }
      r2=0;
      if (R.POWER_W < -9999.49) {
        r2=-15;
      }
      if (R.POWER_W > 99999.49) {
        r2=-15;
      }
      K.xform(dx + r2,0,1);
      K.text("F2",162,269,"km/h","white4",2);
      if (R.POWER_W >= -30) {
        K.poly("p9",174,269,"AMBER",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
        K.fmt("F2",186,269,0,R.POWER_W,"AMBER",0);
      }
      if (R.POWER_W < -30) {
        K.arc(174,269,7,-60,246,"REGEN",2.2,1);
        K.line(171,262,168,266,"REGEN",2,1);
        K.fmt("F2",186,269,0,R.POWER_W,"REGEN",0);
      }
      r5=1;
      if (Math.abs(R.POWER_W) > 9.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 9999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99999.49) {
        r5=(r5 + 1);
      }
      if (R.POWER_W < -0.49) {
        r5=(r5 + 0.69);
      }
      K.xform(dx + ((r5 * 14) + r2),0,1);
      if (R.POWER_W >= -30) {
        K.text("F2",187,269,"W","AMBER",0);
      }
      if (R.POWER_W < -30) {
        K.text("F2",187,269,"W","REGEN",0);
      }
      K.xform(dx + 0,0,1);
      r5=r4;
      if (Math.abs(E.paint - 0) < .01) {
        K.line(73.0527713,311.784,73.0527713,373.868,"BLUE",1.4,0.3);
        K.line(115.1464313,311.784,115.1464313,373.868,"BLUE",1.4,0.3);
        K.line(157.2400913,311.784,157.2400913,373.868,"BLUE",1.4,0.3);
        K.line(199.3337513,311.784,199.3337513,373.868,"BLUE",1.4,0.3);
        K.line(241.4274113,311.784,241.4274113,373.868,"BLUE",1.4,0.3);
        K.line(30.9591113,342.826,283.5210713,342.826,"BLUE",1.4,0.3);
        r2=(0.75 - (r0 * 3));
        r4=0.1636246;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:30.9591113,y:342.576}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 342.576)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.245});
          K.path(points,"AMBER",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1636246 + 0.0) * 22.164372) + 342.576)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 342.576)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.245});
          K.path(points,"AMBER",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1636246 + 0.0) * 11.4731232) + 342.576)}];
          for (let i0=81; i0<97; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 342.576)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.245});
          K.path(points,"AMBER",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:30.9591113,y:343.076}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 343.076)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.245});
          K.path(points,"AMBER",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1636246 + 0.0) * 22.164372) + 343.076)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 343.076)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.245});
          K.path(points,"AMBER",{lw:1.35,alpha:0.74});
        }
        {
          const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1636246 + 0.0) * 11.4731232) + 343.076)}];
          for (let i0=81; i0<97; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 343.076)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.245});
          K.path(points,"AMBER",{lw:1.35,alpha:0.74});
        }
        r2=(0 - (r0 * 3));
        r4=0.1636246;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:30.9591113,y:342.576}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 342.576)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.32});
          K.path(points,"BLUE",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1636246 + 0.0) * 25.1867864) + 342.576)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 342.576)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.32});
          K.path(points,"BLUE",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1636246 + 0.0) * 13.03764) + 342.576)}];
          for (let i0=81; i0<97; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 342.576)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.32});
          K.path(points,"BLUE",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:30.9591113,y:343.076}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 343.076)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.32});
          K.path(points,"BLUE",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:136.1932613,y:((Math.sin((r2 + 40)*0.1636246 + 0.0) * 25.1867864) + 343.076)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 343.076)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.32});
          K.path(points,"BLUE",{lw:1.35,alpha:0.89});
        }
        {
          const points = [{op:"M",x:241.4274113,y:((Math.sin((r2 + 80)*0.1636246 + 0.0) * 13.03764) + 343.076)}];
          for (let i0=81; i0<97; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.1636246 + 0.0)) + 343.076)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.32});
          K.path(points,"BLUE",{lw:1.35,alpha:0.89});
        }
        K.text("F0",69,394,"A10 HARMONIC SYNC","BLUE",0);
        K.fmt("F0",207,394,3,(r5 * 100),"BLUE",0);
      }
      if (Math.abs(E.paint - 1) < .01) {
        K.line(73.0527713,311.784,73.0527713,373.868,"BLUE",1.4,0.3);
        K.line(115.1464313,311.784,115.1464313,373.868,"BLUE",1.4,0.3);
        K.line(157.2400913,311.784,157.2400913,373.868,"BLUE",1.4,0.3);
        K.line(199.3337513,311.784,199.3337513,373.868,"BLUE",1.4,0.3);
        K.line(241.4274113,311.784,241.4274113,373.868,"BLUE",1.4,0.3);
        K.line(30.9591113,342.826,283.5210713,342.826,"BLUE",1.4,0.3);
        r2=(0.75 - (r0 * 3));
        r4=0.3926991;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:30.9591113,y:342.826}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 6.314049) + 30.9591113),y:(((Math.sin(i0*0.0785398 + 0.0) * 22.9462464) * Math.sin((r2 + i0)*0.3926991 + 0.0)) + 342.826)});
          }
          K.path(points,"AMBER",{lw:3,alpha:0.52});
          K.path(points,"AMBER",{lw:1.4,alpha:0.9});
        }
        r2=(0 - (r0 * 3));
        r4=0.3926991;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:30.9591113,y:342.826}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 6.314049) + 30.9591113),y:(((Math.sin(i0*0.0785398 + 0.0) * 26.07528) * Math.sin((r2 + i0)*0.3926991 + 0.0)) + 342.826)});
          }
          K.path(points,"BLUE",{lw:3,alpha:0.73});
          K.path(points,"BLUE",{lw:1.4,alpha:1});
        }
        K.text("F0",69,394,"A10 HARMONIC SYNC","BLUE",0);
        K.fmt("F0",207,394,3,(r5 * 100),"BLUE",0);
      }
      dx=layout.power[V]; K.xform(dx,0,1);
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(760,331,93,"BLUE",0.19);
      }
      K.text("F1",830,288,"戦闘出力 // SPORT","BLUE",2);
      K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white4",2);
      if ((R.BAT_VOLT_V??0) > 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",744,374,9,R.RANGE_KM,"BLUE",2);
        }
        K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"AMBER",2);
        K.text("F2",830,374,"V","AMBER",2);
      }
      if ((R.BAT_VOLT_V??0) <= 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",830,374,9,R.RANGE_KM,"BLUE",2);
        }
      }
      r0=100;
      r1=Math.floor(divide(((Math.min(100,Math.max(R.BAT_PCT,0)) * 12) + 50),r0));
      for (let i0=0; i0<3; ++i0) {
        K.poly("p261",((i0 * 14.7057517) + 640.1311687),391.13,"risk4",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - i0),0.0)) * 0.76) + 0.2)});
      }
      for (let i0=0; i0<6; ++i0) {
        K.poly("p261",(((i0 + 3) * 14.7057517) + 640.1311687),391.13,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - (i0 + 3)),0.0)) * 0.76) + 0.2)});
      }
      for (let i0=0; i0<3; ++i0) {
        K.poly("p261",(((i0 + 9) * 14.7057517) + 640.1311687),391.13,"AMBER",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - (i0 + 9)),0.0)) * 0.76) + 0.2)});
      }
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.base - 5) < .01) {
      // instrument_5
      dx=layout.drive[V]; K.xform(dx,0,1);
      r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.78) + (E.demand * 0.19)),0.0));
      for (let i0=0; i0<10; ++i0) {
        K.poly("p262",((i0 * 14.529102) + 24),54,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      for (let i0=10; i0<14; ++i0) {
        K.poly("p262",((i0 * 14.529102) + 24),54,"risk5",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
      }
      K.poly("p263",227.407428,54,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -14),0.0)) * 0.78) + 0.18)});
      K.poly("p264",241.93653,54,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -15),0.0)) * 0.78) + 0.18)});
      K.poly("p265",256.465632,54,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -16),0.0)) * 0.78) + 0.18)});
      K.poly("p266",270.994734,54,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -17),0.0)) * 0.78) + 0.18)});
      K.diag(80,16,9,"PURPLE",(r0 * 24),{x0:24,x1:63});
      K.clipRect(72,79,95,19);
      K.sprite("plates",72,3,"PURPLE");
      K.unclipRect();
      K.text("F1",176,88,"// EVA-01","LIME",0);
      r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
      r5=Math.floor(((r1 * 17) + 0.5));
      for (let i0=0; i0<17; ++i0) {
        if (R.POWER_W >= 0) {
          if ((i0 * 0.0625) < 0.64) {
            K.poly("p267",((((Math.abs(((i0 * 0.125) + -1)) * 0.41) + 0.12) * 39.37794) + 33.6748313),(296.3243556 - ((i0 + 1) * 10.4132183)),"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - i0),0.0)) * 0.72) + 0.26)});
          }
          if ((i0 * 0.0625) >= 0.64) {
            K.poly("p267",((((Math.abs(((i0 * 0.125) + -1)) * 0.41) + 0.12) * 39.37794) + 33.6748313),(296.3243556 - ((i0 + 1) * 10.4132183)),"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - i0),0.0)) * 0.72) + 0.26)});
          }
        }
        if (R.POWER_W < 0) {
          K.poly("p267",((((Math.abs(((i0 * 0.125) + -1)) * 0.41) + 0.12) * 39.37794) + 33.6748313),(296.3243556 - ((i0 + 1) * 10.4132183)),"REGEN",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - (16 - i0)),0.0)) * 0.72) + 0.26)});
        }
      }
      K.poly("p268",0,0,"LIME",{sx:1,sy:1,ang:0,mode:2,lw:1.6,alpha:0.84});
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(149,192,85,"PURPLE",0.19);
        K.glow(219,192,78,"PURPLE",0.23);
      }
      K.xform(dx + 0,0,0.08);
      if (R.SPEED >= 9.5) {
        K.text("F6",183,192,"88","PURPLE",1);
      }
      K.xform(dx + 0,0,1);
      if (R.SPEED < 99.5) {
        K.xform(dx + 0,0,0.6);
        K.fmt("F6",180,192,0,R.SPEED,"risk5",1);
        K.fmt("F6",186,192,0,R.SPEED,"LIME",1);
        K.xform(dx + 0,0,1);
        K.fmt("F6",183,192,0,R.SPEED,"white5",1);
      }
      if (R.SPEED >= 99.5) {
        K.xform(dx + 0,0,0.6);
        K.fmt("F7",180,192,0,R.SPEED,"risk5",1);
        K.fmt("F7",186,192,0,R.SPEED,"LIME",1);
        K.xform(dx + 0,0,1);
        K.fmt("F7",183,192,0,R.SPEED,"white5",1);
      }
      K.poly("p269",209.1839623,269,"BG",{sx:1.8591557,sy:0.3453125,ang:0,mode:0,lw:1,alpha:0.037});
      K.poly("p269",209.1839623,269,"BG",{sx:1.3560901,sy:0.251875,ang:0,mode:0,lw:1,alpha:0.06});
      K.poly("p269",209.1839623,269,"BG",{sx:0.9842589,sy:0.1828125,ang:0,mode:0,lw:1,alpha:0.073});
      K.poly("p269",209.1839623,269,"BG",{sx:0.6124278,sy:0.11375,ang:0,mode:0,lw:1,alpha:0.088});
      K.poly("p269",209.1839623,269,"BG",{sx:0.2843415,sy:0.0528125,ang:0,mode:0,lw:1,alpha:0.056});
      r2=0;
      if (R.POWER_W < -9999.49) {
        r2=-15;
      }
      if (R.POWER_W > 99999.49) {
        r2=-15;
      }
      K.xform(dx + r2,0,1);
      K.text("F2",171,269,"km/h","white5",2);
      if (R.POWER_W >= -30) {
        K.poly("p9",183,269,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
        K.fmt("F2",195,269,0,R.POWER_W,"LIME",0);
      }
      if (R.POWER_W < -30) {
        K.arc(183,269,7,-60,246,"REGEN",2.2,1);
        K.line(180,262,177,266,"REGEN",2,1);
        K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
      }
      r5=1;
      if (Math.abs(R.POWER_W) > 9.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 9999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99999.49) {
        r5=(r5 + 1);
      }
      if (R.POWER_W < -0.49) {
        r5=(r5 + 0.69);
      }
      K.xform(dx + ((r5 * 14) + r2),0,1);
      if (R.POWER_W >= -30) {
        K.text("F2",196,269,"W","LIME",0);
      }
      if (R.POWER_W < -30) {
        K.text("F2",196,269,"W","REGEN",0);
      }
      K.xform(dx + 0,0,1);
      r5=r4;
      r2=((r1 * 0.35) + 0.65);
      for (let i0=0; i0<18; ++i0) {
        r0=((Math.sin(((E.secs * 6.5) + (i0 * 0.72))*1.0 + 0.0) * 0.5) + 0.5);
        r4=((((r0 * 0.65) + 0.22) * 62.084) * r2);
        r0=r0;
        if (Math.abs(mod(i0,4) - 0) < .01) {
          r0=1;
        }
        if (r0 > 0.85) {
          K.path([{op:"M",x:((i0 * 14.03122) + 30.9591113),y:373.868},{op:"L",x:(((i0 * 14.03122) + 30.9591113) + (r4 * 0.24)),y:(373.868 - r4)},{op:"L",x:((((i0 * 14.03122) + 30.9591113) + (r4 * 0.24)) + 6.5946734),y:(373.868 - (r4 * 0.91))},{op:"L",x:((i0 * 14.03122) + 40.5003409),y:373.868}],"LIME",{lw:1,alpha:0.96,fill:true});
        }
        if (r0 <= 0.85) {
          K.path([{op:"M",x:((i0 * 14.03122) + 30.9591113),y:373.868},{op:"L",x:(((i0 * 14.03122) + 30.9591113) + (r4 * 0.24)),y:(373.868 - r4)},{op:"L",x:((((i0 * 14.03122) + 30.9591113) + (r4 * 0.24)) + 6.5946734),y:(373.868 - (r4 * 0.91))},{op:"L",x:((i0 * 14.03122) + 40.5003409),y:373.868}],"PURPLE",{lw:1,alpha:0.96,fill:true});
        }
      }
      r0=E.secs;
      K.text("F0",64,394,"SYNC","LIME",0);
      K.fmt("F0",104,394,3,(r5 * 100),"LIME",0);
      K.text("F0",155,394,"// AWAKENING","LIME",0);
      dx=layout.power[V]; K.xform(dx,0,1);
      K.poly("p269",732.0471887,342.62,"BG",{sx:1.8960735,sy:1.2885469,ang:0,mode:0,lw:1,alpha:0.037});
      K.poly("p269",732.0471887,342.62,"BG",{sx:1.3830183,sy:0.9398813,ang:0,mode:0,lw:1,alpha:0.06});
      K.poly("p269",732.0471887,342.62,"BG",{sx:1.0038036,sy:0.6821719,ang:0,mode:0,lw:1,alpha:0.073});
      K.poly("p269",732.0471887,342.62,"BG",{sx:0.6245889,sy:0.4244625,ang:0,mode:0,lw:1,alpha:0.088});
      K.poly("p269",732.0471887,342.62,"BG",{sx:0.2899877,sy:0.1970719,ang:0,mode:0,lw:1,alpha:0.056});
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(760,331,93,"PURPLE",0.19);
      }
      K.text("F1",830,288,"覚醒出力 // AWAKE","PURPLE",2);
      K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white5",2);
      if ((R.BAT_VOLT_V??0) > 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",744,374,9,R.RANGE_KM,"PURPLE",2);
        }
        K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"LIME",2);
        K.text("F2",830,374,"V","LIME",2);
      }
      if ((R.BAT_VOLT_V??0) <= 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",830,374,9,R.RANGE_KM,"PURPLE",2);
        }
      }
      r0=100;
      r1=Math.floor(divide(((Math.min(100,Math.max(R.BAT_PCT,0)) * 14) + 50),r0));
      for (let i0=0; i0<3; ++i0) {
        K.poly("p270",((i0 * 13.54993) + 646.9061337),397.745,"risk5",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - i0),0.0)) * 0.76) + 0.2)});
      }
      for (let i0=0; i0<6; ++i0) {
        K.poly("p270",(((i0 + 3) * 13.54993) + 646.9061337),397.745,"PURPLE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - (i0 + 3)),0.0)) * 0.76) + 0.2)});
      }
      for (let i0=0; i0<5; ++i0) {
        K.poly("p270",(((i0 + 9) * 13.54993) + 646.9061337),397.745,"LIME",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - (i0 + 9)),0.0)) * 0.76) + 0.2)});
      }
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.base - 6) < .01) {
      // instrument_6
      dx=layout.drive[V]; K.xform(dx,0,1);
      r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.78) + (E.demand * 0.19)),0.0));
      K.poly("p271",24.0,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r4 * 18),0.0)) * 0.78) + 0.18)});
      K.poly("p272",38.529102,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -1),0.0)) * 0.78) + 0.18)});
      K.poly("p273",53.058204,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -2),0.0)) * 0.78) + 0.18)});
      K.poly("p274",67.587306,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -3),0.0)) * 0.78) + 0.18)});
      K.poly("p271",82.116408,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -4),0.0)) * 0.78) + 0.18)});
      K.poly("p272",96.64551,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -5),0.0)) * 0.78) + 0.18)});
      K.poly("p273",111.174612,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -6),0.0)) * 0.78) + 0.18)});
      K.poly("p274",125.703714,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -7),0.0)) * 0.78) + 0.18)});
      K.poly("p271",140.232816,54,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -8),0.0)) * 0.78) + 0.18)});
      K.poly("p272",154.761918,54,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -9),0.0)) * 0.78) + 0.18)});
      K.poly("p273",169.29102,54,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -10),0.0)) * 0.78) + 0.18)});
      K.poly("p274",183.820122,54,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -11),0.0)) * 0.78) + 0.18)});
      K.poly("p271",198.349224,54,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -12),0.0)) * 0.78) + 0.18)});
      K.poly("p272",212.878326,54,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -13),0.0)) * 0.78) + 0.18)});
      K.poly("p273",227.407428,54,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -14),0.0)) * 0.78) + 0.18)});
      K.poly("p274",241.93653,54,"REGEN",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -15),0.0)) * 0.78) + 0.18)});
      K.poly("p271",256.465632,54,"REGEN",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -16),0.0)) * 0.78) + 0.18)});
      K.poly("p272",270.994734,54,"REGEN",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) + -17),0.0)) * 0.78) + 0.18)});
      K.diag(80,16,9,"RED",(r0 * 24),{x0:24,x1:63});
      K.clipRect(72,79,95,19);
      K.sprite("plates",72,-16,"RED");
      K.unclipRect();
      K.text("F1",176,88,"// CODE:777","REGEN",0);
      r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
      r5=Math.floor(((r1 * 17) + 0.5));
      for (let i0=0; i0<17; ++i0) {
        r2=((mod((i0 * 7),3) * 0.13) + 0.6);
        if (R.POWER_W >= 0) {
          if ((i0 * 0.0625) < 0.64) {
            K.poly("p275",((((mod((i0 * 5),4) * 0.09) + 0.04) * 39.37794) + 33.6748313),(296.3243556 - ((i0 + 1) * 10.4132183)),"RED",{sx:r2,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - i0),0.0)) * 0.72) + 0.26)});
          }
          if ((i0 * 0.0625) >= 0.64) {
            K.poly("p275",((((mod((i0 * 5),4) * 0.09) + 0.04) * 39.37794) + 33.6748313),(296.3243556 - ((i0 + 1) * 10.4132183)),"risk6",{sx:r2,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - i0),0.0)) * 0.72) + 0.26)});
          }
        }
        if (R.POWER_W < 0) {
          K.poly("p275",((((mod((i0 * 5),4) * 0.09) + 0.04) * 39.37794) + 33.6748313),(296.3243556 - ((i0 + 1) * 10.4132183)),"REGEN",{sx:r2,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r5 - (16 - i0)),0.0)) * 0.72) + 0.26)});
        }
      }
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(149,192,85,"RED",0.19);
        K.glow(219,192,78,"RED",0.23);
      }
      K.xform(dx + 0,0,0.08);
      if (R.SPEED >= 9.5) {
        K.text("F6",183,192,"88","RED",1);
      }
      K.xform(dx + 0,0,1);
      if (R.SPEED < 99.5) {
        K.xform(dx + 0,0,0.6);
        K.fmt("F6",180,192,0,R.SPEED,"risk6",1);
        K.fmt("F6",186,192,0,R.SPEED,"REGEN",1);
        K.xform(dx + 0,0,1);
        K.fmt("F6",183,192,0,R.SPEED,"white6",1);
      }
      if (R.SPEED >= 99.5) {
        K.xform(dx + 0,0,0.6);
        K.fmt("F7",180,192,0,R.SPEED,"risk6",1);
        K.fmt("F7",186,192,0,R.SPEED,"REGEN",1);
        K.xform(dx + 0,0,1);
        K.fmt("F7",183,192,0,R.SPEED,"white6",1);
      }
      K.poly("p269",209.1839623,269,"BG",{sx:1.8591557,sy:0.3453125,ang:0,mode:0,lw:1,alpha:0.037});
      K.poly("p269",209.1839623,269,"BG",{sx:1.3560901,sy:0.251875,ang:0,mode:0,lw:1,alpha:0.06});
      K.poly("p269",209.1839623,269,"BG",{sx:0.9842589,sy:0.1828125,ang:0,mode:0,lw:1,alpha:0.073});
      K.poly("p269",209.1839623,269,"BG",{sx:0.6124278,sy:0.11375,ang:0,mode:0,lw:1,alpha:0.088});
      K.poly("p269",209.1839623,269,"BG",{sx:0.2843415,sy:0.0528125,ang:0,mode:0,lw:1,alpha:0.056});
      r2=0;
      if (R.POWER_W < -9999.49) {
        r2=-15;
      }
      if (R.POWER_W > 99999.49) {
        r2=-15;
      }
      K.xform(dx + r2,0,1);
      K.text("F2",171,269,"km/h","white6",2);
      if (R.POWER_W >= -30) {
        K.poly("p9",183,269,"PEACH",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
        K.fmt("F2",195,269,0,R.POWER_W,"PEACH",0);
      }
      if (R.POWER_W < -30) {
        K.arc(183,269,7,-60,246,"REGEN",2.2,1);
        K.line(180,262,177,266,"REGEN",2,1);
        K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
      }
      r5=1;
      if (Math.abs(R.POWER_W) > 9.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 9999.49) {
        r5=(r5 + 1);
      }
      if (Math.abs(R.POWER_W) > 99999.49) {
        r5=(r5 + 1);
      }
      if (R.POWER_W < -0.49) {
        r5=(r5 + 0.69);
      }
      K.xform(dx + ((r5 * 14) + r2),0,1);
      if (R.POWER_W >= -30) {
        K.text("F2",196,269,"W","PEACH",0);
      }
      if (R.POWER_W < -30) {
        K.text("F2",196,269,"W","REGEN",0);
      }
      K.xform(dx + 0,0,1);
      r5=r4;
      if (Math.abs(E.paint - 0) < .01) {
        K.clipRect(30.9591113,311.784,252.56196,62.084);
        for (let i0=0; i0<22; ++i0) {
          K.rect(((i0 * 12) + 30.9591113),320.96744,8,1.5,"RED",0.7);
        }
        for (let i0=0; i0<22; ++i0) {
          K.rect(((i0 * 12) + 30.9591113),363.18456,8,1.5,"RED",0.7);
        }
        K.unclipRect();
        r2=mod((r0 * 7),2);
        {
          const points = [{op:"M",x:30.9591113,y:342.826}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * -21.10856) * ((Math.abs((mod(((i0 * 0.2708333) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"RED",{lw:3,alpha:0.52});
          K.path(points,"RED",{lw:1.4,alpha:0.9});
        }
        {
          const points = [{op:"M",x:136.1932613,y:((((Math.abs((mod((r2 + 10.8333333),2) + -1)) * 2) + -1) * -20.3893033) + 342.826)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * -21.10856) * ((Math.abs((mod(((i0 * 0.2708333) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"RED",{lw:3,alpha:0.52});
          K.path(points,"RED",{lw:1.4,alpha:0.9});
        }
        {
          const points = [{op:"M",x:241.4274113,y:((((Math.abs((mod((r2 + 21.6666667),2) + -1)) * 2) + -1) * -10.55428) + 342.826)}];
          for (let i0=81; i0<97; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:(((Math.sin(i0*0.0327249 + 0.0) * -21.10856) * ((Math.abs((mod(((i0 * 0.2708333) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"RED",{lw:3,alpha:0.52});
          K.path(points,"RED",{lw:1.4,alpha:0.9});
        }
        r2=mod((r0 * 7),2);
        {
          const points = [{op:"M",x:30.9591113,y:342.826}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:((((Math.sin(i0*0.0327249 + 0.0) * 62.084) * ((r1 * 0.12) + 0.4)) * ((Math.abs((mod(((i0 * 0.2708333) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"REGEN",{lw:3,alpha:0.73});
          K.path(points,"REGEN",{lw:1.4,alpha:1});
        }
        {
          const points = [{op:"M",x:136.1932613,y:(((((r1 * 0.12) + 0.4) * 59.968539) * ((Math.abs((mod((r2 + 10.8333333),2) + -1)) * 2) + -1)) + 342.826)}];
          for (let i0=41; i0<81; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:((((Math.sin(i0*0.0327249 + 0.0) * 62.084) * ((r1 * 0.12) + 0.4)) * ((Math.abs((mod(((i0 * 0.2708333) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"REGEN",{lw:3,alpha:0.73});
          K.path(points,"REGEN",{lw:1.4,alpha:1});
        }
        {
          const points = [{op:"M",x:241.4274113,y:(((((r1 * 0.12) + 0.4) * 31.042) * ((Math.abs((mod((r2 + 21.6666667),2) + -1)) * 2) + -1)) + 342.826)}];
          for (let i0=81; i0<97; ++i0) {
            points.push({op:"L",x:((i0 * 2.6308538) + 30.9591113),y:((((Math.sin(i0*0.0327249 + 0.0) * 62.084) * ((r1 * 0.12) + 0.4)) * ((Math.abs((mod(((i0 * 0.2708333) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"REGEN",{lw:3,alpha:0.73});
          K.path(points,"REGEN",{lw:1.4,alpha:1});
        }
        K.text("F0",157,394,"LIMITER OFF // BEAST OVERDRIVE","REGEN",1);
      }
      if (Math.abs(E.paint - 1) < .01) {
        K.clipRect(30.9591113,311.784,252.56196,62.084);
        for (let i0=0; i0<22; ++i0) {
          K.rect(((i0 * 12) + 30.9591113),320.96744,8,1.5,"RED",0.7);
        }
        for (let i0=0; i0<22; ++i0) {
          K.rect(((i0 * 12) + 30.9591113),363.18456,8,1.5,"RED",0.7);
        }
        K.unclipRect();
        r2=mod((r0 * 7),2);
        {
          const points = [{op:"M",x:30.9591113,y:342.826}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 5.2617075) + 30.9591113),y:(((Math.sin(i0*0.0654498 + 0.0) * -21.10856) * ((Math.abs((mod(((i0 * 0.5416667) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"RED",{lw:3,alpha:0.52});
          K.path(points,"RED",{lw:1.4,alpha:0.9});
        }
        {
          const points = [{op:"M",x:241.4274113,y:((((Math.abs((mod((r2 + 21.6666667),2) + -1)) * 2) + -1) * -10.55428) + 342.826)}];
          for (let i0=41; i0<49; ++i0) {
            points.push({op:"L",x:((i0 * 5.2617075) + 30.9591113),y:(((Math.sin(i0*0.0654498 + 0.0) * -21.10856) * ((Math.abs((mod(((i0 * 0.5416667) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"RED",{lw:3,alpha:0.52});
          K.path(points,"RED",{lw:1.4,alpha:0.9});
        }
        r2=mod((r0 * 7),2);
        {
          const points = [{op:"M",x:30.9591113,y:342.826}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 5.2617075) + 30.9591113),y:((((Math.sin(i0*0.0654498 + 0.0) * 62.084) * ((r1 * 0.12) + 0.4)) * ((Math.abs((mod(((i0 * 0.5416667) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"REGEN",{lw:3,alpha:0.73});
          K.path(points,"REGEN",{lw:1.4,alpha:1});
        }
        {
          const points = [{op:"M",x:241.4274113,y:(((((r1 * 0.12) + 0.4) * 31.042) * ((Math.abs((mod((r2 + 21.6666667),2) + -1)) * 2) + -1)) + 342.826)}];
          for (let i0=41; i0<49; ++i0) {
            points.push({op:"L",x:((i0 * 5.2617075) + 30.9591113),y:((((Math.sin(i0*0.0654498 + 0.0) * 62.084) * ((r1 * 0.12) + 0.4)) * ((Math.abs((mod(((i0 * 0.5416667) + r2),2) + -1)) * 2) + -1)) + 342.826)});
          }
          K.path(points,"REGEN",{lw:3,alpha:0.73});
          K.path(points,"REGEN",{lw:1.4,alpha:1});
        }
        K.text("F0",157,394,"LIMITER OFF // BEAST OVERDRIVE","REGEN",1);
      }
      dx=layout.power[V]; K.xform(dx,0,1);
      K.poly("p269",732.0471887,342.62,"BG",{sx:1.8960735,sy:1.2885469,ang:0,mode:0,lw:1,alpha:0.037});
      K.poly("p269",732.0471887,342.62,"BG",{sx:1.3830183,sy:0.9398813,ang:0,mode:0,lw:1,alpha:0.06});
      K.poly("p269",732.0471887,342.62,"BG",{sx:1.0038036,sy:0.6821719,ang:0,mode:0,lw:1,alpha:0.073});
      K.poly("p269",732.0471887,342.62,"BG",{sx:0.6245889,sy:0.4244625,ang:0,mode:0,lw:1,alpha:0.088});
      K.poly("p269",732.0471887,342.62,"BG",{sx:0.2899877,sy:0.1970719,ang:0,mode:0,lw:1,alpha:0.056});
      if (Math.abs(E.paint - 0) < .01) {
        K.glow(760,331,93,"RED",0.19);
      }
      K.text("F1",830,288,"限界突破 // BEAST","RED",2);
      K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white6",2);
      if ((R.BAT_VOLT_V??0) > 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",744,374,9,R.RANGE_KM,"RED",2);
        }
        K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"REGEN",2);
        K.text("F2",830,374,"V","REGEN",2);
      }
      if ((R.BAT_VOLT_V??0) <= 0) {
        if (R.RANGE_KM >= 0) {
          K.fmt("F2",830,374,9,R.RANGE_KM,"RED",2);
        }
      }
      r0=100;
      r1=Math.floor(divide(((Math.min(100,Math.max(R.BAT_PCT,0)) * 10) + 50),r0));
      for (let i0=0; i0<5; ++i0) {
        K.poly("p276",((i0 * 18.0972865) + 640.1311687),391.13,"RED",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - i0),0.0)) * 0.76) + 0.2)});
      }
      for (let i0=0; i0<3; ++i0) {
        K.poly("p276",(((i0 + 5) * 18.0972865) + 640.1311687),391.13,"risk6",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - (i0 + 5)),0.0)) * 0.76) + 0.2)});
      }
      for (let i0=0; i0<2; ++i0) {
        K.poly("p276",(((i0 + 8) * 18.0972865) + 640.1311687),391.13,"REGEN",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max((r1 - (i0 + 8)),0.0)) * 0.76) + 0.2)});
      }
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    if (Math.abs(E.paint - 1) < .01) {
      if (Math.abs(E.target - 2) < .01) {
        K.unclipRect();
      }
      if (Math.abs(E.target - 3) < .01) {
        K.unclipRect();
      }
    }
    if (Math.abs(E.paint - 1) < .01) {
      // transition_layers
      if (Math.abs(E.target - 2) < .01) {
        const drawSection = (function drawSection() {
          r0=E.shift;
          r2=Math.min(1.0,Math.max((r0 * 1.1904762),0.0));
          r3=(((r2 * 4) * r2) * r2);
          if (r2 >= 0.5) {
            r3=(1 - ((((1 - r2) * 4) * (1 - r2)) * (1 - r2)));
          }
          r2=((1.08 - (r3 * 1.18)) * 480);
          K.clipRect(0,r2,854,(480 - r2));
          dx=layout.drive[V]; K.xform(dx,0,1);
          r0=E.secs;
          r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.4212) + (E.demand * 0.19)),0.0));
          K.poly("p255",24.1698113,54,"MINT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:0.1});
          if (r4 > 0) {
            r5=(r4 * 256.723836);
            K.linearGrad(26.5698113,56.4,(Math.floor(((r5 * 0.84) + 27.0698113)) + -26.5698113),11.2,"ECO_START","ECO_MID",{dir:'h',alpha:1});
            K.linearGrad(Math.floor(((r5 * 0.84) + 27.0698113)),56.4,((r5 + 26.5698113) - Math.floor(((r5 * 0.84) + 27.0698113))),11.2,"ECO_MID","white2",{dir:'h',alpha:1});
          }
          K.poly("p255",24.1698113,54,"MINT",{sx:1,sy:1,ang:0,mode:1,lw:1.5,alpha:0.76});
          K.poly("p256",24.1698113,85.12,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.9,alpha:1});
          K.poly("p256",24.1698113,90.88,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:1.9,alpha:1});
          K.clipRect(72,79,95,19);
          K.sprite("plates",72,60,"MINT");
          K.unclipRect();
          K.text("F1",176,88,"// LCL-00","PALE",0);
          r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
          K.text("F0",53.3638013,124.3467449,"OUT","MINT",1);
          K.text("F0",53.3638013,291.2772551,"RGN","REGEN",1);
          K.rect(42.7317575,134.3467449,21.2640876,146.9305102,"MINT",0.1);
          K.poly("p257",42.7317575,134.3467449,"MINT",{sx:1,sy:1,ang:0,mode:1,lw:1.6,alpha:0.82});
          r5=(E.demand * 71.8652551);
          if (r5 > 0) {
            K.linearGrad(44.9717575,(207.812 - r5),16.7840876,r5,"MINT","BG",{dir:'v',alpha:0.92});
            K.rect(44.9717575,((r5 * -1) + 206.812),16.7840876,2,"white2",1);
            if (r5 > 1) {
              K.clipRect(44.9717575,(207.812 - r5),16.7840876,r5);
              for (let i0=0; i0<3; ++i0) {
                K.circle(((((i0 * 0.22) + 0.27) * 16.7840876) + 44.9717575),(((r5 * -1) * mod(((r0 * 0.43) + (i0 * 0.38)),1)) + 207.812),1.5105679,"white2",0.84);
              }
              K.unclipRect();
            }
          }
          K.rect(35.2748313,132.7467449,36.17794,3.2,"MINT",1);
          r5=(Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0)) * 71.8652551);
          if (r5 > 0) {
            K.linearGrad(44.9717575,207.812,16.7840876,r5,"BG","REGEN",{dir:'v',alpha:0.92});
            K.rect(44.9717575,(r5 + 206.812),16.7840876,2,"white2",1);
            if (r5 > 1) {
              K.clipRect(44.9717575,207.812,16.7840876,r5);
              for (let i0=0; i0<3; ++i0) {
                K.circle(((((i0 * 0.22) + 0.27) * 16.7840876) + 44.9717575),((r5 * mod(((r0 * 0.43) + (i0 * 0.38)),1)) + 207.812),1.5105679,"white2",0.84);
              }
              K.unclipRect();
            }
          }
          K.rect(35.2748313,279.6772551,36.17794,3.2,"REGEN",1);
          K.line(63.9958451,149.0397959,69.5087567,149.0397959,"PALE",1.6,0.87);
          K.line(63.9958451,163.7328469,69.5087567,163.7328469,"PALE",1.6,0.87);
          K.line(63.9958451,178.425898,69.5087567,178.425898,"PALE",1.6,0.87);
          K.line(63.9958451,193.118949,69.5087567,193.118949,"PALE",1.6,0.87);
          K.line(33.6748313,207.812,73.0527713,207.812,"PALE",1.6,0.87);
          K.line(63.9958451,222.505051,69.5087567,222.505051,"PALE",1.6,0.87);
          K.line(63.9958451,237.198102,69.5087567,237.198102,"PALE",1.6,0.87);
          K.line(63.9958451,251.8911531,69.5087567,251.8911531,"PALE",1.6,0.87);
          K.line(63.9958451,266.5842041,69.5087567,266.5842041,"PALE",1.6,0.87);
          if (Math.abs(E.paint - 0) < .01) {
            K.glow(149,192,85,"MINT",0.19);
            K.glow(219,192,78,"MINT",0.23);
          }
          K.xform(dx + 0,0,0.08);
          if (R.SPEED >= 9.5) {
            K.text("F6",183,192,"88","MINT",1);
          }
          K.xform(dx + 0,0,1);
          if (R.SPEED < 99.5) {
            K.fmt("F6",183,192,0,R.SPEED,"white2",1);
          }
          if (R.SPEED >= 99.5) {
            K.fmt("F7",183,192,0,R.SPEED,"white2",1);
          }
          r2=0;
          if (R.POWER_W < -9999.49) {
            r2=-15;
          }
          if (R.POWER_W > 99999.49) {
            r2=-15;
          }
          K.xform(dx + r2,0,1);
          K.text("F2",171,269,"km/h","white2",2);
          if (R.POWER_W >= -30) {
            K.poly("p9",183,269,"MINT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.fmt("F2",195,269,0,R.POWER_W,"MINT",0);
          }
          if (R.POWER_W < -30) {
            K.arc(183,269,7,-60,246,"REGEN",2.2,1);
            K.line(180,262,177,266,"REGEN",2,1);
            K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
          }
          r5=1;
          if (Math.abs(R.POWER_W) > 9.49) {
            r5=(r5 + 1);
          }
          if (Math.abs(R.POWER_W) > 99.49) {
            r5=(r5 + 1);
          }
          if (Math.abs(R.POWER_W) > 999.49) {
            r5=(r5 + 1);
          }
          if (Math.abs(R.POWER_W) > 9999.49) {
            r5=(r5 + 1);
          }
          if (Math.abs(R.POWER_W) > 99999.49) {
            r5=(r5 + 1);
          }
          if (R.POWER_W < -0.49) {
            r5=(r5 + 0.69);
          }
          K.xform(dx + ((r5 * 14) + r2),0,1);
          if (R.POWER_W >= -30) {
            K.text("F2",196,269,"W","MINT",0);
          }
          if (R.POWER_W < -30) {
            K.text("F2",196,269,"W","REGEN",0);
          }
          K.xform(dx + 0,0,1);
          r5=r4;
          r2=100;
          r2=(1.9 - divide((r0 * 91),r2));
          r4=0.2434734;
          r2=divide(r2,r4);
          {
            const points = [{op:"M",x:30.9591113,y:342.826}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 6.314049) + 30.9591113),y:(((Math.sin(i0*0.0785398 + 0.0) * 12.5658016) * Math.sin((r2 + i0)*0.2434734 + 0.0)) + 342.826)});
            }
            K.path(points,"PALE",{lw:3,alpha:0.52});
            K.path(points,"PALE",{lw:1.4,alpha:0.9});
          }
          r2=100;
          r2=(0 - divide((r0 * 91),r2));
          r4=0.2434734;
          r2=divide(r2,r4);
          {
            const points = [{op:"M",x:30.9591113,y:342.826}];
            for (let i0=1; i0<41; ++i0) {
              points.push({op:"L",x:((i0 * 6.314049) + 30.9591113),y:(((Math.sin(i0*0.0785398 + 0.0) * 14.27932) * Math.sin((r2 + i0)*0.2434734 + 0.0)) + 342.826)});
            }
            K.path(points,"MINT",{lw:3,alpha:0.73});
            K.path(points,"MINT",{lw:1.4,alpha:1});
          }
          if (r3 < 0.5) {
            K.text("F0",157,394,"LCL // ECO FLOW","MINT",1);
          }
          if (r3 >= 0.5) {
            K.text("F0",157,394,"LCL // REGEN FLOW","REGEN",1);
          }
          dx=layout.power[V]; K.xform(dx,0,1);
          if (Math.abs(E.paint - 0) < .01) {
            K.glow(760,331,93,"MINT",0.19);
          }
          K.text("F1",830,288,"省電運転 // ECO","MINT",2);
          K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white2",2);
          if ((R.BAT_VOLT_V??0) > 0) {
            if (R.RANGE_KM >= 0) {
              K.fmt("F2",744,374,9,R.RANGE_KM,"MINT",2);
            }
            K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"PALE",2);
            K.text("F2",830,374,"V","PALE",2);
          }
          if ((R.BAT_VOLT_V??0) <= 0) {
            if (R.RANGE_KM >= 0) {
              K.fmt("F2",830,374,9,R.RANGE_KM,"MINT",2);
            }
          }
          r0=Math.min(1.0,Math.max((R.BAT_PCT * 0.01),0.0));
          K.rect(639,390,1,1,"MINT",0.2915933);
          K.rect(639,391,1,1,"MINT",0.4703118);
          K.rect(639,392,1,11,"MINT",0.4703118);
          K.rect(639,403,1,1,"MINT",0.4703118);
          K.rect(639,404,1,1,"MINT",0.4703118);
          K.rect(639,405,1,1,"MINT",0.0517343);
          K.rect(640,390,1,1,"MINT",0.4712);
          K.rect(640,391,1,1,"MINT",0.768123);
          K.rect(640,392,1,11,"MINT",0.6983867);
          K.rect(640,403,1,1,"MINT",0.7305482);
          K.rect(640,404,1,1,"MINT",0.7675067);
          K.rect(640,405,1,1,"MINT",0.0836);
          K.rect(641,390,188,1,"MINT",0.4712);
          K.rect(641,391,188,1,"MINT",0.6976144);
          K.rect(641,392,188,11,"MINT",0.1);
          K.rect(641,403,188,1,"MINT",0.36676);
          K.rect(641,404,188,1,"MINT",0.76864);
          K.rect(641,405,188,1,"MINT",0.0836);
          K.rect(829,390,1,1,"MINT",0.4712);
          K.rect(829,391,1,1,"MINT",0.7705493);
          K.rect(829,392,1,11,"MINT",0.7240406);
          K.rect(829,403,1,1,"MINT",0.7458353);
          K.rect(829,404,1,1,"MINT",0.7671728);
          K.rect(829,405,1,1,"MINT",0.0836);
          K.rect(830,390,1,1,"MINT",0.2733849);
          K.rect(830,391,1,1,"MINT",0.4409434);
          K.rect(830,392,1,11,"MINT",0.4409434);
          K.rect(830,403,1,1,"MINT",0.4409434);
          K.rect(830,404,1,1,"MINT",0.4409434);
          K.rect(830,405,1,1,"MINT",0.0485038);
          if (r0 > 0) {
            r1=(r0 * 184.89902);
            r2=Math.floor((r1 + 642.5311687));
            r3=(Math.min(0.4688313,Math.max(r1,0)) * 0.42);
            K.rect(642,393,1,1,"MINT",(r3 * 0.47));
            K.rect(642,394,1,7,"MINT",r3);
            K.rect(642,401,1,1,"MINT",(r3 * 0.96));
            if (r2 >= 643) {
              r3=Math.floor(((r1 * 0.84) + 643.0311687));
              if (r3 > r2) {
                r3=r2;
              }
              r4=((r1 + 642.5311687) - r2);
              K.linearGrad(643,393,(r3 + -643),1,"ECO_START","ECO_MID",{dir:'h',alpha:0.47});
              K.linearGrad(r3,393,(r2 - r3),1,"ECO_MID","REGEN",{dir:'h',alpha:0.47});
              K.rect(r2,393,1,1,"REGEN",(r4 * 0.47));
              K.linearGrad(643,394,(r3 + -643),7,"ECO_START","ECO_MID",{dir:'h',alpha:1.0});
              K.linearGrad(r3,394,(r2 - r3),7,"ECO_MID","REGEN",{dir:'h',alpha:1.0});
              K.rect(r2,394,1,7,"REGEN",r4);
              K.linearGrad(643,401,(r3 + -643),1,"ECO_START","ECO_MID",{dir:'h',alpha:0.96});
              K.linearGrad(r3,401,(r2 - r3),1,"ECO_MID","REGEN",{dir:'h',alpha:0.96});
              K.rect(r2,401,1,1,"REGEN",(r4 * 0.96));
            }
          }
          K.rect(670,392,1,1,"REGEN",0.0006374);
          K.rect(670,393,1,9,"REGEN",0.0017227);
          K.rect(670,402,1,1,"REGEN",0.0008748);
          K.rect(671,392,1,1,"REGEN",0.2738);
          K.rect(671,393,1,9,"REGEN",0.74);
          K.rect(671,402,1,1,"REGEN",0.375772);
          K.rect(672,392,1,1,"REGEN",0.1362626);
          K.rect(672,393,1,9,"REGEN",0.3682773);
          K.rect(672,402,1,1,"REGEN",0.1870112);
          K.rect(702,392,1,1,"REGEN",0.1056388);
          K.rect(702,393,1,9,"REGEN",0.2855102);
          K.rect(702,402,1,1,"REGEN",0.1449821);
          K.rect(703,392,1,1,"REGEN",0.2738);
          K.rect(703,393,1,9,"REGEN",0.74);
          K.rect(703,402,1,1,"REGEN",0.375772);
          K.rect(704,392,1,1,"REGEN",0.0312612);
          K.rect(704,393,1,9,"REGEN",0.0844898);
          K.rect(704,402,1,1,"REGEN",0.0429039);
          K.rect(734,392,1,1,"REGEN",0.2106402);
          K.rect(734,393,1,9,"REGEN",0.5692978);
          K.rect(734,402,1,1,"REGEN",0.2890894);
          K.rect(735,392,1,1,"REGEN",0.2000598);
          K.rect(735,393,1,9,"REGEN",0.5407022);
          K.rect(735,402,1,1,"REGEN",0.2745686);
          K.rect(765,392,1,1,"REGEN",0.0418416);
          K.rect(765,393,1,9,"REGEN",0.1130853);
          K.rect(765,402,1,1,"REGEN",0.0574247);
          K.rect(766,392,1,1,"REGEN",0.2738);
          K.rect(766,393,1,9,"REGEN",0.74);
          K.rect(766,402,1,1,"REGEN",0.375772);
          K.rect(767,392,1,1,"REGEN",0.0950584);
          K.rect(767,393,1,9,"REGEN",0.2569147);
          K.rect(767,402,1,1,"REGEN",0.1304613);
          K.rect(797,392,1,1,"REGEN",0.146843);
          K.rect(797,393,1,9,"REGEN",0.3968728);
          K.rect(797,402,1,1,"REGEN",0.201532);
          K.rect(798,392,1,1,"REGEN",0.263857);
          K.rect(798,393,1,9,"REGEN",0.7131272);
          K.rect(798,402,1,1,"REGEN",0.362126);
          dx=layout.normal[V]; K.xform(dx,0,1);
          K.unclipRect();
        });
        drawSection();
      }
      if (Math.abs(E.target - 3) < .01) {
        r0=E.shift;
        r3=Math.min(854,Math.max(((Math.min(1.0,Math.max((r0 * 1.2195122),0.0)) * 1214) + -158),0));
        K.clipRect(0,0,r3,480);
        dx=layout.drive[V]; K.xform(dx,0,1);
        r0=E.secs;
        r4=Math.min(1.0,Math.max((((E.speedFrac * 0.18) + 0.6396) + (E.demand * 0.19)),0.0));
        for (let i0=0; i0<8; ++i0) {
          K.poly("p7",((i0 * 14.529102) + 24),54,"ACCENT_2",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
        }
        for (let i0=8; i0<15; ++i0) {
          K.poly("p7",((i0 * 14.529102) + 24),54,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
        }
        for (let i0=15; i0<18; ++i0) {
          K.poly("p7",((i0 * 14.529102) + 24),54,"risk3",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((r4 * 18) - i0),0.0)) * 0.78) + 0.18)});
        }
        K.diag(80,16,9,"ACCENT",(r0 * 24),{x0:24,x1:63});
        K.clipRect(72,79,95,19);
        K.sprite("plates",72,41,"ACCENT");
        K.unclipRect();
        K.text("F1",176,88,"// EVA-02","ACCENT_2",0);
        r1=Math.min(1.0,Math.max((E.demand + Math.min(1.0,Math.max((R.POWER_W * -0.0008333),0.0))),0.0));
        K.arc(187.1130113,207.812,158.9199111,134.5,225.5,"ACCENT",1.5,0.42);
        r5=Math.floor(((r1 * 24) + 0.5));
        for (let i0=0; i0<24; ++i0) {
          K.poly("p8",187.1130113,207.812,"ACCENT",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.18});
          if (R.POWER_W >= 0) {
            if (r5 > i0) {
              if (i0 >= 0) {
                if (i0 < 11) {
                  K.poly("p8",187.1130113,207.812,"ACCENT_2",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
                }
              }
              if (i0 >= 11) {
                if (i0 < 19) {
                  K.poly("p8",187.1130113,207.812,"ACCENT",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
                }
              }
              if (i0 >= 19) {
                if (i0 < 24) {
                  K.poly("p8",187.1130113,207.812,"risk3",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
                }
              }
            }
          }
          if (R.POWER_W < 0) {
            if (r5 > (23 - i0)) {
              K.poly("p8",187.1130113,207.812,"REGEN",{sx:1,sy:1,ang:((i0 * 0.0658333) + 2.358),mode:0,lw:1,alpha:0.96});
            }
          }
        }
        if (Math.abs(E.paint - 0) < .01) {
          K.glow(149,192,85,"ACCENT",0.19);
          K.glow(219,192,78,"ACCENT",0.23);
        }
        K.xform(dx + 0,0,0.08);
        if (R.SPEED >= 9.5) {
          K.text("F6",183,192,"88","ACCENT",1);
        }
        K.xform(dx + 0,0,1);
        if (R.SPEED < 99.5) {
          K.fmt("F6",183,192,0,R.SPEED,"white3",1);
        }
        if (R.SPEED >= 99.5) {
          K.fmt("F7",183,192,0,R.SPEED,"white3",1);
        }
        r2=0;
        if (R.POWER_W < -9999.49) {
          r2=-15;
        }
        if (R.POWER_W > 99999.49) {
          r2=-15;
        }
        K.xform(dx + r2,0,1);
        K.text("F2",171,269,"km/h","white3",2);
        if (R.POWER_W >= -30) {
          K.poly("p9",183,269,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.fmt("F2",195,269,0,R.POWER_W,"ACCENT",0);
        }
        if (R.POWER_W < -30) {
          K.arc(183,269,7,-60,246,"REGEN",2.2,1);
          K.line(180,262,177,266,"REGEN",2,1);
          K.fmt("F2",195,269,0,R.POWER_W,"REGEN",0);
        }
        r5=1;
        if (Math.abs(R.POWER_W) > 9.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 99.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 999.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 9999.49) {
          r5=(r5 + 1);
        }
        if (Math.abs(R.POWER_W) > 99999.49) {
          r5=(r5 + 1);
        }
        if (R.POWER_W < -0.49) {
          r5=(r5 + 0.69);
        }
        K.xform(dx + ((r5 * 14) + r2),0,1);
        if (R.POWER_W >= -30) {
          K.text("F2",196,269,"W","ACCENT",0);
        }
        if (R.POWER_W < -30) {
          K.text("F2",196,269,"W","REGEN",0);
        }
        K.xform(dx + 0,0,1);
        r5=r4;
        r2=(((E.speedFrac * 0.24) + 0.5) + (r1 * 0.26));
        for (let i0=0; i0<18; ++i0) {
          r0=((Math.sin(((E.secs * 6.5) + (i0 * 0.72))*1.0 + 0.0) * 0.5) + 0.5);
          r4=((((r0 * 0.76) + 0.24) * 36.652) * r2);
          if (r0 > 0.62) {
            K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"risk3",0.95);
          }
          if (r0 <= 0.62) {
            if (Math.abs(mod(i0,4) - 0) < .01) {
              K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT_2",0.95);
            }
            if (Math.abs(mod(i0,4) - 0) >= .01) {
              K.rect(((i0 * 14.1820933) + 29.6012513),(337.59 - r4),10.7783909,r4,"ACCENT",0.95);
            }
          }
        }
        r0=E.secs;
        K.line(29.6012513,362.274,284.8789313,362.274,"ACCENT",1.4,0.24);
        r2=5;
        r2=divide((r0 * 26),r2);
        r4=0.3581416;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:29.6012513,y:362.274}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 6.381942) + 29.6012513),y:(((Math.sin(i0*0.0785398 + 0.0) * 12.1499136) * Math.sin((r2 + i0)*0.3581416 + 1.5707963)) + 362.274)});
          }
          K.path(points,"risk3",{lw:3,alpha:0.52});
          K.path(points,"risk3",{lw:1.4,alpha:0.9});
        }
        r2=(r0 * -6.5);
        r4=0.4712389;
        r2=divide(r2,r4);
        {
          const points = [{op:"M",x:29.6012513,y:362.274}];
          for (let i0=1; i0<41; ++i0) {
            points.push({op:"L",x:((i0 * 6.381942) + 29.6012513),y:(((Math.sin(i0*0.0785398 + 0.0) * 16.87488) * Math.sin((r2 + i0)*0.4712389 + 0.0)) + 362.274)});
          }
          K.path(points,"ACCENT_2",{lw:3,alpha:0.73});
          K.path(points,"ACCENT_2",{lw:1.4,alpha:1});
        }
        K.text("F0",62,394,"SYNC","ACCENT",0);
        K.fmt("F0",102,394,3,(r5 * 100),"ACCENT",0);
        K.text("F0",153,394,"// PLUG ACTIVE","ACCENT",0);
        dx=layout.power[V]; K.xform(dx,0,1);
        if (Math.abs(E.paint - 0) < .01) {
          K.glow(760,331,93,"ACCENT",0.19);
        }
        K.text("F1",830,288,"内部電源 // DRIVE","ACCENT",2);
        K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white3",2);
        if ((R.BAT_VOLT_V??0) > 0) {
          if (R.RANGE_KM >= 0) {
            K.fmt("F2",744,374,9,R.RANGE_KM,"ACCENT",2);
          }
          K.fmt("F2",814,374,1,(R.BAT_VOLT_V??0),"ACCENT_2",2);
          K.text("F2",830,374,"V","ACCENT_2",2);
        }
        if ((R.BAT_VOLT_V??0) <= 0) {
          if (R.RANGE_KM >= 0) {
            K.fmt("F2",830,374,9,R.RANGE_KM,"ACCENT",2);
          }
        }
        r0=100;
        r1=Math.floor(divide(((Math.min(100,Math.max(R.BAT_PCT,0)) * 20) + 50),r0));
        for (let i0=0; i0<4; ++i0) {
          if (r1 > i0) {
            K.rect(((i0 * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"risk3",0.96);
          }
          if (r1 <= i0) {
            K.rect(((i0 * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
          }
        }
        for (let i0=0; i0<9; ++i0) {
          if (r1 > (i0 + 4)) {
            K.rect((((i0 + 4) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.96);
          }
          if (r1 <= (i0 + 4)) {
            K.rect((((i0 + 4) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
          }
        }
        for (let i0=0; i0<7; ++i0) {
          if (r1 > (i0 + 13)) {
            K.rect((((i0 + 13) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT_2",0.96);
          }
          if (r1 <= (i0 + 13)) {
            K.rect((((i0 + 13) * 9.484951) + 640.1311687),391.13,7.2085628,13.23,"ACCENT",0.16);
          }
        }
        dx=layout.normal[V]; K.xform(dx,0,1);
        K.unclipRect();
      }
      if (Math.abs(E.target - 4) < .01) {
        r0=E.shift;
        for (let i0=0; i0<8; ++i0) {
          r1=NTM.eo4(((r0 - (mod((i0 * 3),7) * 0.045)) * 2.0));
          if (r1 > 0.005) {
            r2=((mod(i0,2) * 854) * (1 - r1));
            r3=(r2 + (r1 * 854));
            K.rect(r2,(i0 * 60),(Math.min(300,Math.max(r3,0)) - Math.min(300,Math.max(r2,0))),60.5,"COMBAT",1);
            r4=Math.min(854,Math.max(r2,632));
            K.rect(r4,(i0 * 60),((Math.min(222,Math.max((r3 + -632),0)) - r4) + 632),60.5,"COMBAT",1);
            K.clipRect(r2,(i0 * 60),(r1 * 854),60.5);
            K.xform(dx + ((((mod(i0,2) * 2) + -1) * 28) * (1 - r1)),0,1);
            if (R.SPEED < 99.5) {
              K.fmt("F6",183,192,0,R.SPEED,"white4",1);
            }
            if (R.SPEED >= 99.5) {
              K.fmt("F7",183,192,0,R.SPEED,"white4",1);
            }
            K.text("F2",171,269,"km/h","white4",2);
            K.fmt("F2",195,269,0,R.POWER_W,"AMBER",0);
            K.text("F1",177,88,"// SHINJI","AMBER",0);
            K.xform(dx + 0,0,1);
            K.unclipRect();
          }
        }
      }
      if (Math.abs(E.target - 5) < .01) {
        r0=E.shift;
        r2=(NTM.eo4((r0 * 1.25)) * 607.3835941);
        for (let i0=0; i0<8; ++i0) {
          r4=((r2 * 0.96) * Math.sin(i0*0.3926991 + 0.1963495));
          r5=((r2 * ((i0 * 0.24) + -0.96)) + 240);
          K.rect((427 - r4),r5,Math.min(428,Math.max((r4 + -127),0)),((r2 * 0.24) + 0.5),"SHADE",1);
          K.rect(632,r5,Math.min(428,Math.max((r4 + -205),0)),((r2 * 0.24) + 0.5),"SHADE",1);
          K.clipRect((427 - r4),r5,(r4 * 2),((r2 * 0.24) + 0.5));
          K.xform(dx + 0,0,1);
          if (R.SPEED < 99.5) {
            K.fmt("F6",183,192,0,R.SPEED,"white5",1);
          }
          if (R.SPEED >= 99.5) {
            K.fmt("F7",183,192,0,R.SPEED,"white5",1);
          }
          K.text("F2",171,269,"km/h","white5",2);
          K.fmt("F2",195,269,0,R.POWER_W,"LIME",0);
          K.text("F1",177,88,"// EVA-01","LIME",0);
          K.fmt("F5",830,331,2,Math.min(100,Math.max(R.BAT_PCT,0)),"white5",2);
          K.text("F1",830,288,"覚醒出力 // AWAKE","PURPLE",2);
          K.xform(dx + 0,0,1);
          K.unclipRect();
        }
      }
    }
    // common_hud
    if (R.CARD_ANIM < 0.001) {
      r0=E.secs;
      r1=E.run;
      r2=NTM.smooth(E.burst);
      r3=NTM.smooth(E.returnMix);
      // breakthrough
      if (r2 > 0.001) {
        dx=layout.art[V]; K.xform(dx,0,1);
        K.clipRect(265,40,385,376);
        K.xform(dx + 0,0,r2);
        K.poly("p71",456,228,"NITRO_FX",{sx:(((mod((r0 * 1.5),1.0) * 128) + 98) * 0.015625),sy:(((mod((r0 * 1.5),1.0) * 128) + 98) * 0.015625),ang:0,mode:1,lw:3,alpha:(1 - mod((r0 * 1.5),1.0))});
        K.poly("p71",456,228,"NITRO_FX",{sx:(((mod(((r0 * 1.5) + 0.5),1.0) * 128) + 98) * 0.015625),sy:(((mod(((r0 * 1.5) + 0.5),1.0) * 128) + 98) * 0.015625),ang:0,mode:1,lw:3,alpha:(1 - mod(((r0 * 1.5) + 0.5),1.0))});
        K.glow(295,250,80,"RED",((((Math.sin(r0*25.1327412 + 0.0) * 0.5) + 0.5) * 0.5) + 0.32));
        K.line(295,(393 - (mod((r1 * 3),1.0) * 274)),292,(375 - (mod((r1 * 3),1.0) * 274)),"NITRO_FX",2,0.89);
        K.line(286,(393 - (mod(((r1 * 3) + 0.25),1.0) * 274)),283,(375 - (mod(((r1 * 3) + 0.25),1.0) * 274)),"NITRO_FX",3,0.89);
        K.line(277,(393 - (mod(((r1 * 3) + 0.5),1.0) * 274)),274,(375 - (mod(((r1 * 3) + 0.5),1.0) * 274)),"NITRO_FX",4,0.89);
        K.line(268,(393 - (mod(((r1 * 3) + 0.75),1.0) * 274)),265,(375 - (mod(((r1 * 3) + 0.75),1.0) * 274)),"NITRO_FX",5,0.89);
        K.poly("p277",0,0,"NITRO_FX",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:1});
        K.poly("p278",0,0,"NITRO_FX",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:1});
        K.glow(617,250,80,"RED",((((Math.sin(r0*25.1327412 + 0.0) * 0.5) + 0.5) * 0.5) + 0.32));
        K.line(617,(393 - (mod((r1 * 3),1.0) * 274)),620,(375 - (mod((r1 * 3),1.0) * 274)),"NITRO_FX",2,0.89);
        K.line(626,(393 - (mod(((r1 * 3) + 0.25),1.0) * 274)),629,(375 - (mod(((r1 * 3) + 0.25),1.0) * 274)),"NITRO_FX",3,0.89);
        K.line(635,(393 - (mod(((r1 * 3) + 0.5),1.0) * 274)),638,(375 - (mod(((r1 * 3) + 0.5),1.0) * 274)),"NITRO_FX",4,0.89);
        K.line(644,(393 - (mod(((r1 * 3) + 0.75),1.0) * 274)),647,(375 - (mod(((r1 * 3) + 0.75),1.0) * 274)),"NITRO_FX",5,0.89);
        K.poly("p279",0,0,"NITRO_FX",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:1});
        K.poly("p280",0,0,"NITRO_FX",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:1});
        K.xform(dx + 0,0,1);
        K.unclipRect();
        dx=layout.power[V]; K.xform(dx,0,1);
        K.xform(dx + 0,((1 - r2) * 14),r2);
        K.rect(652,201,181,28,"NITRO_BG",1);
        K.text("F1",742,215,"同步突破   /   OVER","NITRO_FX",1);
        K.rect(652,227,181,2,"NITRO_FX",((((Math.sin(r0*25.1327412 + 0.0) * 0.5) + 0.5) * 0.5) + 0.5));
        dx=layout.normal[V]; K.xform(dx,0,1);
        K.rect(16,40,822,2,"NITRO_FX",r2);
        K.rect(16,415,822,2,"RED",r2);
      }
      if (E.launch < 1) {
        K.line((427 - (NTM.eo4(E.launch) * 405)),38,((NTM.eo4(E.launch) * 405) + 427),38,"ACCENT_2",3,(1 - E.launch));
        K.line(((((NTM.eo4(E.launch) * 102) + 68) * -1) + 427),397,((((NTM.eo4(E.launch) * 102) + 53) * -1) + 427),412,"MINT",3,(1 - E.launch));
        K.line(((NTM.eo4(E.launch) * 102) + 495),397,((NTM.eo4(E.launch) * 102) + 480),412,"MINT",3,(1 - E.launch));
      }
    }
    if (E.plug > 0.001) {
      dx=layout.power[V]; K.xform(dx,0,1);
      K.xform(dx + 0,((1 - NTM.smooth(E.plug)) * 9),NTM.smooth(E.plug));
      K.rect(641,198,193,77,"BG",0.96);
      K.text("F1",649,219,"充电","MINT",0);
      if (R.CHARGE_FULL > 0.5) {
        K.text("F2",829,219,"已充满","MINT",2);
      }
      if (R.CHARGE_FULL < 0.5) {
        if (R.CHARGE_REM_MIN >= 0) {
          K.fmt("F2",829,219,5,R.CHARGE_REM_MIN,"MINT",2);
        }
        if (R.CHARGE_REM_MIN < 0) {
          K.text("F1",829,219,"充电中","MINT",2);
        }
      }
      if (R.BAT1_PCT >= 0) {
        K.text("F0",650,252,"B1","ICE",0);
        K.fmt("F1",672,252,2,R.BAT1_PCT,"INK",0);
      }
      if (R.BAT2_PCT >= 0) {
        K.text("F0",747,252,"B2","ICE",0);
        K.fmt("F1",769,252,2,R.BAT2_PCT,"INK",0);
      }
      K.rect(649,270,179,2,"LINE",1);
      K.rect(((mod((R.CHARGE_TIME * 0.64),1) * 110) + 649),270,69,2,"MINT",1);
      dx=layout.normal[V]; K.xform(dx,0,1);
    }
    K.rect(0,418,854,56,"DEEP",0.95);
    if (Math.abs(E.stage - 1) < .01) {
      K.rect(0,416,854,5,"ICE",0.3);
      K.rect(0,417,854,2,"ICE",1);
      K.text("F1",108,447,"TRIP","ICE",0);
      K.text("F1",828,447,"REI // ASSIST","ROSE",2);
    }
    if (Math.abs(E.stage - 2) < .01) {
      K.rect(0,416,854,5,"MINT",0.3);
      K.rect(0,417,854,2,"MINT",1);
      K.text("F1",108,447,"TRIP","MINT",0);
      K.text("F1",828,447,"REI // ECO CRUISE","PALE",2);
    }
    if (Math.abs(E.stage - 3) < .01) {
      K.rect(0,416,854,5,"ACCENT",0.3);
      K.rect(0,417,854,2,"ACCENT",1);
      K.text("F1",108,447,"TRIP","ACCENT",0);
      K.text("F1",828,447,"EVA-02 // SYNC NORMAL","ACCENT_2",2);
      K.diag(420,54,11,"ACCENT",(E.secs * 18),{x0:0,x1:16});
      K.diag(420,54,11,"ACCENT",(E.secs * 18),{x0:838,x1:854});
    }
    if (Math.abs(E.stage - 4) < .01) {
      K.rect(0,416,854,5,"BLUE",0.3);
      K.rect(0,417,854,2,"BLUE",1);
      K.text("F1",108,447,"TRIP","BLUE",0);
      K.text("F1",828,447,"EVA-01 // HIGH SYNC","AMBER",2);
      K.diag(420,54,11,"BLUE",(E.secs * 18),{x0:0,x1:16});
      K.diag(420,54,11,"BLUE",(E.secs * 18),{x0:838,x1:854});
    }
    if (Math.abs(E.stage - 5) < .01) {
      K.rect(0,416,854,5,"PURPLE",0.3);
      K.rect(0,417,854,2,"PURPLE",1);
      K.text("F1",108,447,"TRIP","PURPLE",0);
      K.text("F1",828,447,"EVA-01 // AWAKENED","LIME",2);
      K.diag(420,54,11,"PURPLE",(E.secs * 18),{x0:0,x1:16});
      K.diag(420,54,11,"PURPLE",(E.secs * 18),{x0:838,x1:854});
      K.rect(((mod((E.secs * 0.31),1) * 930) + -76),416,76,3,"LIME",1);
    }
    if (Math.abs(E.stage - 6) < .01) {
      K.rect(0,416,854,5,"RED",0.3);
      K.rect(0,417,854,2,"RED",1);
      K.text("F1",108,447,"TRIP","RED",0);
      K.text("F1",828,447,"CODE 777 // EVA-02","REGEN",2);
      K.diag(420,54,11,"RED",(E.secs * 18),{x0:0,x1:16});
      K.diag(420,54,11,"RED",(E.secs * 18),{x0:838,x1:854});
      K.rect((854 - (mod((E.secs * 0.43),1) * 930)),416,76,3,"risk6",1);
    }
    K.fmt("F2",26,447,4,R.HOUR,"INK",0);
    K.fmt("F1",152,447,13,R.TRIP_KM,"INK",0);
    K.rect(97,436,1,22,"MUTED",0.78);
    K.rect(240,436,1,22,"MUTED",0.78);
    K.rect(364,436,1,22,"MUTED",0.78);
    K.rect(489,436,1,22,"MUTED",0.78);
    K.text("F1",261,447,"F","INK",0);
    if (R.F_TP_BAR > 0) {
      r0=0;
      if (R.F_TP_BAR < 1.85) {
        r0=1;
      }
      if (R.F_TP_BAR > 3.1) {
        r0=1;
      }
      if (R.F_TP_TEMP >= 52) {
        r0=1;
      }
      if (R.F_TP_BAR < 1.55) {
        r0=2;
      }
      if (R.F_TP_BAR > 3.35) {
        r0=2;
      }
      if (R.F_TP_TEMP >= 62) {
        r0=2;
      }
      if (Math.abs(r0 - 0) < .01) {
        K.circle(251,447,3.7,"ACCENT_2",1);
        K.fmt("F1",277,447,1,R.F_TP_BAR,"INK",0);
        K.fmt("F1",357,447,12,R.F_TP_TEMP,"INK_DIM",2);
      }
      if (Math.abs(r0 - 1) < .01) {
        K.circle(251,447,3.7,"AMBER",1);
        K.fmt("F1",277,447,1,R.F_TP_BAR,"AMBER",0);
        K.fmt("F1",357,447,12,R.F_TP_TEMP,"AMBER",2);
      }
      if (Math.abs(r0 - 2) < .01) {
        K.circle(251,447,3.7,"HOT",1);
        K.fmt("F1",277,447,1,R.F_TP_BAR,"HOT",0);
        K.fmt("F1",357,447,12,R.F_TP_TEMP,"HOT",2);
      }
    }
    if (R.F_TP_BAR <= 0) {
      K.circle(251,447,3.7,"MUTED",1);
      K.text("F1",276,447,"--","INK_DIM",0);
    }
    K.text("F1",385,447,"R","INK",0);
    if (R.R_TP_BAR > 0) {
      r0=0;
      if (R.R_TP_BAR < 1.85) {
        r0=1;
      }
      if (R.R_TP_BAR > 3.1) {
        r0=1;
      }
      if (R.R_TP_TEMP >= 52) {
        r0=1;
      }
      if (R.R_TP_BAR < 1.55) {
        r0=2;
      }
      if (R.R_TP_BAR > 3.35) {
        r0=2;
      }
      if (R.R_TP_TEMP >= 62) {
        r0=2;
      }
      if (Math.abs(r0 - 0) < .01) {
        K.circle(375,447,3.7,"ACCENT_2",1);
        K.fmt("F1",401,447,1,R.R_TP_BAR,"INK",0);
        K.fmt("F1",481,447,12,R.R_TP_TEMP,"INK_DIM",2);
      }
      if (Math.abs(r0 - 1) < .01) {
        K.circle(375,447,3.7,"AMBER",1);
        K.fmt("F1",401,447,1,R.R_TP_BAR,"AMBER",0);
        K.fmt("F1",481,447,12,R.R_TP_TEMP,"AMBER",2);
      }
      if (Math.abs(r0 - 2) < .01) {
        K.circle(375,447,3.7,"HOT",1);
        K.fmt("F1",401,447,1,R.R_TP_BAR,"HOT",0);
        K.fmt("F1",481,447,12,R.R_TP_TEMP,"HOT",2);
      }
    }
    if (R.R_TP_BAR <= 0) {
      K.circle(375,447,3.7,"MUTED",1);
      K.text("F1",400,447,"--","INK_DIM",0);
    }
    if ((R.IND_WEATHER_VALID??0) > 0.5) {
      if ((R.WEATHER_ICON??0) >= 20) {
        K.tbIcon((R.WEATHER_ICON??0),498,430,"INK");
        K.fmt("F2",538,447,12,R.AMB_TEMP,"INK",0);
        if ((R.WEATHER_WARN??0) > 0.5) {
          K.rect(501,466,89,2,"HOT",1);
        }
      }
    }
    if (Math.abs(E.gearLabel - 0) < .01) {
      K.text("F2",24,26,"P","AMBER",0);
    }
    if (Math.abs(E.gearLabel - 1) < .01) {
      K.text("F2",24,26,"A","INK",0);
    }
    if (Math.abs(E.gearLabel - 2) < .01) {
      K.text("F2",24,26,"E","INK",0);
    }
    if (Math.abs(E.gearLabel - 3) < .01) {
      K.text("F2",24,26,"D","INK",0);
    }
    if (Math.abs(E.gearLabel - 4) < .01) {
      K.text("F2",24,26,"S","INK",0);
    }
    if (Math.abs(E.gearLabel - 5) < .01) {
      K.text("F2",24,26,"X1","INK",0);
    }
    if (Math.abs(E.gearLabel - 6) < .01) {
      K.text("F2",24,26,"X2","INK",0);
    }
    if (Math.abs(E.gearLabel - 7) < .01) {
      K.text("F2",24,26,"C","INK",0);
    }
    if (Math.abs(E.gearLabel - 8) < .01) {
      K.text("F2",24,26,"ES","INK",0);
    }
    if (Math.abs(E.gearLabel - 9) < .01) {
      K.text("F2",24,26,"F","INK",0);
    }
    if (Math.abs(E.gearLabel - 10) < .01) {
      K.text("F2",24,26,"H","AMBER",0);
    }
    if (Math.abs(E.gearLabel - 11) < .01) {
      K.text("F2",24,26,"R","HOT",0);
    }
    if (E.gearLabel < 0) {
      K.text("F2",24,26,"--","INK_DIM",0);
    }
    if (E.reverse > 0.5) {
      K.text("F1",64,26,"倒车","HOT",0);
    }
    if (E.reverse < 0.5) {
      if (R.CHARGING > 0.5) {
        if (R.CHARGE_FULL > 0.5) {
          K.text("F1",64,26,"已充满","MINT",0);
        }
        if (R.CHARGE_FULL < 0.5) {
          K.text("F1",64,26,"充电中","MINT",0);
        }
      }
      if (R.CHARGING < 0.5) {
        if (R.READY > 0.5) {
          K.text("F0",64,26,"READY","ACCENT_2",0);
        }
        if (R.READY < 0.5) {
          if (Math.abs(R.HILL_HOLD_TAG - 1) < .01) {
            K.text("F1",64,26,"坡驻","AMBER",0);
          }
          if (Math.abs(R.HILL_HOLD_TAG - 1) >= .01) {
            K.text("F1",64,26,"驻车","INK_DIM",0);
          }
        }
      }
    }
    if (R.CARD_ANIM < 0.001) {
      // shift
      if (E.shift < 1) {
        r0=E.shift;
        dx=layout.normal[V]; K.xform(dx,0,1);
        r1=Math.min(1.0,Math.max((1 - (r0 * 4.5454545)),0.0));
        r2=Math.min(1.0,Math.max(((r0 + -0.68) * 3.125),0.0));
        r3=(((r2 * 4) * r2) * r2);
        if (r2 >= 0.5) {
          r3=(1 - ((((1 - r2) * 4) * (1 - r2)) * (1 - r2)));
        }
        r4=(((1 - ((r1 * r1) * r1)) - r3) * 0.68);
        r2=0;
        if (Math.abs(E.target - 1) < .01) {
          r2=((NTM.eo4((r0 * 2.7777778)) * 246) * (1 - NTM.eo4(((r0 + -0.44) * 1.7857143))));
        }
        r3=0;
        if (Math.abs(E.target - 6) < .01) {
          r3=Math.floor(((Math.min(1.0,Math.max((1 - (Math.abs((r0 + -0.23)) * 20.0)),0.0)) * 10) + 0.5));
        }
        if (r3 < 0.5) {
          if (r4 > 0.002) {
            K.rect(0,r2,854,Math.min(480,Math.max((480 - (r2 * 2)),0)),"BG",r4);
          }
        }
        if (Math.abs(r3 - 1) < .01) {
          K.rect(0,0,854,480,"FLASH_1",((r4 * 0.942) + 0.058));
        }
        if (Math.abs(r3 - 2) < .01) {
          K.rect(0,0,854,480,"FLASH_2",((r4 * 0.884) + 0.116));
        }
        if (Math.abs(r3 - 3) < .01) {
          K.rect(0,0,854,480,"FLASH_3",((r4 * 0.826) + 0.174));
        }
        if (Math.abs(r3 - 4) < .01) {
          K.rect(0,0,854,480,"FLASH_4",((r4 * 0.768) + 0.232));
        }
        if (Math.abs(r3 - 5) < .01) {
          K.rect(0,0,854,480,"FLASH_5",((r4 * 0.71) + 0.29));
        }
        if (Math.abs(r3 - 6) < .01) {
          K.rect(0,0,854,480,"FLASH_6",((r4 * 0.652) + 0.348));
        }
        if (Math.abs(r3 - 7) < .01) {
          K.rect(0,0,854,480,"FLASH_7",((r4 * 0.594) + 0.406));
        }
        if (Math.abs(r3 - 8) < .01) {
          K.rect(0,0,854,480,"FLASH_8",((r4 * 0.536) + 0.464));
        }
        if (Math.abs(r3 - 9) < .01) {
          K.rect(0,0,854,480,"FLASH_9",((r4 * 0.478) + 0.522));
        }
        if (Math.abs(r3 - 10) < .01) {
          K.rect(0,0,854,480,"FLASH_10",((r4 * 0.42) + 0.58));
        }
        r1=E.secs;
        if (Math.abs(E.target - 1) < .01) {
          // shift_A
          r2=((NTM.eo4((r0 * 2.7777778)) * 246) * (1 - NTM.eo4(((r0 + -0.44) * 1.7857143))));
          if (r2 > 0.1) {
            K.linearGrad(0,0,854,r2,"DOOR_TOP","DOOR_BASE",{dir:'v',alpha:1});
            K.xform(dx + mod((r1 * 60),22),(r2 + -12),1);
            K.poly("p281",-34,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.poly("p281",230,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.poly("p281",494,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.poly("p281",758,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.xform(dx + 0,0,1);
            K.line(0,r2,854,r2,"white1",2.6,1);
            K.linearGrad(0,(480 - r2),854,r2,"DOOR_TOP","DOOR_BASE",{dir:'v',alpha:1});
            K.xform(dx + mod((r1 * -60),22),(480 - r2),1);
            K.poly("p281",-34,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.poly("p281",230,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.poly("p281",494,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.poly("p281",758,0,"ICE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
            K.xform(dx + 0,0,1);
            K.line(0,(480 - r2),854,(480 - r2),"white1",2.6,1);
          }
          r3=Math.min(1.0,Math.max((1 - (Math.abs((r0 + -0.41)) * 9.0909091)),0.0));
          if (r3 > 0) {
            K.line(0,240,854,240,"white1",(r3 * 8),r3);
          }
          r1=(Math.min(1.0,Math.max(((r0 + -0.02) * 6.25),0.0)) * Math.min(1.0,Math.max(((0.78 - r0) * 5.0),0.0)));
          if (r1 > 0.01) {
            r2=Math.min(1.0,Math.max(((r0 + -0.02) * 1.3157895),0.0));
            r3=((r1 * 0.68) * (1 - NTM.smooth(r2)));
            r4=((r2 * 74.88) * (2 - r2));
            for (let i0=0; i0<3; ++i0) {
              K.circle(427,240,(100 - (i0 * 26)),"BLACK",(r1 * 0.265));
            }
            K.xform(dx + 0,0,r1);
            K.text("F1",427,178,"REI // UNIT-00 ONLINE","ICE",1);
            K.clipRect(380,293,95,19);
            K.sprite("plates",380,293,"white1");
            K.unclipRect();
            if (r3 > 0.01) {
              K.xform(dx + (r4 * -1),0,r3);
              if (Math.abs(E.source - 2) < .01) {
                K.poly("p282",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p283",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 3) < .01) {
                K.poly("p282",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p283",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 4) < .01) {
                K.poly("p282",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p283",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 5) < .01) {
                K.poly("p282",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p283",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 6) < .01) {
                K.poly("p282",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p283",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              K.xform(dx + r4,0,r3);
              K.poly("p282",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              K.poly("p283",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
            }
            K.xform(dx + 0,0,r1);
            K.text("F7",427,240,"A","white1",1);
            K.xform(dx + 0,0,1);
          }
        }
        if (Math.abs(E.target - 2) < .01) {
          const drawSection = (function drawSection() {
            // shift_E
            r2=Math.min(1.0,Math.max((r0 * 1.1904762),0.0));
            r3=(((r2 * 4) * r2) * r2);
            if (r2 >= 0.5) {
              r3=(1 - ((((1 - r2) * 4) * (1 - r2)) * (1 - r2)));
            }
            r2=((1.08 - (r3 * 1.18)) * 480);
            r3=Math.min(1.0,Math.max(((1 - r0) * 4.5454545),0.0));
            r4=E.secs;
            K.linearGrad(0,(r2 + 25),854,70,"LCL_MID","LCL_END",{dir:'v',alpha:1});
            {
              const points = [{op:"M",x:0.0,y:((r2 + (Math.sin((r4 * 10)*1.0 + 0.0) * 18)) + (Math.sin((0.0 - (r4 * 14))*1.0 + 1.5707963) * 7))}];
              for (let i0=1; i0<41; ++i0) {
                points.push({op:"L",x:(i0 * 13.34375),y:((r2 + (Math.sin(((i0 * 0.2208932) + (r4 * 10))*1.0 + 0.0) * 18)) + (Math.sin(((i0 * 0.3926991) - (r4 * 14))*1.0 + 1.5707963) * 7))});
              }
              K.path(points,"MINT",{lw:7.5,alpha:(r3 * 0.32)});
              K.path(points,"white2",{lw:3.2,alpha:r3});
              points.push({op:"L",x:533.75,y:(r2 + 25)});
              points.push({op:"L",x:0.0,y:(r2 + 25)});
              K.path(points,"MINT",{fill:true,alpha:(r3 * 0.24)});
            }
            {
              const points = [{op:"M",x:533.75,y:((r2 + (Math.sin(((r4 * 10) + 8.8357293)*1.0 + 0.0) * 18)) + (Math.sin((15.7079633 - (r4 * 14))*1.0 + 1.5707963) * 7))}];
              for (let i0=41; i0<65; ++i0) {
                points.push({op:"L",x:(i0 * 13.34375),y:((r2 + (Math.sin(((i0 * 0.2208932) + (r4 * 10))*1.0 + 0.0) * 18)) + (Math.sin(((i0 * 0.3926991) - (r4 * 14))*1.0 + 1.5707963) * 7))});
              }
              K.path(points,"MINT",{lw:7.5,alpha:(r3 * 0.32)});
              K.path(points,"white2",{lw:3.2,alpha:r3});
              points.push({op:"L",x:854.0,y:(r2 + 25)});
              points.push({op:"L",x:533.75,y:(r2 + 25)});
              K.path(points,"MINT",{fill:true,alpha:(r3 * 0.24)});
            }
            K.xform(dx + 0,0,r3);
            r1=((Math.sin(r4*4 + 0) * 3) + 690.3305664);
            r5=((r2 + 99.6246338) - mod(((r0 * 130) + 5.2624512),120));
            K.arc(r1,r5,5.3467941,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.7109741),(r5 + -1.9248459),0.8020191,"white2",1);
            r1=((Math.sin(r4*4 + 1) * 3) + 89.5099792);
            r5=((r2 + 41.5359497) - mod(((r0 * 130) + 18.7792969),120));
            K.arc(r1,r5,6.306572,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.018103),(r5 + -2.2703659),0.9459858,"white2",1);
            r1=((Math.sin(r4*4 + 2) * 3) + 105.0820312);
            r5=((r2 + 2.1697998) - mod(((r0 * 130) + 28.1011963),120));
            K.arc(r1,r5,8.9686584,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.8699707),(r5 + -3.228717),1.3452988,"white2",1);
            r1=((Math.sin(r4*4 + 3) * 3) + 571.2923279);
            r5=((r2 + 76.1459351) - mod(((r0 * 130) + 25.0689697),120));
            K.arc(r1,r5,8.5314407,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.730061),(r5 + -3.0713187),1.2797161,"white2",1);
            r1=((Math.sin(r4*4 + 4) * 3) + 538.5193481);
            r5=((r2 + 12.9928589) - mod(((r0 * 130) + 13.7850952),120));
            K.arc(r1,r5,10.6101379,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.3952441),(r5 + -3.8196497),1.5915207,"white2",1);
            r1=((Math.sin(r4*4 + 5) * 3) + 301.7980957);
            r5=((r2 + 14.0029907) - mod(((r0 * 130) + 52.8469849),120));
            K.arc(r1,r5,4.7377243,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.5160718),(r5 + -1.7055807),0.7106586,"white2",1);
            r1=((Math.sin(r4*4 + 6) * 3) + 233.1898499);
            r5=((r2 + 76.1672974) - mod(((r0 * 130) + 42.5811768),120));
            K.arc(r1,r5,4.8482285,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.5514331),(r5 + -1.7453622),0.7272343,"white2",1);
            r1=((Math.sin(r4*4 + 7) * 3) + 783.2807312);
            r5=((r2 + 72.7615356) - mod(((r0 * 130) + 28.4033203),120));
            K.arc(r1,r5,3.6184158,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.1578931),(r5 + -1.3026297),0.5427624,"white2",1);
            r1=((Math.sin(r4*4 + 8) * 3) + 382.2124329);
            r5=((r2 + 53.1997681) - mod(((r0 * 130) + 12.5564575),120));
            K.arc(r1,r5,10.6454163,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.4065332),(r5 + -3.8323499),1.5968124,"white2",1);
            r1=((Math.sin(r4*4 + 9) * 3) + 537.1510925);
            r5=((r2 + 27.0294189) - mod(((r0 * 130) + 39.1854858),120));
            K.arc(r1,r5,8.8406448,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.8290063),(r5 + -3.1826321),1.3260967,"white2",1);
            r1=((Math.sin(r4*4 + 10) * 3) + 821.8003845);
            r5=((r2 + 33.4381104) - mod(((r0 * 130) + 47.3913574),120));
            K.arc(r1,r5,4.9471893,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.5831006),(r5 + -1.7809882),0.7420784,"white2",1);
            r1=((Math.sin(r4*4 + 11) * 3) + 320.276062);
            r5=((r2 + 25.8209229) - mod(((r0 * 130) + 18.2473755),120));
            K.arc(r1,r5,6.595932,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.1106982),(r5 + -2.3745355),0.9893898,"white2",1);
            r1=((Math.sin(r4*4 + 12) * 3) + 283.4634705);
            r5=((r2 + 74.899292) - mod(((r0 * 130) + 56.4871216),120));
            K.arc(r1,r5,5.4506836,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.7442187),(r5 + -1.9622461),0.8176025,"white2",1);
            r1=((Math.sin(r4*4 + 13) * 3) + 197.0939636);
            r5=((r2 + 50.78125) - mod(((r0 * 130) + 42.9592896),120));
            K.arc(r1,r5,9.4529572,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.0249463),(r5 + -3.4030646),1.4179436,"white2",1);
            r1=((Math.sin(r4*4 + 14) * 3) + 310.1640015);
            r5=((r2 + 79.3045044) - mod(((r0 * 130) + 23.8641357),120));
            K.arc(r1,r5,6.630043,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.1216138),(r5 + -2.3868155),0.9945065,"white2",1);
            r1=((Math.sin(r4*4 + 15) * 3) + 528.6288147);
            r5=((r2 + 15.5899048) - mod(((r0 * 130) + 5.1013184),120));
            K.arc(r1,r5,4.3269653,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.3846289),(r5 + -1.5577075),0.6490448,"white2",1);
            r1=((Math.sin(r4*4 + 16) * 3) + 495.7385559);
            r5=((r2 + 18.7606812) - mod(((r0 * 130) + 50.3540039),120));
            K.arc(r1,r5,5.2371979,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.6759033),(r5 + -1.8853912),0.7855797,"white2",1);
            r1=((Math.sin(r4*4 + 17) * 3) + 799.8952637);
            r5=((r2 + 35.5880737) - mod(((r0 * 130) + 23.8348389),120));
            K.arc(r1,r5,11.2525406,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.600813),(r5 + -4.0509146),1.6878811,"white2",1);
            r1=((Math.sin(r4*4 + 18) * 3) + 14.2559204);
            r5=((r2 + 59.0881348) - mod(((r0 * 130) + 34.8248291),120));
            K.arc(r1,r5,7.9167938,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.533374),(r5 + -2.8500458),1.1875191,"white2",1);
            r1=((Math.sin(r4*4 + 19) * 3) + 182.5122681);
            r5=((r2 + 6.3995361) - mod(((r0 * 130) + 21.2136841),120));
            K.arc(r1,r5,9.003418,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.8810938),(r5 + -3.2412305),1.3505127,"white2",1);
            r1=((Math.sin(r4*4 + 20) * 3) + 208.7958069);
            r5=((r2 + 96.5682983) - mod(((r0 * 130) + 26.1776733),120));
            K.arc(r1,r5,4.327095,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.3846704),(r5 + -1.5577542),0.6490643,"white2",1);
            r1=((Math.sin(r4*4 + 21) * 3) + 592.1289062);
            r5=((r2 + 79.5425415) - mod(((r0 * 130) + 56.3973999),120));
            K.arc(r1,r5,4.8418732,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.5493994),(r5 + -1.7430743),0.726281,"white2",1);
            r1=((Math.sin(r4*4 + 22) * 3) + 635.6785278);
            r5=((r2 + 78.1311035) - mod(((r0 * 130) + 28.3914185),120));
            K.arc(r1,r5,8.0213318,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.5668262),(r5 + -2.8876794),1.2031998,"white2",1);
            r1=((Math.sin(r4*4 + 23) * 3) + 523.0385132);
            r5=((r2 + 97.3342896) - mod(((r0 * 130) + 4.3624878),120));
            K.arc(r1,r5,7.8567429,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.5141577),(r5 + -2.8284274),1.1785114,"white2",1);
            r1=((Math.sin(r4*4 + 24) * 3) + 655.1077576);
            r5=((r2 + 7.7468872) - mod(((r0 * 130) + 10.4754639),120));
            K.arc(r1,r5,9.0335083,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.8907227),(r5 + -3.252063),1.3550262,"white2",1);
            r1=((Math.sin(r4*4 + 25) * 3) + 341.2168884);
            r5=((r2 + 7.043457) - mod(((r0 * 130) + 3.0349731),120));
            K.arc(r1,r5,7.1527328,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.2888745),(r5 + -2.5749838),1.0729099,"white2",1);
            r1=((Math.sin(r4*4 + 26) * 3) + 579.7233887);
            r5=((r2 + 81.4086914) - mod(((r0 * 130) + 9.3429565),120));
            K.arc(r1,r5,11.744751,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.7583203),(r5 + -4.2281104),1.7617126,"white2",1);
            r1=((Math.sin(r4*4 + 27) * 3) + 184.8187561);
            r5=((r2 + 51.4572144) - mod(((r0 * 130) + 52.9293823),120));
            K.arc(r1,r5,10.0184479,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.2059033),(r5 + -3.6066412),1.5027672,"white2",1);
            r1=((Math.sin(r4*4 + 28) * 3) + 366.1582336);
            r5=((r2 + 20.5383301) - mod(((r0 * 130) + 4.7003174),120));
            K.arc(r1,r5,11.586647,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.7077271),(r5 + -4.1711929),1.7379971,"white2",1);
            r1=((Math.sin(r4*4 + 29) * 3) + 138.9365845);
            r5=((r2 + 58.2504272) - mod(((r0 * 130) + 48.298645),120));
            K.arc(r1,r5,10.7092285,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -3.4269531),(r5 + -3.8553223),1.6063843,"white2",1);
            r1=((Math.sin(r4*4 + 30) * 3) + 164.0343018);
            r5=((r2 + 74.609375) - mod(((r0 * 130) + 2.1478271),120));
            K.arc(r1,r5,5.9209747,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.8947119),(r5 + -2.1315509),0.8881462,"white2",1);
            r1=((Math.sin(r4*4 + 31) * 3) + 500.5600281);
            r5=((r2 + 93.8598633) - mod(((r0 * 130) + 49.9090576),120));
            K.arc(r1,r5,6.283226,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.0106323),(r5 + -2.2619614),0.9424839,"white2",1);
            r1=((Math.sin(r4*4 + 32) * 3) + 170.5888977);
            r5=((r2 + 90.7150269) - mod(((r0 * 130) + 29.2694092),120));
            K.arc(r1,r5,7.2981262,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.3354004),(r5 + -2.6273254),1.0947189,"white2",1);
            r1=((Math.sin(r4*4 + 33) * 3) + 354.2218323);
            r5=((r2 + 58.8363647) - mod(((r0 * 130) + 30.7223511),120));
            K.arc(r1,r5,7.2642746,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.3245679),(r5 + -2.6151389),1.0896412,"white2",1);
            r1=((Math.sin(r4*4 + 34) * 3) + 519.4419556);
            r5=((r2 + 51.109314) - mod(((r0 * 130) + 55.428772),120));
            K.arc(r1,r5,8.6720352,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -2.7750513),(r5 + -3.1219327),1.3008053,"white2",1);
            r1=((Math.sin(r4*4 + 35) * 3) + 622.4520569);
            r5=((r2 + 18.0831909) - mod(((r0 * 130) + 36.630249),120));
            K.arc(r1,r5,4.5625,0,360,"PALE",1.6,0.74);
            K.circle((r1 + -1.46),(r5 + -1.6425),0.684375,"white2",1);
            K.xform(dx + 0,0,1);
            r1=(Math.min(1.0,Math.max(((r0 + -0.04) * 6.25),0.0)) * Math.min(1.0,Math.max(((0.8 - r0) * 5.0),0.0)));
            if (r1 > 0.01) {
              r2=Math.min(1.0,Math.max(((r0 + -0.04) * 1.3157895),0.0));
              r3=((r1 * 0.68) * (1 - NTM.smooth(r2)));
              r4=((r2 * 74.88) * (2 - r2));
              for (let i0=0; i0<3; ++i0) {
                K.circle(427,240,(100 - (i0 * 26)),"BLACK",(r1 * 0.265));
              }
              K.xform(dx + 0,0,r1);
              K.text("F1",427,178,"UNIT-00 // LCL ECO","MINT",1);
              K.clipRect(380,293,95,19);
              K.sprite("plates",380,274,"white2");
              K.unclipRect();
              if (r3 > 0.01) {
                K.xform(dx + (r4 * -1),0,r3);
                if (Math.abs(E.source - 1) < .01) {
                  K.poly("p284",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                }
                if (Math.abs(E.source - 3) < .01) {
                  K.poly("p284",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                }
                if (Math.abs(E.source - 4) < .01) {
                  K.poly("p284",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                }
                if (Math.abs(E.source - 5) < .01) {
                  K.poly("p284",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                }
                if (Math.abs(E.source - 6) < .01) {
                  K.poly("p284",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                }
                K.xform(dx + r4,0,r3);
                K.poly("p284",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              K.xform(dx + 0,0,r1);
              K.text("F7",427,240,"E","white2",1);
              K.xform(dx + 0,0,1);
            }
          });
          drawSection();
        }
        if (Math.abs(E.target - 3) < .01) {
          // shift_D
          r1=((Math.min(1.0,Math.max((r0 * 1.2195122),0.0)) * 1214) + -120);
          for (let i0=0; i0<10; ++i0) {
            r2=Math.floor(((r1 - (((i0 * 58.8897275) + -240) * 0.16)) * 0.0196078));
            for (let i1=0; i1<3; ++i1) {
              r3=((r2 - i1) * 51);
              r4=((i0 + (mod(((r2 - i1) + 8),2) * 0.5)) * 58.8897275);
              r5=(((r1 - r3) - ((r4 + -240) * 0.16)) * 0.0074074);
              if (r5 > 0.01) {
                if (r5 < 0.96) {
                  r5=Math.sin(r5*3.1415927 + 0.0);
                  K.poly("p285",r3,r4,"ACCENT",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:(r5 * 0.34)});
                  K.poly("p285",r3,r4,"white3",{sx:1,sy:1,ang:0,mode:1,lw:2.2,alpha:r5});
                }
              }
            }
          }
          r1=(Math.min(1.0,Math.max(((r0 + -0.04) * 6.25),0.0)) * Math.min(1.0,Math.max(((0.86 - r0) * 5.0),0.0)));
          if (r1 > 0.01) {
            r2=Math.min(1.0,Math.max(((r0 + -0.04) * 1.2195122),0.0));
            r3=((r1 * 0.68) * (1 - NTM.smooth(r2)));
            r4=((r2 * 74.88) * (2 - r2));
            for (let i0=0; i0<3; ++i0) {
              K.circle(427,240,(100 - (i0 * 26)),"BLACK",(r1 * 0.265));
            }
            K.xform(dx + 0,0,r1);
            K.text("F1",427,178,"SYNCHRO MATRIX // EVA-02","ACCENT",1);
            K.clipRect(380,293,95,19);
            K.sprite("plates",380,255,"white3");
            K.unclipRect();
            if (r3 > 0.01) {
              K.xform(dx + (r4 * -1),0,r3);
              if (Math.abs(E.source - 1) < .01) {
                K.poly("p286",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p287",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 2) < .01) {
                K.poly("p286",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p287",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 4) < .01) {
                K.poly("p286",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p287",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 5) < .01) {
                K.poly("p286",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p287",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 6) < .01) {
                K.poly("p286",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p287",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              K.xform(dx + r4,0,r3);
              K.poly("p286",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              K.poly("p287",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
            }
            K.xform(dx + 0,0,r1);
            K.text("F7",427,240,"D","white3",1);
            K.xform(dx + 0,0,1);
          }
        }
        if (Math.abs(E.target - 4) < .01) {
          // shift_S
          for (let i0=0; i0<8; ++i0) {
            r2=NTM.eo4(((r0 - (mod((i0 * 3),7) * 0.045)) * 2.0));
            if (r2 > 0.005) {
              if (r2 < 1) {
                r3=((r2 + (mod(i0,2) * (1 - (r2 * 2)))) * 854);
                r4=Math.min(1.0,Math.max(((r3 + -300) * 0.003012),0.0));
                r5=mod(i0,2);
                if (Math.abs(E.stage - 4) < .01) {
                  r5=(1 - mod(i0,2));
                }
                K.rect((((r4 * 332) * r5) + 300),(i0 * 60),((r4 + (r5 * (1 - (r4 * 2)))) * 332),60.5,"BG",0.72);
                K.line(r3,(i0 * 60),r3,((i0 * 60) + 60.5),"white4",4,1);
              }
            }
          }
          r2=Math.min(1.0,Math.max(((1 - r0) * 2.8571429),0.0));
          r3=(r2 * ((Math.sin(r1*28 + 0.0) * 0.24) + 0.76));
          K.rect(0,56,854,32,"COMBAT",(r2 * 0.92));
          K.xform(dx + mod((r1 * 90),18),56,r3);
          K.poly("p288",-25,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",191,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",407,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",623,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",839,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.xform(dx + 0,0,1);
          K.xform(dx + mod((r1 * -90),18),81,r3);
          K.poly("p288",-25,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",191,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",407,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",623,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",839,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.xform(dx + 0,0,1);
          K.xform(dx + 0,0,r3);
          K.text("F1",427,72,"EVA-01 // 加速 // PILOT IKARI","BLUE",1);
          K.xform(dx + 0,0,1);
          K.rect(0,380,854,32,"COMBAT",(r2 * 0.92));
          K.xform(dx + mod((r1 * -90),18),380,r3);
          K.poly("p288",-25,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",191,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",407,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",623,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",839,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.xform(dx + 0,0,1);
          K.xform(dx + mod((r1 * 90),18),405,r3);
          K.poly("p288",-25,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",191,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",407,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",623,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.poly("p288",839,0,"BLUE",{sx:1,sy:1,ang:0,mode:0,lw:1,alpha:1});
          K.xform(dx + 0,0,1);
          K.xform(dx + 0,0,r3);
          K.text("F1",427,396,"EVA-01 // 加速 // PILOT IKARI","BLUE",1);
          K.xform(dx + 0,0,1);
          r1=(Math.min(1.0,Math.max(((r0 + -0.01) * 6.25),0.0)) * Math.min(1.0,Math.max(((0.76 - r0) * 5.0),0.0)));
          if (r1 > 0.01) {
            r2=Math.min(1.0,Math.max(((r0 + -0.01) * 1.3333333),0.0));
            r3=((r1 * 0.68) * (1 - NTM.smooth(r2)));
            r4=((r2 * 74.88) * (2 - r2));
            for (let i0=0; i0<3; ++i0) {
              K.circle(427,240,(100 - (i0 * 26)),"BLACK",(r1 * 0.265));
            }
            K.xform(dx + 0,0,r1);
            K.text("F1",427,178,"SHINJI // COMBAT SYNC","BLUE",1);
            K.clipRect(380,293,95,19);
            K.sprite("plates",380,236,"white4");
            K.unclipRect();
            if (r3 > 0.01) {
              K.xform(dx + (r4 * -1),0,r3);
              if (Math.abs(E.source - 1) < .01) {
                K.poly("p289",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p290",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 2) < .01) {
                K.poly("p289",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p290",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 3) < .01) {
                K.poly("p289",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p290",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 5) < .01) {
                K.poly("p289",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p290",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 6) < .01) {
                K.poly("p289",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p290",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              K.xform(dx + r4,0,r3);
              K.poly("p289",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              K.poly("p290",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
            }
            K.xform(dx + 0,0,r1);
            K.text("F7",427,240,"S","white4",1);
            K.xform(dx + 0,0,1);
          }
        }
        if (Math.abs(E.target - 5) < .01) {
          // shift_X1
          r2=NTM.eo4((r0 * 1.25));
          r3=(((1 - r2) * 1.15) + 0.3926991);
          r4=Math.min(1.0,Math.max(((1 - r0) * 3.5714286),0.0));
          r5=(r2 * 4.7451843);
          K.poly("p117",427,240,"PURPLE",{sx:r5,sy:r5,ang:r3,mode:1,lw:8,alpha:(r4 * 0.3)});
          K.poly("p117",427,240,"white5",{sx:r5,sy:r5,ang:r3,mode:1,lw:4,alpha:r4});
          r5=(r2 * 4.0808585);
          K.poly("p117",427,240,"LIME",{sx:r5,sy:r5,ang:(r3 + 0.12),mode:1,lw:8,alpha:(r4 * 0.252)});
          K.poly("p117",427,240,"LIME",{sx:r5,sy:r5,ang:(r3 + 0.12),mode:1,lw:2.2,alpha:(r4 * 0.84)});
          r5=(r2 * 3.4165327);
          K.poly("p117",427,240,"PURPLE",{sx:r5,sy:r5,ang:(r3 + 0.24),mode:1,lw:8,alpha:(r4 * 0.204)});
          K.poly("p117",427,240,"PURPLE",{sx:r5,sy:r5,ang:(r3 + 0.24),mode:1,lw:2.2,alpha:(r4 * 0.68)});
          r5=(r2 * 2.7522069);
          K.poly("p117",427,240,"LIME",{sx:r5,sy:r5,ang:(r3 + 0.36),mode:1,lw:8,alpha:(r4 * 0.156)});
          K.poly("p117",427,240,"LIME",{sx:r5,sy:r5,ang:(r3 + 0.36),mode:1,lw:2.2,alpha:(r4 * 0.52)});
          r5=(r2 * 2.0878811);
          K.poly("p117",427,240,"PURPLE",{sx:r5,sy:r5,ang:(r3 + 0.48),mode:1,lw:8,alpha:(r4 * 0.108)});
          K.poly("p117",427,240,"PURPLE",{sx:r5,sy:r5,ang:(r3 + 0.48),mode:1,lw:2.2,alpha:(r4 * 0.36)});
          r1=(Math.min(1.0,Math.max(((r0 + -0.02) * 6.25),0.0)) * Math.min(1.0,Math.max(((0.82 - r0) * 5.0),0.0)));
          if (r1 > 0.01) {
            r2=Math.min(1.0,Math.max(((r0 + -0.02) * 1.25),0.0));
            r3=((r1 * 0.68) * (1 - NTM.smooth(r2)));
            r4=((r2 * 97.92) * (2 - r2));
            for (let i0=0; i0<3; ++i0) {
              K.circle(427,240,(100 - (i0 * 26)),"BLACK",(r1 * 0.265));
            }
            K.xform(dx + 0,0,r1);
            K.text("F1",427,178,"EVA-01 // AWAKENING","PURPLE",1);
            K.clipRect(380,293,95,19);
            K.sprite("plates",380,217,"white5");
            K.unclipRect();
            if (r3 > 0.01) {
              K.xform(dx + (r4 * -1),0,r3);
              if (Math.abs(E.source - 1) < .01) {
                K.poly("p291",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p292",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p293",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 2) < .01) {
                K.poly("p291",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p292",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p293",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 3) < .01) {
                K.poly("p291",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p292",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p293",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 4) < .01) {
                K.poly("p291",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p292",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p293",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 6) < .01) {
                K.poly("p291",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p292",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p293",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              K.xform(dx + r4,0,r3);
              K.poly("p291",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              K.poly("p292",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              K.poly("p293",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
            }
            K.xform(dx + 0,0,r1);
            K.text("F7",427,240,"X1","white5",1);
            K.xform(dx + 0,0,1);
          }
        }
        if (Math.abs(E.target - 6) < .01) {
          // shift_X2
          r2=NTM.eo4(((r0 + -0.2) * 1.4705882));
          r3=0;
          if (r0 > 0.16) {
            r3=(Math.min(1.0,Math.max(((0.72 - r0) * 1.7857143),0.0)) * 7);
          }
          K.xform(dx + (r3 * Math.sin(r1*110 + 0.0)),(r3 * Math.sin(r1*128 + 1.5707963)),1);
          if (r0 > 0.2) {
            if (r0 < 0.86) {
              for (let i0=0; i0<12; ++i0) {
                r3=(r2 * ((mod(i0,3) * 140) + 360));
                r4=((r3 * Math.sin(((i0 * 0.5235988) + 0.0617994)*1.0 + 1.5707963)) + 427);
                r5=((r3 * Math.sin(((i0 * 0.5235988) + 0.0617994)*1.0 + 0.0)) + 240);
                r3=(((i0 * 0.5235988) + -0.2) + ((r2 * (1 - (mod(i0,2) * 2))) * ((mod(i0,4) * 0.1) + 0.28)));
                K.poly("p294",r4,r5,"BG",{sx:1,sy:1,ang:r3,mode:0,lw:1,alpha:((Math.min(1.0,Math.max(((0.86 - r0) * 2.4390244),0.0)) * 0.76) * Math.min(1.0,Math.max(((r0 + -0.23) * 20.0),0.0)))});
                if (Math.abs(mod(i0,2) - 0) < .01) {
                  K.poly("p294",r4,r5,"REGEN",{sx:1,sy:1,ang:r3,mode:1,lw:2.2,alpha:(Math.min(1.0,Math.max(((0.86 - r0) * 2.4390244),0.0)) * 0.9)});
                }
                if (Math.abs(mod(i0,2) - 1) < .01) {
                  K.poly("p294",r4,r5,"RED",{sx:1,sy:1,ang:r3,mode:1,lw:2.2,alpha:(Math.min(1.0,Math.max(((0.86 - r0) * 2.4390244),0.0)) * 0.9)});
                }
              }
            }
          }
          if (r0 < 0.45) {
            r3=Math.min(1.0,Math.max(((0.45 - r0) * 4.3478261),0.0));
            r4=(1 - Math.min(1.0,Math.max((r0 * 3.8461538),0.0)));
            r4=(1 - ((r4 * r4) * r4));
            r5=(r4 * 854);
            K.line(0,0,r5,(r4 * 480),"REGEN",(r3 * 14),r3);
            K.line(0,0,r5,(r4 * 480),"white6",(r3 * 4.5),r3);
            r4=(1 - Math.min(1.0,Math.max(((r0 + -0.06) * 4.5454545),0.0)));
            r4=(1 - ((r4 * r4) * r4));
            r5=((r4 * -854) + 854);
            K.line(854,0,r5,(r4 * 480),"RED",(r3 * 14),r3);
            K.line(854,0,r5,(r4 * 480),"white6",(r3 * 4.5),r3);
          }
          if (r0 > 0.16) {
            if (r0 < 0.88) {
              r3=Math.sin(((r0 + -0.16) * 1.3888889)*3.1415927 + 0.0);
              for (let i0=0; i0<8; ++i0) {
                {
                  const points = [{op:"M",x:427,y:240.0}];
                  for (let i1=1; i1<5; ++i1) {
                    points.push({op:"L",x:((Math.sin((((i0 * 0.7853982) + 0.18) + (Math.sin((((r1 * 55) + (i0 * 9)) + (i1 * 5))*1.0 + 0.0) * 0.22))*1.0 + 1.5707963) * ((i1 * 105) * r2)) + 427),y:(((Math.sin((((i0 * 0.7853982) + 0.18) + (Math.sin((((r1 * 55) + (i0 * 9)) + (i1 * 5))*1.0 + 0.0) * 0.22))*1.0 + 0.0) * ((i1 * 105) * r2)) * 0.72) + 240)});
                  }
                  K.path(points,"REGEN",{lw:3.2,alpha:r3});
                  K.path(points,"white6",{lw:1.4,alpha:r3});
                }
              }
            }
          }
          K.xform(dx + 0,0,1);
          r1=(Math.min(1.0,Math.max(((r0 + -0.14) * 6.25),0.0)) * Math.min(1.0,Math.max(((0.86 - r0) * 5.0),0.0)));
          if (r1 > 0.01) {
            r2=Math.min(1.0,Math.max(((r0 + -0.14) * 1.3888889),0.0));
            r3=((r1 * 0.68) * (1 - NTM.smooth(r2)));
            r4=((r2 * 97.92) * (2 - r2));
            for (let i0=0; i0<3; ++i0) {
              K.circle(427,240,(100 - (i0 * 26)),"BLACK",(r1 * 0.265));
            }
            K.xform(dx + 0,0,r1);
            K.text("F1",427,178,"BACK DOOR // CODE: 777","RED",1);
            K.clipRect(380,293,95,19);
            K.sprite("plates",380,198,"white6");
            K.unclipRect();
            if (r3 > 0.01) {
              K.xform(dx + (r4 * -1),0,r3);
              if (Math.abs(E.source - 1) < .01) {
                K.poly("p291",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p295",427,240,"ICE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 2) < .01) {
                K.poly("p291",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p295",427,240,"MINT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 3) < .01) {
                K.poly("p291",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p295",427,240,"ACCENT",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 4) < .01) {
                K.poly("p291",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p295",427,240,"BLUE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              if (Math.abs(E.source - 5) < .01) {
                K.poly("p291",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
                K.poly("p295",427,240,"PURPLE",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              }
              K.xform(dx + r4,0,r3);
              K.poly("p291",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
              K.poly("p295",427,240,"RED",{sx:1,sy:1,ang:0,mode:2,lw:2.4,alpha:1});
            }
            K.xform(dx + 0,0,r1);
            K.text("F7",427,240,"X2","white6",1);
            K.xform(dx + 0,0,1);
          }
        }
      }
    }
    K.rect(148,0,165,10,"BG",0.67);
    K.rect(558,0,215,10,"BG",0.67);
  }
  // direction
  if (E.left > 0.001) {
    r0=(NTM.smooth(E.left) * (((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.81) + 0.19));
    r1=(r0 * ((NTM.smooth((E.flash * 11.1111111)) * 0.45) + 0.55));
    K.line(358,10,351,18,"ACCENT_2",3.7,r1);
    K.line(358,26,351,18,"ACCENT_2",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.055) * 11.1111111)) * 0.45) + 0.55));
    K.line(344,10,337,18,"ACCENT_2",3.7,r1);
    K.line(344,26,337,18,"ACCENT_2",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.11) * 11.1111111)) * 0.45) + 0.55));
    K.line(330,10,323,18,"ACCENT_2",3.7,r1);
    K.line(330,26,323,18,"ACCENT_2",3.7,r1);
    K.rect(0,43,4,368,"ACCENT_2",r0);
    K.glow(2,213,92,"ACCENT_2",(r0 * 0.64));
    K.rect(6,165,7,100,"ACCENT_2",r0);
    K.rect(10,37,105,2,"ACCENT_2",r0);
  }
  if (E.hazard > 0.001) {
    r0=(NTM.smooth(E.hazard) * (((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.81) + 0.19));
    r1=(r0 * ((NTM.smooth((E.flash * 11.1111111)) * 0.45) + 0.55));
    K.line(358,10,351,18,"AMBER",3.7,r1);
    K.line(358,26,351,18,"AMBER",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.055) * 11.1111111)) * 0.45) + 0.55));
    K.line(344,10,337,18,"AMBER",3.7,r1);
    K.line(344,26,337,18,"AMBER",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.11) * 11.1111111)) * 0.45) + 0.55));
    K.line(330,10,323,18,"AMBER",3.7,r1);
    K.line(330,26,323,18,"AMBER",3.7,r1);
    K.rect(0,43,4,368,"AMBER",r0);
    K.glow(2,213,92,"AMBER",(r0 * 0.64));
    K.rect(6,165,7,100,"AMBER",r0);
    K.rect(10,37,105,2,"AMBER",r0);
  }
  if (E.right > 0.001) {
    r0=(NTM.smooth(E.right) * (((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.81) + 0.19));
    r1=(r0 * ((NTM.smooth((E.flash * 11.1111111)) * 0.45) + 0.55));
    K.line(496,10,503,18,"ACCENT_2",3.7,r1);
    K.line(496,26,503,18,"ACCENT_2",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.055) * 11.1111111)) * 0.45) + 0.55));
    K.line(510,10,517,18,"ACCENT_2",3.7,r1);
    K.line(510,26,517,18,"ACCENT_2",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.11) * 11.1111111)) * 0.45) + 0.55));
    K.line(524,10,531,18,"ACCENT_2",3.7,r1);
    K.line(524,26,531,18,"ACCENT_2",3.7,r1);
    K.rect(850,43,4,368,"ACCENT_2",r0);
    K.glow(852,213,92,"ACCENT_2",(r0 * 0.64));
    K.rect(841,165,7,100,"ACCENT_2",r0);
    K.rect(739,37,105,2,"ACCENT_2",r0);
  }
  if (E.hazard > 0.001) {
    r0=(NTM.smooth(E.hazard) * (((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.81) + 0.19));
    r1=(r0 * ((NTM.smooth((E.flash * 11.1111111)) * 0.45) + 0.55));
    K.line(496,10,503,18,"AMBER",3.7,r1);
    K.line(496,26,503,18,"AMBER",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.055) * 11.1111111)) * 0.45) + 0.55));
    K.line(510,10,517,18,"AMBER",3.7,r1);
    K.line(510,26,517,18,"AMBER",3.7,r1);
    r1=(r0 * ((NTM.smooth(((E.flash + -0.11) * 11.1111111)) * 0.45) + 0.55));
    K.line(524,10,531,18,"AMBER",3.7,r1);
    K.line(524,26,531,18,"AMBER",3.7,r1);
    K.rect(850,43,4,368,"AMBER",r0);
    K.glow(852,213,92,"AMBER",(r0 * 0.64));
    K.rect(841,165,7,100,"AMBER",r0);
    K.rect(739,37,105,2,"AMBER",r0);
  }
  if (E.reverse > 0.5) {
    K.rect(14,39,826,3,"HOT",0.75);
    K.rect(14,416,826,3,"HOT",0.75);
  }
});
const leftMenu = (function leftMenu(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  if (E.menu > 0.001) {
    K.xform(dx + 0,((1 - NTM.smooth(E.menu)) * 36),NTM.smooth(E.menu));
    K.rect(0,418,854,62,"DEEP",1);
    K.rect(17,419,820,1,"LINE",1);
    K.rect(((E.pos * 137) + 18),426,131,45,"ACCENT",0.15);
    K.rect(((E.pos * 137) + 18),468,131,3,"ACCENT",1);
    K.text("F0",30,447,"00","ACCENT",0);
    K.text("F2",70,447,"讯息","INK",0);
    K.rect(151,438,1,18,"LINE",1);
    K.text("F0",167,447,"01","ACCENT",0);
    K.text("F2",207,447,"导航","INK",0);
    K.rect(288,438,1,18,"LINE",1);
    K.text("F0",304,447,"02","ACCENT",0);
    K.text("F2",344,447,"功率","INK",0);
    K.rect(425,438,1,18,"LINE",1);
    K.text("F0",441,447,"03","ACCENT",0);
    K.text("F2",481,447,"音乐","INK",0);
    K.rect(562,438,1,18,"LINE",1);
    K.text("F0",578,447,"04","ACCENT",0);
    K.text("F2",618,447,"行程","INK",0);
    K.rect(699,438,1,18,"LINE",1);
    K.text("F0",715,447,"05","ACCENT",0);
    K.text("F2",755,447,"设置","INK",0);
    K.xform(dx + 0,0,1);
  }
});
const pwr = (function pwr(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r5=Math.min(1.0,Math.max(R.CARD_ANIM,0.0));
  K.xform(dx + 0,0,r5);
  K.rect(0,38,854,442,"BG",1);
  K.linearGrad(8,42,210,425,"SURFACE","BG",{dir:'v',alpha:1});
  K.rect(212,62,1,380,"LINE",1);
  K.text("F0",26,79,"EVA   /   SYNC","ACCENT",0);
  K.fmt("F4",108,160,0,R.SPEED,"INK",1);
  K.text("F1",108,214,"km/h","INK_DIM",1);
  K.rect(26,244,158,1,"LINE",1);
  if (Math.abs(E.gearLabel - 0) < .01) {
    K.text("F2",105,293,"P","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 1) < .01) {
    K.text("F2",105,293,"A","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 2) < .01) {
    K.text("F2",105,293,"E","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 3) < .01) {
    K.text("F2",105,293,"D","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 4) < .01) {
    K.text("F2",105,293,"S","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 5) < .01) {
    K.text("F2",105,293,"X1","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 6) < .01) {
    K.text("F2",105,293,"X2","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 7) < .01) {
    K.text("F2",105,293,"C","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 8) < .01) {
    K.text("F2",105,293,"ES","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 9) < .01) {
    K.text("F2",105,293,"F","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 10) < .01) {
    K.text("F2",105,293,"H","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 11) < .01) {
    K.text("F2",105,293,"R","HOT",1);
  }
  K.fmt("F3",105,367,2,R.BAT_PCT,"INK",1);
  K.seg(39,403,133,8,14,(R.BAT_PCT * 0.01),{on:"ACCENT",slant:0,offA:0.18});
  K.xform(dx + 0,((1 - r5) * 32),r5);
  K.text("F2",242,80,"02","ACCENT",0);
  K.text("F2",296,80,"功率","INK",0);
  K.text("F1",813,80,"POWER MONITOR","ACCENT",2);
  K.rect(241,108,573,1,"LINE",1);
  K.rect(241,108,28,3,"ACCENT",1);
  K.fmt("F3",373,159,0,R.POWER_W,"INK",2);
  K.text("F2",389,159,"W","ACCENT",0);
  K.text("F1",552,159,"PEAK","INK_DIM",0);
  K.fmt("F3",776,159,0,R.PEAK_PWR_W,"INK",2);
  K.text("F2",792,159,"W","ACCENT",0);
  K.text("F1",243,418,"主电","INK_DIM",0);
  r1=0;
  if ((R.BAT_VOLT_V??0) > 0) {
    r1=1;
  }
  if (r1 > 0.5) {
    K.fmt("F2",401,418,1,(R.BAT_VOLT_V??0),"INK",2);
  }
  if (r1 < 0.5) {
    K.text("F2",401,418,"--","INK_DIM",2);
  }
  K.text("F1",413,418,"V","ACCENT",0);
  K.text("F1",531,418,"辅电","INK_DIM",0);
  r1=0;
  if ((R.AUX_VOLT_V??0) > 0) {
    r1=1;
  }
  if (r1 > 0.5) {
    K.fmt("F2",689,418,1,(R.AUX_VOLT_V??0),"INK",2);
  }
  if (r1 < 0.5) {
    K.text("F2",689,418,"--","INK_DIM",2);
  }
  K.text("F1",701,418,"V","ACCENT",0);
  K.xform(dx + 0,0,1);
  if (R.CARD_ANIM > 0.65) {
    K.curve(243,209,567,155,"ACCENT","RUST","LINE");
  }
  K.xform(dx + 0,0,1);
  r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
  if (E.left > 0.001) {
    K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.right > 0.001) {
    K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
});
const music = (function music(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r5=Math.min(1.0,Math.max(R.CARD_ANIM,0.0));
  K.xform(dx + 0,0,r5);
  K.rect(0,38,854,442,"BG",1);
  K.linearGrad(8,42,210,425,"SURFACE","BG",{dir:'v',alpha:1});
  K.rect(212,62,1,380,"LINE",1);
  K.text("F0",26,79,"EVA   /   SYNC","PURPLE",0);
  K.fmt("F4",108,160,0,R.SPEED,"INK",1);
  K.text("F1",108,214,"km/h","INK_DIM",1);
  K.rect(26,244,158,1,"LINE",1);
  if (Math.abs(E.gearLabel - 0) < .01) {
    K.text("F2",105,293,"P","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 1) < .01) {
    K.text("F2",105,293,"A","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 2) < .01) {
    K.text("F2",105,293,"E","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 3) < .01) {
    K.text("F2",105,293,"D","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 4) < .01) {
    K.text("F2",105,293,"S","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 5) < .01) {
    K.text("F2",105,293,"X1","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 6) < .01) {
    K.text("F2",105,293,"X2","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 7) < .01) {
    K.text("F2",105,293,"C","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 8) < .01) {
    K.text("F2",105,293,"ES","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 9) < .01) {
    K.text("F2",105,293,"F","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 10) < .01) {
    K.text("F2",105,293,"H","PURPLE",1);
  }
  if (Math.abs(E.gearLabel - 11) < .01) {
    K.text("F2",105,293,"R","HOT",1);
  }
  K.fmt("F3",105,367,2,R.BAT_PCT,"INK",1);
  K.seg(39,403,133,8,14,(R.BAT_PCT * 0.01),{on:"PURPLE",slant:0,offA:0.18});
  K.xform(dx + 0,((1 - r5) * 32),r5);
  K.text("F2",242,80,"03","PURPLE",0);
  K.text("F2",296,80,"音乐","INK",0);
  K.text("F1",813,80,"AUDIO","PURPLE",2);
  K.rect(241,108,573,1,"LINE",1);
  K.rect(241,108,28,3,"PURPLE",1);
  if (R.MUSIC_CONN < 0.5) {
    K.text("F2",528,270,"蓝牙未连接","INK_DIM",1);
  }
  if (R.MUSIC_CONN > 0.5) {
    K.dyn(0,244,168,27,"INK",0,{maxW:493,heavy:true});
    K.dyn(1,244,212,19,"PURPLE",0,{maxW:493,heavy:true});
    if (R.MUSIC_PLAY > 0.5) {
      K.rect(756,(203 - ((((Math.sin(E.secs*8.7964594 + 0.0) * 0.5) + 0.5) * 29) + 8)),5,((((Math.sin(E.secs*8.7964594 + 0.0) * 0.5) + 0.5) * 29) + 8),"PURPLE",1);
      K.rect(765,(203 - ((((Math.sin(E.secs*9.424778 + 1.3) * 0.5) + 0.5) * 29) + 8)),5,((((Math.sin(E.secs*9.424778 + 1.3) * 0.5) + 0.5) * 29) + 8),"PURPLE",1);
      K.rect(774,(203 - ((((Math.sin(E.secs*10.0530965 + 2.6) * 0.5) + 0.5) * 29) + 8)),5,((((Math.sin(E.secs*10.0530965 + 2.6) * 0.5) + 0.5) * 29) + 8),"PURPLE",1);
      K.rect(783,(203 - ((((Math.sin(E.secs*10.681415 + 3.9) * 0.5) + 0.5) * 29) + 8)),5,((((Math.sin(E.secs*10.681415 + 3.9) * 0.5) + 0.5) * 29) + 8),"PURPLE",1);
      K.rect(792,(203 - ((((Math.sin(E.secs*11.3097336 + 5.2) * 0.5) + 0.5) * 29) + 8)),5,((((Math.sin(E.secs*11.3097336 + 5.2) * 0.5) + 0.5) * 29) + 8),"PURPLE",1);
      K.rect(801,(203 - ((((Math.sin(E.secs*11.9380521 + 6.5) * 0.5) + 0.5) * 29) + 8)),5,((((Math.sin(E.secs*11.9380521 + 6.5) * 0.5) + 0.5) * 29) + 8),"PURPLE",1);
    }
    if (R.MUSIC_PLAY < 0.5) {
      K.rect(765,168,7,30,"PURPLE",1);
      K.rect(781,168,7,30,"PURPLE",1);
    }
    if ((R.MUSIC_HAS_LYRIC??0) > 0.5) {
      K.dyn(4,525,272,18,"INK_DIM",1,{maxW:556,heavy:true});
      K.dyn(3,525,313,22,"INK",1,{maxW:556,heavy:true});
    }
    K.rect(243,377,567,5,"LINE",1);
    K.rect(243,377,(Math.min(1.0,Math.max(R.MUSIC_RATIO,0.0)) * 567),5,"PURPLE",1);
    K.fmt("F1",243,410,5,R.MUSIC_PROG,"INK",0);
    K.fmt("F1",810,410,5,R.MUSIC_DUR,"INK_DIM",2);
  }
  K.xform(dx + 0,0,1);
  r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
  if (E.left > 0.001) {
    K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.right > 0.001) {
    K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
});
const trip = (function trip(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r5=Math.min(1.0,Math.max(R.CARD_ANIM,0.0));
  K.xform(dx + 0,0,r5);
  K.rect(0,38,854,442,"BG",1);
  K.linearGrad(8,42,210,425,"SURFACE","BG",{dir:'v',alpha:1});
  K.rect(212,62,1,380,"LINE",1);
  K.text("F0",26,79,"EVA   /   SYNC","ICE",0);
  K.fmt("F4",108,160,0,R.SPEED,"INK",1);
  K.text("F1",108,214,"km/h","INK_DIM",1);
  K.rect(26,244,158,1,"LINE",1);
  if (Math.abs(E.gearLabel - 0) < .01) {
    K.text("F2",105,293,"P","ICE",1);
  }
  if (Math.abs(E.gearLabel - 1) < .01) {
    K.text("F2",105,293,"A","ICE",1);
  }
  if (Math.abs(E.gearLabel - 2) < .01) {
    K.text("F2",105,293,"E","ICE",1);
  }
  if (Math.abs(E.gearLabel - 3) < .01) {
    K.text("F2",105,293,"D","ICE",1);
  }
  if (Math.abs(E.gearLabel - 4) < .01) {
    K.text("F2",105,293,"S","ICE",1);
  }
  if (Math.abs(E.gearLabel - 5) < .01) {
    K.text("F2",105,293,"X1","ICE",1);
  }
  if (Math.abs(E.gearLabel - 6) < .01) {
    K.text("F2",105,293,"X2","ICE",1);
  }
  if (Math.abs(E.gearLabel - 7) < .01) {
    K.text("F2",105,293,"C","ICE",1);
  }
  if (Math.abs(E.gearLabel - 8) < .01) {
    K.text("F2",105,293,"ES","ICE",1);
  }
  if (Math.abs(E.gearLabel - 9) < .01) {
    K.text("F2",105,293,"F","ICE",1);
  }
  if (Math.abs(E.gearLabel - 10) < .01) {
    K.text("F2",105,293,"H","ICE",1);
  }
  if (Math.abs(E.gearLabel - 11) < .01) {
    K.text("F2",105,293,"R","HOT",1);
  }
  K.fmt("F3",105,367,2,R.BAT_PCT,"INK",1);
  K.seg(39,403,133,8,14,(R.BAT_PCT * 0.01),{on:"ICE",slant:0,offA:0.18});
  K.xform(dx + 0,((1 - r5) * 32),r5);
  K.text("F2",242,80,"04","ICE",0);
  K.text("F2",296,80,"行程","INK",0);
  K.text("F1",813,80,"TRIP DATA","ICE",2);
  K.rect(241,108,573,1,"LINE",1);
  K.rect(241,108,28,3,"ICE",1);
  K.text("F1",246,146,"本次里程","ICE",0);
  K.fmt("F3",246,189,13,R.TRIP_KM,"INK",0);
  K.rect(246,219,261,1,"LINE",1);
  K.text("F1",536,146,"本次时长","ICE",0);
  K.fmt("F3",536,189,5,R.TRIP_SEC,"INK",0);
  K.rect(536,219,261,1,"LINE",1);
  K.text("F1",246,254,"平均速度","ICE",0);
  K.fmt("F3",246,297,14,R.AVG_KMH,"INK",0);
  K.rect(246,327,261,1,"LINE",1);
  K.text("F1",536,254,"最高速度","ICE",0);
  K.fmt("F3",536,297,14,R.MAX_KMH,"INK",0);
  K.rect(536,327,261,1,"LINE",1);
  K.text("F1",246,362,"总里程","ICE",0);
  K.fmt("F3",246,405,13,R.ODO_KM,"INK",0);
  K.rect(246,435,261,1,"LINE",1);
  K.text("F1",536,362,"续航","ICE",0);
  K.fmt("F3",536,405,9,R.RANGE_KM,"INK",0);
  K.rect(536,435,261,1,"LINE",1);
  K.xform(dx + 0,0,1);
  r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
  if (E.left > 0.001) {
    K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.right > 0.001) {
    K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
});
const msg = (function msg(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r5=Math.min(1.0,Math.max(R.CARD_ANIM,0.0));
  K.xform(dx + 0,0,r5);
  K.rect(0,38,854,442,"BG",1);
  K.linearGrad(8,42,210,425,"SURFACE","BG",{dir:'v',alpha:1});
  K.rect(212,62,1,380,"LINE",1);
  K.text("F0",26,79,"EVA   /   SYNC","AMBER",0);
  K.fmt("F4",108,160,0,R.SPEED,"INK",1);
  K.text("F1",108,214,"km/h","INK_DIM",1);
  K.rect(26,244,158,1,"LINE",1);
  if (Math.abs(E.gearLabel - 0) < .01) {
    K.text("F2",105,293,"P","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 1) < .01) {
    K.text("F2",105,293,"A","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 2) < .01) {
    K.text("F2",105,293,"E","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 3) < .01) {
    K.text("F2",105,293,"D","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 4) < .01) {
    K.text("F2",105,293,"S","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 5) < .01) {
    K.text("F2",105,293,"X1","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 6) < .01) {
    K.text("F2",105,293,"X2","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 7) < .01) {
    K.text("F2",105,293,"C","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 8) < .01) {
    K.text("F2",105,293,"ES","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 9) < .01) {
    K.text("F2",105,293,"F","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 10) < .01) {
    K.text("F2",105,293,"H","AMBER",1);
  }
  if (Math.abs(E.gearLabel - 11) < .01) {
    K.text("F2",105,293,"R","HOT",1);
  }
  K.fmt("F3",105,367,2,R.BAT_PCT,"INK",1);
  K.seg(39,403,133,8,14,(R.BAT_PCT * 0.01),{on:"AMBER",slant:0,offA:0.18});
  K.xform(dx + 0,((1 - r5) * 32),r5);
  K.text("F2",242,80,"00","AMBER",0);
  K.text("F2",296,80,"讯息","INK",0);
  K.text("F1",813,80,"INBOX","AMBER",2);
  K.rect(241,108,573,1,"LINE",1);
  K.rect(241,108,28,3,"AMBER",1);
  r0=(R.MSG_COUNT??0);
  r1=(R.MSG_SEL??0);
  if (Math.abs(r0 - 0) < .01) {
    K.text("F2",528,270,"暂无讯息","INK_DIM",1);
  }
  if (r0 > 0) {
    if (r0 > 0) {
      if (Math.abs(r1 - 0) < .01) {
        K.rect(242,123,570,34,"SURFACE",1);
        K.rect(242,123,4,34,"AMBER",1);
      }
      r2=K.extReg(115,0);
      if (Math.abs(r2 - 0) < .01) {
        K.circle(266,140,4.8,"ICE",1);
      }
      if (Math.abs(r2 - 1) < .01) {
        K.circle(266,140,4.8,"AMBER",1);
      }
      if (Math.abs(r2 - 2) < .01) {
        K.circle(266,140,4.8,"HOT",1);
      }
      K.dyn(10,286,140,18,"INK",0,{maxW:509,heavy:true,idx:0});
    }
    if (r0 > 1) {
      if (Math.abs(r1 - 1) < .01) {
        K.rect(242,160,570,34,"SURFACE",1);
        K.rect(242,160,4,34,"AMBER",1);
      }
      r2=K.extReg(115,1);
      if (Math.abs(r2 - 0) < .01) {
        K.circle(266,177,4.8,"ICE",1);
      }
      if (Math.abs(r2 - 1) < .01) {
        K.circle(266,177,4.8,"AMBER",1);
      }
      if (Math.abs(r2 - 2) < .01) {
        K.circle(266,177,4.8,"HOT",1);
      }
      K.dyn(10,286,177,18,"INK",0,{maxW:509,heavy:true,idx:1});
    }
    if (r0 > 2) {
      if (Math.abs(r1 - 2) < .01) {
        K.rect(242,197,570,34,"SURFACE",1);
        K.rect(242,197,4,34,"AMBER",1);
      }
      r2=K.extReg(115,2);
      if (Math.abs(r2 - 0) < .01) {
        K.circle(266,214,4.8,"ICE",1);
      }
      if (Math.abs(r2 - 1) < .01) {
        K.circle(266,214,4.8,"AMBER",1);
      }
      if (Math.abs(r2 - 2) < .01) {
        K.circle(266,214,4.8,"HOT",1);
      }
      K.dyn(10,286,214,18,"INK",0,{maxW:509,heavy:true,idx:2});
    }
    if (r0 > 3) {
      if (Math.abs(r1 - 3) < .01) {
        K.rect(242,234,570,34,"SURFACE",1);
        K.rect(242,234,4,34,"AMBER",1);
      }
      r2=K.extReg(115,3);
      if (Math.abs(r2 - 0) < .01) {
        K.circle(266,251,4.8,"ICE",1);
      }
      if (Math.abs(r2 - 1) < .01) {
        K.circle(266,251,4.8,"AMBER",1);
      }
      if (Math.abs(r2 - 2) < .01) {
        K.circle(266,251,4.8,"HOT",1);
      }
      K.dyn(10,286,251,18,"INK",0,{maxW:509,heavy:true,idx:3});
    }
    if (r0 > 4) {
      if (Math.abs(r1 - 4) < .01) {
        K.rect(242,271,570,34,"SURFACE",1);
        K.rect(242,271,4,34,"AMBER",1);
      }
      r2=K.extReg(115,4);
      if (Math.abs(r2 - 0) < .01) {
        K.circle(266,288,4.8,"ICE",1);
      }
      if (Math.abs(r2 - 1) < .01) {
        K.circle(266,288,4.8,"AMBER",1);
      }
      if (Math.abs(r2 - 2) < .01) {
        K.circle(266,288,4.8,"HOT",1);
      }
      K.dyn(10,286,288,18,"INK",0,{maxW:509,heavy:true,idx:4});
    }
    K.rect(243,321,568,1,"LINE",1);
    K.dyn(10,244,354,21,"INK",0,{maxW:440,heavy:true,idx:r1});
    K.dyn(11,244,403,19,"INK",0,{maxW:562,heavy:true,idx:r1});
    K.fmt("F2",746,354,0,(r1 + 1),"AMBER",2);
    K.text("F2",762,354,"/","INK_DIM",0);
    K.fmt("F2",810,354,0,r0,"INK",2);
  }
  K.xform(dx + 0,0,1);
  r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
  if (E.left > 0.001) {
    K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.right > 0.001) {
    K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
});
const navi = (function navi(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  if ((R.NAVI_VIDEO_BG??0) < 0.5) {
    r5=Math.min(1.0,Math.max(R.CARD_ANIM,0.0));
    K.xform(dx + 0,0,r5);
    K.rect(0,38,854,442,"BG",1);
    K.linearGrad(8,42,210,425,"SURFACE","BG",{dir:'v',alpha:1});
    K.rect(212,62,1,380,"LINE",1);
    K.text("F0",26,79,"EVA   /   SYNC","MINT",0);
    K.fmt("F4",108,160,0,R.SPEED,"INK",1);
    K.text("F1",108,214,"km/h","INK_DIM",1);
    K.rect(26,244,158,1,"LINE",1);
    if (Math.abs(E.gearLabel - 0) < .01) {
      K.text("F2",105,293,"P","MINT",1);
    }
    if (Math.abs(E.gearLabel - 1) < .01) {
      K.text("F2",105,293,"A","MINT",1);
    }
    if (Math.abs(E.gearLabel - 2) < .01) {
      K.text("F2",105,293,"E","MINT",1);
    }
    if (Math.abs(E.gearLabel - 3) < .01) {
      K.text("F2",105,293,"D","MINT",1);
    }
    if (Math.abs(E.gearLabel - 4) < .01) {
      K.text("F2",105,293,"S","MINT",1);
    }
    if (Math.abs(E.gearLabel - 5) < .01) {
      K.text("F2",105,293,"X1","MINT",1);
    }
    if (Math.abs(E.gearLabel - 6) < .01) {
      K.text("F2",105,293,"X2","MINT",1);
    }
    if (Math.abs(E.gearLabel - 7) < .01) {
      K.text("F2",105,293,"C","MINT",1);
    }
    if (Math.abs(E.gearLabel - 8) < .01) {
      K.text("F2",105,293,"ES","MINT",1);
    }
    if (Math.abs(E.gearLabel - 9) < .01) {
      K.text("F2",105,293,"F","MINT",1);
    }
    if (Math.abs(E.gearLabel - 10) < .01) {
      K.text("F2",105,293,"H","MINT",1);
    }
    if (Math.abs(E.gearLabel - 11) < .01) {
      K.text("F2",105,293,"R","HOT",1);
    }
    K.fmt("F3",105,367,2,R.BAT_PCT,"INK",1);
    K.seg(39,403,133,8,14,(R.BAT_PCT * 0.01),{on:"MINT",slant:0,offA:0.18});
    K.xform(dx + 0,((1 - r5) * 32),r5);
    K.text("F2",242,80,"01","MINT",0);
    K.text("F2",296,80,"导航","INK",0);
    K.text("F1",813,80,"GUIDANCE","MINT",2);
    K.rect(241,108,573,1,"LINE",1);
    K.rect(241,108,28,3,"MINT",1);
    if ((R.NAVI_ACTIVE??0) < 0.5) {
      K.text("F2",528,270,"等待导航","INK_DIM",1);
    }
    if ((R.NAVI_ACTIVE??0) > 0.5) {
      K.naviIcon(331,224,112,"MINT");
      K.dyn(6,428,182,36,"INK",0,{maxW:376,heavy:true});
      K.dyn(5,428,231,24,"MINT",0,{maxW:376,heavy:true});
      K.dyn(2,428,279,22,"INK",0,{maxW:376,heavy:true});
      K.rect(243,341,568,1,"LINE",1);
      K.dyn(7,244,390,24,"INK",0,{maxW:268,heavy:true});
      K.dyn(8,810,390,24,"INK",2,{maxW:272,heavy:true});
    }
    K.xform(dx + 0,0,1);
    r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
    if (E.left > 0.001) {
      K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
    if (E.hazard > 0.001) {
      K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
    if (E.right > 0.001) {
      K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
    if (E.hazard > 0.001) {
      K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
  }
  if ((R.NAVI_VIDEO_BG??0) > 0.5) {
    K.rect(0,422,854,58,"DEEP",0.76);
    K.fmt("F3",22,450,14,R.SPEED,"INK",0);
    K.dyn(6,207,450,22,"MINT",0,{maxW:168,heavy:true});
    K.dyn(5,392,450,22,"INK",0,{maxW:426,heavy:true});
    if (Math.abs(E.gearLabel - 0) < .01) {
      K.text("F2",24,26,"P","AMBER",0);
    }
    if (Math.abs(E.gearLabel - 1) < .01) {
      K.text("F2",24,26,"A","INK",0);
    }
    if (Math.abs(E.gearLabel - 2) < .01) {
      K.text("F2",24,26,"E","INK",0);
    }
    if (Math.abs(E.gearLabel - 3) < .01) {
      K.text("F2",24,26,"D","INK",0);
    }
    if (Math.abs(E.gearLabel - 4) < .01) {
      K.text("F2",24,26,"S","INK",0);
    }
    if (Math.abs(E.gearLabel - 5) < .01) {
      K.text("F2",24,26,"X1","INK",0);
    }
    if (Math.abs(E.gearLabel - 6) < .01) {
      K.text("F2",24,26,"X2","INK",0);
    }
    if (Math.abs(E.gearLabel - 7) < .01) {
      K.text("F2",24,26,"C","INK",0);
    }
    if (Math.abs(E.gearLabel - 8) < .01) {
      K.text("F2",24,26,"ES","INK",0);
    }
    if (Math.abs(E.gearLabel - 9) < .01) {
      K.text("F2",24,26,"F","INK",0);
    }
    if (Math.abs(E.gearLabel - 10) < .01) {
      K.text("F2",24,26,"H","AMBER",0);
    }
    if (Math.abs(E.gearLabel - 11) < .01) {
      K.text("F2",24,26,"R","HOT",0);
    }
    if (E.gearLabel < 0) {
      K.text("F2",24,26,"--","INK_DIM",0);
    }
    if (E.reverse > 0.5) {
      K.text("F1",64,26,"倒车","HOT",0);
    }
    if (E.reverse < 0.5) {
      if (R.CHARGING > 0.5) {
        if (R.CHARGE_FULL > 0.5) {
          K.text("F1",64,26,"已充满","MINT",0);
        }
        if (R.CHARGE_FULL < 0.5) {
          K.text("F1",64,26,"充电中","MINT",0);
        }
      }
      if (R.CHARGING < 0.5) {
        if (R.READY > 0.5) {
          K.text("F0",64,26,"READY","ACCENT_2",0);
        }
        if (R.READY < 0.5) {
          if (Math.abs(R.HILL_HOLD_TAG - 1) < .01) {
            K.text("F1",64,26,"坡驻","AMBER",0);
          }
          if (Math.abs(R.HILL_HOLD_TAG - 1) >= .01) {
            K.text("F1",64,26,"驻车","INK_DIM",0);
          }
        }
      }
    }
    K.xform(dx + 0,0,1);
    r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
    if (E.left > 0.001) {
      K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
    if (E.hazard > 0.001) {
      K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
    if (E.right > 0.001) {
      K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
    if (E.hazard > 0.001) {
      K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
    }
  }
});
const charge = (function charge(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  K.rect(0,0,854,480,"BG",1);
  K.rect(12,43,1,372,"LINE",0.16);
  K.rect(71,43,1,372,"LINE",0.16);
  K.rect(130,43,1,372,"LINE",0.16);
  K.rect(189,43,1,372,"LINE",0.16);
  K.rect(248,43,1,372,"LINE",0.16);
  K.rect(307,43,1,372,"LINE",0.16);
  K.rect(366,43,1,372,"LINE",0.16);
  K.rect(425,43,1,372,"LINE",0.16);
  K.rect(484,43,1,372,"LINE",0.16);
  K.rect(543,43,1,372,"LINE",0.16);
  K.rect(602,43,1,372,"LINE",0.16);
  K.rect(661,43,1,372,"LINE",0.16);
  K.rect(720,43,1,372,"LINE",0.16);
  K.rect(779,43,1,372,"LINE",0.16);
  K.rect(838,43,1,372,"LINE",0.16);
  K.rect(12,57,830,1,"LINE",0.14);
  K.rect(12,100,830,1,"LINE",0.14);
  K.rect(12,143,830,1,"LINE",0.14);
  K.rect(12,186,830,1,"LINE",0.14);
  K.rect(12,229,830,1,"LINE",0.14);
  K.rect(12,272,830,1,"LINE",0.14);
  K.rect(12,315,830,1,"LINE",0.14);
  K.rect(12,358,830,1,"LINE",0.14);
  K.rect(12,401,830,1,"LINE",0.14);
  r0=mod((R.CHARGE_TIME * 0.39),1);
  r1=Math.min(1.0,Math.max((R.BAT_PCT * 0.01),0.0));
  K.text("F2",39,53,"NERV    /    EXTERNAL POWER","MINT",0);
  K.fmt("F2",815,53,4,R.HOUR,"INK",2);
  K.rect(38,80,778,1,"LINE",1);
  K.glow(240,257,192,"MINT",0.15);
  K.arc(240,250,148,132,408,"LINE",9,1);
  K.arc(240,250,148,132,((r1 * 276) + 132),"MINT",9,1);
  K.arc(240,250,135,132,408,"MINT",1,0.45);
  if (R.CHARGE_FULL < 0.5) {
    K.arc(240,250,161,((r0 * 254) + 132),((r0 * 254) + 154),"ICE",2,((r0 * 4) * (1 - r0)));
    K.text("F2",240,318,"充电中","MINT",1);
  }
  if (R.CHARGE_FULL > 0.5) {
    K.text("F2",240,318,"已充满","MINT",1);
  }
  K.text("F1",240,173,"ENERGY","INK_DIM",1);
  K.fmt("F5",240,240,2,R.BAT_PCT,"INK",1);
  K.text("F1",466,127,"预计剩余   /   HH:MM","INK_DIM",0);
  if (R.CHARGE_FULL > 0.5) {
    K.text("F4",466,177,"00:00","MINT",0);
  }
  if (R.CHARGE_FULL < 0.5) {
    if (R.CHARGE_REM_MIN >= 0) {
      K.fmt("F4",466,177,5,R.CHARGE_REM_MIN,"INK",0);
    }
    if (R.CHARGE_REM_MIN < 0) {
      K.text("F4",466,177,"--:--","INK_DIM",0);
    }
  }
  if (R.BAT1_PCT >= 0) {
    K.text("F1",466,246,"BAT 01","ICE",0);
    K.fmt("F2",798,246,2,R.BAT1_PCT,"INK",2);
    K.seg(466,268,332,10,24,(R.BAT1_PCT * 0.01),{on:"MINT",slant:0,offA:0.18});
  }
  if (R.BAT2_PCT >= 0) {
    K.text("F1",466,326,"BAT 02","ICE",0);
    K.fmt("F2",798,326,2,R.BAT2_PCT,"INK",2);
    K.seg(466,348,332,10,24,(R.BAT2_PCT * 0.01),{on:"ICE",slant:0,offA:0.18});
  }
  K.rect(38,400,778,1,"LINE",1);
  K.text("F1",39,436,"EVA    //    STANDBY","MINT",0);
  K.fmt("F2",815,436,9,R.RANGE_KM,"INK",2);
});
const set = (function set(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r5=Math.min(1.0,Math.max(R.CARD_ANIM,0.0));
  K.xform(dx + 0,0,r5);
  K.rect(0,38,854,442,"BG",1);
  K.linearGrad(8,42,210,425,"SURFACE","BG",{dir:'v',alpha:1});
  K.rect(212,62,1,380,"LINE",1);
  K.text("F0",26,79,"EVA   /   SYNC","ACCENT",0);
  K.fmt("F4",108,160,0,R.SPEED,"INK",1);
  K.text("F1",108,214,"km/h","INK_DIM",1);
  K.rect(26,244,158,1,"LINE",1);
  if (Math.abs(E.gearLabel - 0) < .01) {
    K.text("F2",105,293,"P","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 1) < .01) {
    K.text("F2",105,293,"A","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 2) < .01) {
    K.text("F2",105,293,"E","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 3) < .01) {
    K.text("F2",105,293,"D","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 4) < .01) {
    K.text("F2",105,293,"S","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 5) < .01) {
    K.text("F2",105,293,"X1","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 6) < .01) {
    K.text("F2",105,293,"X2","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 7) < .01) {
    K.text("F2",105,293,"C","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 8) < .01) {
    K.text("F2",105,293,"ES","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 9) < .01) {
    K.text("F2",105,293,"F","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 10) < .01) {
    K.text("F2",105,293,"H","ACCENT",1);
  }
  if (Math.abs(E.gearLabel - 11) < .01) {
    K.text("F2",105,293,"R","HOT",1);
  }
  K.fmt("F3",105,367,2,R.BAT_PCT,"INK",1);
  K.seg(39,403,133,8,14,(R.BAT_PCT * 0.01),{on:"ACCENT",slant:0,offA:0.18});
  K.xform(dx + 0,((1 - r5) * 32),r5);
  K.text("F2",242,80,"05","ACCENT",0);
  K.text("F2",296,80,"设置","INK",0);
  K.text("F1",813,80,"CONFIGURATION","ACCENT",2);
  K.rect(241,108,573,1,"LINE",1);
  K.rect(241,108,28,3,"ACCENT",1);
  r0=(R.SET_CAT??0);
  if (Math.abs(r0 - 0) < .01) {
    K.rect(243,125,137,38,"ACCENT",0.21);
    if ((R.SET_FOCUS??0) < 0.5) {
      K.rect(243,162,137,3,"ACCENT",1);
    }
  }
  K.dyn(20,311,143,18,"INK",1,{maxW:129,heavy:true,idx:0});
  if (Math.abs(r0 - 1) < .01) {
    K.rect(386,125,137,38,"ACCENT",0.21);
    if ((R.SET_FOCUS??0) < 0.5) {
      K.rect(386,162,137,3,"ACCENT",1);
    }
  }
  K.dyn(20,454,143,18,"INK",1,{maxW:129,heavy:true,idx:1});
  if (Math.abs(r0 - 2) < .01) {
    K.rect(529,125,137,38,"ACCENT",0.21);
    if ((R.SET_FOCUS??0) < 0.5) {
      K.rect(529,162,137,3,"ACCENT",1);
    }
  }
  K.dyn(20,597,143,18,"INK",1,{maxW:129,heavy:true,idx:2});
  if (Math.abs(r0 - 3) < .01) {
    K.rect(672,125,137,38,"ACCENT",0.21);
    if ((R.SET_FOCUS??0) < 0.5) {
      K.rect(672,162,137,3,"ACCENT",1);
    }
  }
  K.dyn(20,740,143,18,"INK",1,{maxW:129,heavy:true,idx:3});
  if (Math.abs(r0 - 2) >= .01) {
    r1=(R.SET_CAT_COUNT??0);
    r2=Math.min(19,Math.max(((R.SET_ROW_IN_CAT??0) + -2),0));
    if (r2 > (r1 + -5)) {
      r2=Math.min(19,Math.max((r1 + -5),0));
    }
    r3=(r2 + (R.SET_CAT_FIRST??0));
    if (r2 < r1) {
      if (Math.abs(r3 - (R.SET_ROW??0)) < .01) {
        K.rect(243,175,564,41,"SURFACE",1);
        if ((R.SET_FOCUS??0) > 0.5) {
          K.rect(243,175,4,41,"ACCENT",1);
        }
        if ((R.SET_EDIT??0) > 0.5) {
          K.rect(550,175,257,41,"MINT",0.22);
          K.rect(550,213,257,3,"MINT",1);
        }
      }
      K.dyn(21,257,195,19,"INK",0,{maxW:273,heavy:true,idx:r3});
      K.dyn(23,795,195,18,"ACCENT",2,{maxW:244,heavy:true,idx:r3});
    }
    r3=((r2 + 1) + (R.SET_CAT_FIRST??0));
    if ((r2 + 1) < r1) {
      if (Math.abs(r3 - (R.SET_ROW??0)) < .01) {
        K.rect(243,220,564,41,"SURFACE",1);
        if ((R.SET_FOCUS??0) > 0.5) {
          K.rect(243,220,4,41,"ACCENT",1);
        }
        if ((R.SET_EDIT??0) > 0.5) {
          K.rect(550,220,257,41,"MINT",0.22);
          K.rect(550,258,257,3,"MINT",1);
        }
      }
      K.dyn(21,257,240,19,"INK",0,{maxW:273,heavy:true,idx:r3});
      K.dyn(23,795,240,18,"ACCENT",2,{maxW:244,heavy:true,idx:r3});
    }
    r3=((r2 + 2) + (R.SET_CAT_FIRST??0));
    if ((r2 + 2) < r1) {
      if (Math.abs(r3 - (R.SET_ROW??0)) < .01) {
        K.rect(243,265,564,41,"SURFACE",1);
        if ((R.SET_FOCUS??0) > 0.5) {
          K.rect(243,265,4,41,"ACCENT",1);
        }
        if ((R.SET_EDIT??0) > 0.5) {
          K.rect(550,265,257,41,"MINT",0.22);
          K.rect(550,303,257,3,"MINT",1);
        }
      }
      K.dyn(21,257,285,19,"INK",0,{maxW:273,heavy:true,idx:r3});
      K.dyn(23,795,285,18,"ACCENT",2,{maxW:244,heavy:true,idx:r3});
    }
    r3=((r2 + 3) + (R.SET_CAT_FIRST??0));
    if ((r2 + 3) < r1) {
      if (Math.abs(r3 - (R.SET_ROW??0)) < .01) {
        K.rect(243,310,564,41,"SURFACE",1);
        if ((R.SET_FOCUS??0) > 0.5) {
          K.rect(243,310,4,41,"ACCENT",1);
        }
        if ((R.SET_EDIT??0) > 0.5) {
          K.rect(550,310,257,41,"MINT",0.22);
          K.rect(550,348,257,3,"MINT",1);
        }
      }
      K.dyn(21,257,330,19,"INK",0,{maxW:273,heavy:true,idx:r3});
      K.dyn(23,795,330,18,"ACCENT",2,{maxW:244,heavy:true,idx:r3});
    }
    r3=((r2 + 4) + (R.SET_CAT_FIRST??0));
    if ((r2 + 4) < r1) {
      if (Math.abs(r3 - (R.SET_ROW??0)) < .01) {
        K.rect(243,355,564,41,"SURFACE",1);
        if ((R.SET_FOCUS??0) > 0.5) {
          K.rect(243,355,4,41,"ACCENT",1);
        }
        if ((R.SET_EDIT??0) > 0.5) {
          K.rect(550,355,257,41,"MINT",0.22);
          K.rect(550,393,257,3,"MINT",1);
        }
      }
      K.dyn(21,257,375,19,"INK",0,{maxW:273,heavy:true,idx:r3});
      K.dyn(23,795,375,18,"ACCENT",2,{maxW:244,heavy:true,idx:r3});
    }
    K.dyn(22,246,430,16,"INK_DIM",0,{maxW:560,heavy:true,idx:(R.SET_ROW??0)});
  }
  if (Math.abs(r0 - 2) < .01) {
    K.text("F1",248,206,"SN","ACCENT",0);
    K.dyn(25,325,206,18,"INK",0,{maxW:477,heavy:true});
    K.text("F1",248,272,"FW","ACCENT",0);
    K.dyn(26,325,272,18,"INK",0,{maxW:477,heavy:true});
    K.text("F1",248,338,"LINK","ACCENT",0);
    K.dyn(27,325,338,18,"INK",0,{maxW:477,heavy:true});
    K.text("F1",248,404,"SYS","ACCENT",0);
    K.dyn(29,325,404,18,"INK",0,{maxW:477,heavy:true});
  }
  K.xform(dx + 0,0,1);
  r0=(((1 - NTM.smooth(((E.flash + -0.295) * 6.6666667))) * 0.8) + 0.2);
  if (E.left > 0.001) {
    K.poly("p296",332,18,"ACCENT_2",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",332,18,"AMBER",{sx:-1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.right > 0.001) {
    K.poly("p296",522,18,"ACCENT_2",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
  if (E.hazard > 0.001) {
    K.poly("p296",522,18,"AMBER",{sx:1,sy:1,ang:0,mode:2,lw:4,alpha:r0});
  }
});
const popup = (function popup(K,R,E,V) {
  let dx=0, r0=0, r1=0, r2=0, r3=0, r4=0, r5=0;
  r0=Math.min(1.0,Math.max((R.POPUP_MIX??0),0.0));
  K.xform(dx + 0,((1 - r0) * -9),r0);
  K.rect(285,49,448,115,"DEEP",0.98);
  K.rect(285,49,448,1,"LINE",1);
  if (Math.abs((R.POPUP_SRC??0) - 6) < .01) {
    K.rect(285,49,5,115,"MINT",1);
    K.text("F1",716,73,"CALL","MINT",2);
  }
  if (Math.abs((R.POPUP_SRC??0) - 6) >= .01) {
    if (Math.abs((R.POPUP_LEVEL??0) - 0) < .01) {
      K.rect(285,49,5,115,"ICE",1);
      K.text("F1",716,73,"INFO","ICE",2);
    }
    if (Math.abs((R.POPUP_LEVEL??0) - 1) < .01) {
      K.rect(285,49,5,115,"AMBER",1);
      K.text("F1",716,73,"WARN","AMBER",2);
    }
    if (Math.abs((R.POPUP_LEVEL??0) - 2) < .01) {
      K.rect(285,49,5,115,"HOT",1);
      K.text("F1",716,73,"ALERT","HOT",2);
    }
  }
  K.dyn(13,304,73,22,"INK",0,{maxW:331,heavy:true});
  K.dyn(15,304,109,20,"INK",0,{maxW:412,heavy:true});
  K.dyn(16,304,137,20,"INK",0,{maxW:412,heavy:true});
  K.xform(dx + 0,0,1);
});
