// تجربة Remotion (تقييم بس، مش للنشر — حكم ١٥ ديسمبر): إعادة صنع ريل ٢١ ديسمبر «كم مرة ظهر عرضك؟»
// نفس البريف والتوقيتات والنص والهوية بتاعة production/montage/weekly_report.py (نسخة 4510497) — بـHTML/CSS بدل SVG.
import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, staticFile} from 'remotion';
import {LOGO_SVG, WA_SVG} from './assets';

const BG = '#0D1016', HN = '#F2A93B', TX = '#EEF1F6', T2 = '#9AA4B5', RED = '#FF7A8A', MINT = '#4FD1A5';
const L1 = '#151A23', L2 = '#1E2531', LN = '#2A3240';
const CX = 510;
const TAP = 3.9, REP = 4.4, BR = 5.3, END = 6.9, DUR = 10;
const BARS = [0.45, 0.6, 0.5, 0.75, 0.65, 0.9, 0.8];

const ease = (x: number) => { const v = Math.max(0, Math.min(1, x)); return v * v * (3 - 2 * v); };
const fade = (tt: number, t0: number, t1?: number | null, d = 0.35) => {
  let a = t0 > 0 ? ease((tt - t0) / d) : 1;
  if (t1 != null) a *= 1 - ease((tt - t1) / 0.2);
  return a;
};

const FontFace: React.FC = () => (
  <style>{`@font-face{font-family:'Readex Pro';src:url('${staticFile('ReadexPro-Arabic-Bold.ttf')}') format('truetype');font-weight:100 900;} svg text{font-family:'Readex Pro',sans-serif !important;}`}</style>
);

// نص متمركز على x، والـy = خط الأساس (زي SVG بنسخة بايثون)
const T: React.FC<{x: number; y: number; s: string; size: number; col?: string; w?: number; anchor?: 'middle' | 'start' | 'end'}> =
  ({x, y, s, size, col = TX, w = 700, anchor = 'middle'}) => {
  const W = 1000;
  const left = anchor === 'middle' ? x - W / 2 : anchor === 'start' ? x - W : x;   // start بالـRTL = يمين
  const align = anchor === 'middle' ? 'center' : anchor === 'start' ? 'right' : 'left';
  return (
    <div style={{position: 'absolute', left, top: y - size * 1.0, width: W, height: size * 1.3, lineHeight: `${size * 1.3}px`,
      fontFamily: "'Readex Pro', sans-serif", fontWeight: w, fontSize: size, color: col, textAlign: align, direction: 'rtl', whiteSpace: 'nowrap'}}>{s}</div>
  );
};

const Box: React.FC<{x: number; y: number; w: number; h: number; r?: number; bg?: string; border?: string; op?: number; children?: React.ReactNode}> =
  ({x, y, w, h, r = 0, bg = 'transparent', border, op = 1, children}) => (
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: r, background: bg, opacity: op,
    boxSizing: 'border-box', border}}>{children}</div>
);

const Check: React.FC<{cx: number; cy: number; r?: number; op?: number}> = ({cx, cy, r = 30, op = 1}) => (
  <svg style={{position: 'absolute', left: cx - r, top: cy - r, opacity: op}} width={r * 2} height={r * 2} viewBox={`${-r} ${-r} ${2 * r} ${2 * r}`}>
    <circle r={r} fill={MINT}/>
    <path d={`M${-r * 0.47} 0 l${r * 0.36} ${r * 0.36} l${r * 0.62} ${-r * 0.68}`} fill="none" stroke={BG} strokeWidth={r * 0.23} strokeLinecap="round" strokeLinejoin="round"/>
  </svg>
);

const Group: React.FC<{cy0: number; cy: number; sc: number; op?: number; children: React.ReactNode}> = ({cy0, cy, sc, op = 1, children}) => (
  <div style={{position: 'absolute', inset: 0, opacity: op, transformOrigin: `${CX}px ${cy0}px`,
    transform: `translate(0px, ${cy - cy0}px) scale(${sc})`}}>{children}</div>
);

const Head: React.FC<{tt: number; t0: number; t1: number | null; lines: [string, string, number][]; y0: number; step: number}> =
  ({tt, t0, t1, lines, y0, step}) => {
  const a = fade(tt, t0, t1); const dy = t0 > 0 ? 30 * (1 - ease((tt - t0) / 0.35)) : 0;
  if (a <= 0) return null;
  return <div style={{position: 'absolute', inset: 0, opacity: a, transform: `translateY(${dy}px)`}}>
    {lines.map(([s, c, size], i) => <T key={i} x={CX} y={y0 + i * step} s={s} size={size} col={c} w={800}/>)}
  </div>;
};

const Screen: React.FC<{x: number; y: number; w: number; h: number; children: React.ReactNode}> = ({x, y, w, h, children}) => (
  <>
    <Box x={x + w / 2 - 10} y={y + h} w={20} h={40} bg="#3A4252"/>
    <Box x={x + w / 2 - 70} y={y + h + 36} w={140} h={12} r={6} bg="#3A4252"/>
    <Box x={x - 10} y={y - 10} w={w + 20} h={h + 20} r={14} bg="#1A1F28" border="3px solid #3A4252"/>
    <Box x={x} y={y} w={w} h={h} r={6} bg="#151A23"/>
    {children}
  </>
);

const Cafe: React.FC<{tt: number}> = ({tt}) => {
  const x = 150, y = 700, w = 720, h = 405;
  const pz = 1 + 0.02 * Math.sin(tt * 3);
  return <>
    <Box x={x - 30} y={y - 30} w={w + 60} h={h + 60} r={24} bg={RED} op={0.10 + 0.06 * Math.sin(tt * 4)}/>
    <Screen x={x} y={y} w={w} h={h}>
      <Box x={x} y={y} w={w} h={h} bg="#3A3229"/>
      <div style={{position: 'absolute', inset: 0, transformOrigin: `${x + w / 2}px ${y + h / 2}px`, transform: `scale(${pz})`}}>
        <T x={x + w / 2} y={y + 110} s="عرض اليوم" size={64} col={HN} w={800}/>
        <T x={x + w / 2} y={y + 190} s="قهوة سعودية + لقيمات" size={40} w={600}/>
        {[0, 1, 2].map(k => <Box key={k} x={x + w / 2 - 60 + k * 60 - 24} y={y + 256} w={48} h={48} r={24} bg="#C98A3A"/>)}
      </div>
    </Screen>
    {[[220, 1330], [510, 1370], [800, 1330]].map(([qx, qy], k) => {
      const o = (tt * 0.7 + k / 3) % 1;
      return <div key={k} style={{opacity: 0.8 * Math.sin(Math.PI * o)}}><T x={qx} y={qy - 60 * o} s="؟" size={96} col={RED} w={800}/></div>;
    })}
  </>;
};

const TapRing: React.FC<{tt: number; tTap: number; x: number; y: number; w: number; h: number; rx: number}> = ({tt, tTap, x, y, w, h, rx}) => {
  const g = ease((tt - tTap + 0.15) / 0.5); const a = ease((tt - tTap + 0.3) / 0.2) * (1 - ease((tt - tTap - 0.4) / 0.3));
  return <Box x={x - 14 * g} y={y - 14 * g} w={w + 28 * g} h={h + 28 * g} r={rx + 14 * g} border={`5px solid ${HN}`} op={a}/>;
};

const Phone: React.FC<{tt: number}> = ({tt}) => {
  if (tt < 2.95 || tt > TAP + 0.9) return null;
  const dy = 600 * (1 - ease((tt - 2.95) / 0.5)) + 1300 * ease((tt - TAP - 0.4) / 0.45);
  const x = 330, y = 620, w = 360, h = 700;
  const rows: [string, boolean][] = [['المحتوى', false], ['الشاشات', false], ['أرقامك', true]];
  return <div style={{position: 'absolute', inset: 0, transform: `translateY(${dy}px)`}}>
    <Box x={x} y={y} w={w} h={h} r={46} bg="#1A1F28" border="4px solid #3A4252"/>
    <Box x={x + 14} y={y + 14} w={w - 28} h={h - 28} r={34} bg="#0A0D12"/>
    <T x={x + w / 2} y={y + 70} s="تطبيق PopupPush" size={24} col={T2} w={600}/>
    {rows.map(([lbl, tgt], i) => {
      const on = tgt && tt >= TAP; const ry = y + 130 + i * 120;
      return <React.Fragment key={i}>
        <Box x={x + 40} y={ry} w={w - 80} h={92} r={24} bg={on ? HN : L2} border={`2px solid ${LN}`}/>
        <T x={x + w / 2} y={ry + 60} s={lbl} size={34} col={on ? BG : TX} w={on ? 800 : 600}/>
      </React.Fragment>;
    })}
    <TapRing tt={tt} tTap={TAP} x={x + 40} y={y + 370} w={w - 80} h={92} rx={24}/>
    {BARS.map((v, k) => { const bh = 120 * v * ease((tt - TAP) / 0.4);
      return <Box key={k} x={x + 60 + k * 36} y={y + 620 - bh} w={22} h={bh} r={6} bg={MINT} op={0.8}/>; })}
  </div>;
};

const Report: React.FC<{tt: number}> = ({tt}) => {
  const a = ease((tt - REP) / 0.35); if (a <= 0) return null;
  const x = 140, y = 620, w = 740, h = 560; const baseY = y + h - 70;
  return <div style={{position: 'absolute', inset: 0, opacity: a}}>
    <Box x={x - 24} y={y - 24} w={w + 48} h={h + 48} r={40} bg={MINT} op={0.10 * ease((tt - REP - 0.7) / 0.4)}/>
    <Box x={x} y={y} w={w} h={h} r={28} bg={L1} border={`3px solid ${LN}`}/>
    <T x={x + w - 40} y={y + 70} s="تقرير الأسبوع" size={40} w={800} anchor="start"/>
    <div style={{position: 'absolute', left: x + 40, top: y + 70 - 24, fontFamily: "'Readex Pro', sans-serif", fontWeight: 600, fontSize: 24, color: T2}}>PopupPush</div>
    <Box x={x + 40} y={y + 109} w={w - 80} h={2} bg={LN}/>
    {BARS.map((v, k) => { const bh = 330 * v * ease((tt - REP - 0.1 - k * 0.07) / 0.5);
      return <Box key={k} x={x + 70 + k * 90} y={baseY - bh} w={56} h={bh} r={10} bg={k === 5 ? HN : MINT}/>; })}
    <Box x={x + 50} y={baseY + 1} w={w - 100} h={3} bg={LN}/>
    <T x={x + w / 2} y={baseY + 48} s="عرض اليوم" size={28} col={T2} w={600}/>
    <Check cx={x + w - 40} cy={y + h - 10} r={30} op={ease((tt - REP - 0.7) / 0.3)}/>
  </div>;
};

const Branches: React.FC<{tt: number}> = ({tt}) => {
  const a = ease((tt - BR) / 0.35); if (a <= 0) return null;
  return <div style={{position: 'absolute', inset: 0, opacity: a}}>
    {['الفرع الثالث', 'الفرع الثاني', 'الفرع الأول'].map((nm, i) => {
      const ai = ease((tt - BR - i * 0.2) / 0.35); const x = 140 + i * 260, y = 1250, w = 220, h = 150;
      return <div key={i} style={{opacity: ai}}>
        <Box x={x} y={y} w={w} h={h} r={18} bg={L1} border={`2px solid ${LN}`}/>
        {[0, 1, 2, 3, 4].map(k => { const bh = 80 * BARS[(k + i * 2) % 7] * ease((tt - BR - i * 0.2 - k * 0.05) / 0.4);
          return <Box key={k} x={x + 30 + k * 34} y={y + 120 - bh} w={22} h={bh} r={5} bg={MINT}/>; })}
        <T x={x + w / 2} y={y + h + 46} s={nm} size={26} col={T2} w={600}/>
      </div>;
    })}
  </div>;
};

const Logo: React.FC<{tt: number}> = ({tt}) => {
  const op = ease((tt - 0.6) / 0.4) * (1 - ease((tt - 2.8) / 0.3));
  // lock(372, 236, 0.36): المرجع (0,0) بالـSVG = نقطة 372,236
  return <div style={{position: 'absolute', left: 372 - 10 * 0.36, top: 236 - 10 * 0.36, width: 960 * 0.36, height: 260 * 0.36, opacity: op}}
    dangerouslySetInnerHTML={{__html: LOGO_SVG.replace('width="960" height="260"', `width="${960 * 0.36}" height="${260 * 0.36}" overflow="visible"`)}}/>;
};

const Cta: React.FC<{tt: number; t0: number; send: string; y: number}> = ({tt, t0, send, y}) => {
  const a = ease((tt - t0) / 0.45), b = ease((tt - t0 - 0.5) / 0.45);
  return <div style={{position: 'absolute', inset: 0, transform: 'translateX(-30px)'}}>
    <div style={{opacity: a}}><Box x={260} y={y} w={560} h={110} r={55} bg={HN}/><T x={540} y={y + 72} s="احجز ديمو مجاني" size={48} col={BG} w={800}/></div>
    <div style={{opacity: b}}>
      <div style={{position: 'absolute', left: 330 - 33, top: y + 212 - 33, width: 66, height: 66}}
        dangerouslySetInnerHTML={{__html: WA_SVG.replace('width="120" height="120"', 'width="66" height="66"')}}/>
      <T x={330} y={y + 278} s="واتساب" size={22} w={500}/>
      <T x={610} y={y + 206} s="ديمو مجاني على مكانك" size={34} w={700}/>
      <T x={610} y={y + 258} s={send} size={28} col={HN} w={600}/>
    </div>
  </div>;
};

const Body: React.FC<{tt: number}> = ({tt}) => {
  const ca = 1 - ease((tt - REP) / 0.3);
  const m = ease((tt - END) / 0.6);
  const z = 1 + 0.05 * ease(tt / 2.9); const dim = 0.97 * ease((tt - 2.95) / 0.4);
  return <AbsoluteFill style={{background: BG}}>
    <div style={{position: 'absolute', left: CX - 540, top: 900 - 540, width: 1080, height: 1080, borderRadius: 540, background: HN, opacity: 0.04}}/>
    <Logo tt={tt}/>
    {ca > 0 && <div style={{position: 'absolute', inset: 0, opacity: ca}}>
      <Group cy0={900} cy={900} sc={z}><Cafe tt={tt}/></Group>
      <AbsoluteFill style={{background: BG, opacity: dim}}/>
    </div>}
    <Group cy0={1010} cy={1010 - 310 * m} sc={1 + 0.02 * ease((tt - REP) / 2.5) - 0.5 * m}><Report tt={tt}/><Branches tt={tt}/></Group>
    <Phone tt={tt}/>
    <Head tt={tt} t0={0} t1={2.8} lines={[['كم مرة', TX, 100], ['ظهر عرضك؟', HN, 100]]} y0={410} step={115}/>
    <Head tt={tt} t0={3.0} t1={5.1} lines={[['أرقامك…', TX, 88], ['كل أسبوع', HN, 88]]} y0={400} step={105}/>
    <Head tt={tt} t0={5.3} t1={END - 0.2} lines={[['كل الفروع', TX, 88], ['من حساب واحد', HN, 84]]} y0={400} step={105}/>
    <Head tt={tt} t0={END + 0.1} t1={null} lines={[['تقارير أسبوعية', TX, 76], ['عن شاشاتك', HN, 76]]} y0={330} step={90}/>
    <div style={{position: 'absolute', inset: 0, opacity: ease((tt - END - 0.2) / 0.4)}}>
      <T x={CX} y={1040} s="وكل مدير يرى فرعه" size={38} w={700}/>
      <T x={CX} y={1105} s="غداً: المراجع… ولا يعرف دوره؟" size={32} col="#F7C877" w={600}/>
    </div>
    <Cta tt={tt} t0={END + 0.5} send="أرسله لشريكك" y={1150}/>
  </AbsoluteFill>;
};

export const WeeklyReport: React.FC = () => {
  const frame = useCurrentFrame(); const {fps} = useVideoConfig();
  const tt = frame / fps; const xf = 0.5, hlf = xf / 2;
  // آخر ٠.٥ ث: المحتوى بيختفي على الخلفية وبعدين أول فريم بيرجع (loop ناعم) — زي looped() بـmlib.py
  return <AbsoluteFill style={{background: BG}}>
    <FontFace/>
    <Body tt={tt}/>
    {tt > DUR - xf && <AbsoluteFill style={{background: BG, opacity: ease((tt - (DUR - xf)) / hlf)}}/>}
    {tt > DUR - hlf && <AbsoluteFill style={{opacity: ease((tt - (DUR - hlf)) / hlf)}}><Body tt={0}/></AbsoluteFill>}
  </AbsoluteFill>;
};
