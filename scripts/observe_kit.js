// Copyright (c) 2026 SilenceXSJ
// SPDX-License-Identifier: GPL-3.0-only
// Loaded only by the offline comparison test. The public theme has no hooks.
const audit = window.audit = {
  run: false, trace: {}, frame: {}, times: [], recordTime:false, sum:0,
  seek(t) {
    const bar = document.querySelector("#ntm-time");
    bar.value = Math.round(t * 100);
    bar.dispatchEvent(new Event("input"));
    const err = document.querySelector("#ntm-err").textContent;
    if (err) throw new Error(err);
  },
  snapshot(t) {
    this.seek(t);
    const {K, R, E, names, dyn} = this.frame;
    const s = K._env.sim.s;
    return {R, E, dyn, names, head:s.head, hist:Array.from(s.hist), stats:K._stats,
      engine:this.calls, modal:s.modal, standby:s.standbyCharging,
      png:document.querySelector("canvas").toDataURL().split(",")[1]};
  }
};
// Drive the Kit's own animation loop one fixed input tick at a time. Only the
// offline load test uses this clock. All drawing and pixel accounting is Kit code.
if (new URLSearchParams(location.search).has("loadTest")) {
  const raf = window.requestAnimationFrame.bind(window);
  let loop, epoch, frame = 0;
  window.requestAnimationFrame = callback => {
    if (callback.name !== "loop") return raf(callback);
    if (!loop) epoch = performance.now();
    loop = callback;
    return 0;
  };
  audit.load = count => {
    const rows = [];
    for (let j = 0; j < count; ++j) {
      loop(epoch + (++frame * 1000) / 60);
      const {K, E, names} = audit.frame;
      const t = K._env.sim.s.t;
      if (Math.abs(t - frame / 60) > 1e-6) throw new Error("Kit clock drift at " + frame);
      const err = document.querySelector("#ntm-err").textContent;
      if (err) throw new Error(err);
      rows.push([frame, names[0] === "cockpit" ? E.stage : names[0], K._stats.pixels]);
    }
    return rows;
  };
}
const plainEngine=theme.engine;
theme.engine = function(S,R,V) {
  const e=plainEngine(S,R,V);
  audit.calls=S._calls;
  if (audit.run) {
    const v=Array(48);
    for(const [k,n] of Object.entries(NTM.NR)) v[n]=R[k];
    audit.trace[Math.round(R.TIME_S*60)]=[v,R.IND_REVERSE,Object.values(e)];
  }
  return e;
};
for (const group of [theme,theme.modals]) {
  for (const key of Object.keys(group)) {
    if (typeof group[key]!=="function" || key==="engine") continue;
    const original=group[key];
    group[key]=function(K,R,E,V){
      const start=performance.now();
      if (["cockpit","boot","charge"].includes(key)) {
        if(audit.recordTime && audit.sum>0) audit.times.push(audit.sum);
        audit.sum=0;
        audit.frame={R,K,E:key==="cockpit"?E:{},names:[],dyn:{}};
      }
      audit.frame.names.push(key);
      if(!K._observed) {
        K._observed=true;
        const d=K.dyn;
        K.dyn = function(src,x,y,size,c,align,opts={}) {
          const args=[src,opts.idx??-1,opts.subIdx??0];
          audit.frame.dyn[args.join(",")]=K._env.sim.dynText(...args,opts.maxW,size);
          return d.call(K,src,x,y,size,c,align,opts);
        };
      }
      const result=original(K,R,E,V);
      audit.sum+=performance.now()-start;
      return result;
    };
  }
}
