"""Contoh kartun 10 s (gaya cerita dua watak, watak & cerita asal): Kak Ruby (berniqab, tudung labuh merah jambu)
dan Abang Amin (kopiah hitam, baju batik) berbual di taman. Semua dilukis dalam SVG, digerakkan dengan GSAP
(berkelip, mulut/niqab ikut cakap, badan bernafas, gerak tangan, kamera dua-syot / dekat), sari kata kata kunci kuning.
Usage: python3 make_sample.py OUT_PROJECT_DIR   (needs assets/gsap.min.js + Poppins-Black.ttf there)"""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../.claude/skills/gac/scripts'))
import sfx
from split_hf import e, gold

OUT = sys.argv[1]
D = 10.0
# (a, b, who, text) -- who: 'r' Ruby, 'a' Amin
LINES = [(0.35, 2.35, 'r', 'Abang, tahun ni kita *simpan emas* nak?'),
         (2.55, 4.45, 'a', 'Emas? *Mahal* la, sayang…'),
         (4.65, 7.15, 'r', 'Mula *RM100* je pun dah boleh!'),
         (7.35, 9.55, 'a', 'Eh, *serius*?! Jom kita mula!')]
# camera: (t, x, y, scale)  screen = scale*p + (x, y); clamp so the scene always fills the frame
CAM = [(0.0, 0, 0, 1.0), (2.55, -594, -330, 1.55), (4.65, 0, -330, 1.55), (7.35, 0, 0, 1.0)]

SKIN_R, SKIN_A = '#f1c7a1', '#ebbd94'
SVG = f'''
<svg id="scene" viewBox="0 0 1080 1920" width="1080" height="1920">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd3f4"/><stop offset="1" stop-color="#e3f5ff"/></linearGradient>
  <pattern id="batik" width="90" height="90" patternUnits="userSpaceOnUse">
   <rect width="90" height="90" fill="#1d6f74"/>
   <g fill="none" stroke="#f3c552" stroke-width="5"><circle cx="45" cy="45" r="16"/><circle cx="0" cy="0" r="16"/><circle cx="90" cy="0" r="16"/><circle cx="0" cy="90" r="16"/><circle cx="90" cy="90" r="16"/></g>
   <g fill="#efe6cc"><circle cx="45" cy="45" r="6"/><circle cx="45" cy="0" r="4"/><circle cx="0" cy="45" r="4"/><circle cx="90" cy="45" r="4"/><circle cx="45" cy="90" r="4"/></g>
  </pattern>
  <clipPath id="faceclip"><ellipse cx="0" cy="8" rx="86" ry="102"/></clipPath>
  <clipPath id="amface"><ellipse cx="0" cy="0" rx="103" ry="113"/></clipPath>
 </defs>
 <rect width="1080" height="1920" fill="url(#sky)"/>
 <circle cx="900" cy="560" r="70" fill="#fff3b0"/><circle cx="900" cy="560" r="100" fill="#fff3b0" opacity=".35"/>
 <g id="cl1" fill="#fff"><ellipse cx="200" cy="520" rx="90" ry="38"/><ellipse cx="250" cy="495" rx="60" ry="45"/><ellipse cx="160" cy="505" rx="50" ry="35"/></g>
 <g id="cl2" fill="#fff" opacity=".9"><ellipse cx="700" cy="660" rx="80" ry="32"/><ellipse cx="740" cy="640" rx="52" ry="40"/></g>
 <path d="M0,1080 Q200,960 420,1060 T820,1030 T1080,1050 L1080,1300 L0,1300Z" fill="#a9d98a"/>
 <path d="M0,1140 Q260,1060 540,1130 T1080,1110 L1080,1300 L0,1300Z" fill="#93cc72"/>
 <g><rect x="95" y="930" width="34" height="260" rx="10" fill="#8a5a3b"/><circle cx="112" cy="900" r="110" fill="#5fb35a"/><circle cx="50" cy="960" r="80" fill="#55a851"/><circle cx="180" cy="970" r="85" fill="#4f9f4b"/></g>
 <g><rect x="955" y="950" width="30" height="240" rx="10" fill="#8a5a3b"/><circle cx="970" cy="930" r="95" fill="#5fb35a"/><circle cx="1040" cy="985" r="75" fill="#4f9f4b"/><circle cx="905" cy="990" r="70" fill="#55a851"/></g>
 <rect y="1180" width="1080" height="740" fill="#86c95e"/>
 <path d="M440,1180 L640,1180 L900,1920 L180,1920Z" fill="#e9d6a8"/>
 <g><rect x="470" y="1105" width="150" height="16" rx="6" fill="#a0673f"/><rect x="470" y="1135" width="150" height="16" rx="6" fill="#a0673f"/><rect x="482" y="1150" width="10" height="45" fill="#6b4329"/><rect x="598" y="1150" width="10" height="45" fill="#6b4329"/></g>
 <g fill="#ff8fab"><circle cx="70" cy="1300" r="12"/><circle cx="110" cy="1330" r="10"/><circle cx="1000" cy="1290" r="12"/><circle cx="1040" cy="1325" r="10"/></g>
 <g fill="#ffd166"><circle cx="90" cy="1318" r="8"/><circle cx="1020" cy="1310" r="8"/></g>

 <!-- ===== Abang Amin ===== -->
 <g transform="translate(770 735)"><g id="amin">
  <path d="M-115,640 L-105,1150 L-15,1150 L0,700 L15,1150 L105,1150 L115,640Z" fill="#3a3d46"/>
  <ellipse cx="-62" cy="1158" rx="62" ry="22" fill="#2b2b2b"/><ellipse cx="62" cy="1158" rx="62" ry="22" fill="#2b2b2b"/>
  <g id="am-armL"><path d="M-140,175 Q-190,260 -195,390 L-150,400 Q-140,290 -110,230Z" fill="url(#batik)"/>
   <path d="M-192,385 L-200,600 L-160,604 L-152,395Z" fill="{SKIN_A}"/><circle cx="-180" cy="620" r="32" fill="{SKIN_A}"/></g>
  <g id="am-armR"><path d="M140,175 Q190,260 195,390 L150,400 Q140,290 110,230Z" fill="url(#batik)"/>
   <path d="M192,385 L200,600 L160,604 L152,395Z" fill="{SKIN_A}"/><circle cx="180" cy="620" r="32" fill="{SKIN_A}"/></g>
  <path d="M-150,160 Q-170,400 -150,670 L150,670 Q170,400 150,160 Q0,125 -150,160Z" fill="url(#batik)"/>
  <rect x="-34" y="92" width="68" height="70" fill="{SKIN_A}"/>
  <path d="M-60,140 L0,215 L60,140" fill="none" stroke="#155257" stroke-width="12" stroke-linejoin="round"/>
  <g id="am-head">
   <circle cx="-103" cy="10" r="22" fill="{SKIN_A}"/><circle cx="103" cy="10" r="22" fill="{SKIN_A}"/>
   <ellipse cx="0" cy="-42" rx="113" ry="128" fill="#1f1611"/>
   <ellipse cx="0" cy="0" rx="104" ry="114" fill="{SKIN_A}"/>
   <path d="M-106,14 Q-124,-100 -60,-150 Q-10,-186 58,-172 Q126,-152 116,-56 Q116,-10 106,14 Q100,-36 88,-62 Q44,-96 -16,-88 Q-60,-84 -82,-100 Q-98,-52 -96,14Z" fill="#1f1611"/>
   <path d="M-62,-128 Q-10,-168 56,-150 M-40,-108 Q10,-140 70,-122" fill="none" stroke="#3d2c21" stroke-width="7" stroke-linecap="round"/>
   <g clip-path="url(#amface)">
   <path d="M-100,20 Q-94,100 -42,122 Q0,136 42,122 Q94,100 100,20 Q86,80 42,96 Q0,108 -42,96 Q-86,80 -100,20Z" fill="#3b2a20" opacity=".45"/>
   <path d="M-22,108 Q0,150 22,108 Q0,118 -22,108Z" fill="#2a1d16" opacity=".8"/>
   </g>
   <g id="am-brows" fill="#2a1d16"><rect x="-68" y="-40" width="44" height="12" rx="6"/><rect x="24" y="-40" width="44" height="12" rx="6"/></g>
   <g id="am-eyes"><ellipse cx="-42" cy="-8" rx="16" ry="18" fill="#fff"/><ellipse cx="42" cy="-8" rx="16" ry="18" fill="#fff"/>
    <circle cx="-40" cy="-5" r="9" fill="#2a1a10"/><circle cx="44" cy="-5" r="9" fill="#2a1a10"/>
    <circle cx="-37" cy="-9" r="3" fill="#fff"/><circle cx="47" cy="-9" r="3" fill="#fff"/></g>
   <g id="am-lids" fill="{SKIN_A}"><rect class="lid" x="-60" y="-28" width="36" height="40"/><rect class="lid" x="24" y="-28" width="36" height="40"/></g>
   <path d="M0,0 Q-14,34 -4,42 Q6,46 12,40" fill="none" stroke="#c48d63" stroke-width="5" stroke-linecap="round"/>
   <path id="am-mclosed" d="M-26,80 Q0,96 26,80" fill="none" stroke="#5a2318" stroke-width="7" stroke-linecap="round"/>
   <g id="am-mopen" opacity="0"><ellipse cx="0" cy="84" rx="26" ry="18" fill="#5a1a1a"/><ellipse cx="0" cy="94" rx="14" ry="7" fill="#e26d6d"/></g>
   <g id="am-mO" opacity="0"><ellipse cx="0" cy="86" rx="15" ry="20" fill="#5a1a1a"/></g>
  </g>
 </g></g>

 <!-- ===== Kak Ruby (berniqab) ===== -->
 <g transform="translate(325 775) scale(.96)"><g id="ruby">
  <path d="M-120,170 Q-155,620 -205,1150 L205,1150 Q155,620 120,170 Q0,140 -120,170Z" fill="#33395e"/>
  <ellipse cx="-70" cy="1158" rx="55" ry="18" fill="#22243a"/><ellipse cx="70" cy="1158" rx="55" ry="18" fill="#22243a"/>
  <g id="rb-armL"><path d="M-130,190 Q-175,400 -178,610 L-130,620 Q-125,420 -95,250Z" fill="#2b3052"/><circle cx="-156" cy="636" r="28" fill="{SKIN_R}"/></g>
  <g id="rb-armR"><path d="M130,190 Q175,400 178,610 L130,620 Q125,420 95,250Z" fill="#2b3052"/><circle cx="156" cy="636" r="28" fill="{SKIN_R}"/></g>
  <path d="M0,-138 C-98,-138 -142,-62 -142,20 C-142,112 -178,252 -238,470 Q0,548 238,470 C178,252 142,112 142,20 C142,-62 98,-138 0,-138Z" fill="#e7a3b6"/>
  <path d="M-150,250 Q-120,380 -150,480 M150,250 Q120,380 150,480 M-60,330 Q-50,420 -70,515 M60,330 Q50,420 70,515" fill="none" stroke="#cf8399" stroke-width="7" stroke-linecap="round"/>
  <g id="rb-face">
   <ellipse cx="0" cy="4" rx="84" ry="100" fill="{SKIN_R}"/>
   <g id="rb-brows" fill="none" stroke="#3b2418" stroke-width="7" stroke-linecap="round"><path d="M-62,-58 Q-40,-70 -16,-60"/><path d="M16,-60 Q40,-70 62,-58"/></g>
   <g id="rb-eyes"><ellipse cx="-38" cy="-26" rx="20" ry="15" fill="#fff"/><ellipse cx="38" cy="-26" rx="20" ry="15" fill="#fff"/>
    <circle cx="-36" cy="-25" r="11" fill="#4a2c1a"/><circle cx="40" cy="-25" r="11" fill="#4a2c1a"/>
    <circle cx="-36" cy="-25" r="5" fill="#140a05"/><circle cx="40" cy="-25" r="5" fill="#140a05"/>
    <circle cx="-32" cy="-29" r="3.5" fill="#fff"/><circle cx="44" cy="-29" r="3.5" fill="#fff"/>
    <path d="M-60,-30 Q-40,-46 -16,-33 M16,-33 Q40,-46 60,-30" fill="none" stroke="#140a05" stroke-width="5" stroke-linecap="round"/>
    <path d="M-58,-34 l-8,-7 M-50,-39 l-5,-9 M58,-34 l8,-7 M50,-39 l5,-9" stroke="#140a05" stroke-width="3.5" stroke-linecap="round"/></g>
   <g id="rb-happy" opacity="0" fill="none" stroke="#140a05" stroke-width="7" stroke-linecap="round"><path d="M-58,-22 Q-38,-44 -18,-22"/><path d="M18,-22 Q38,-44 58,-22"/></g>
   <g id="rb-lids" fill="{SKIN_R}"><rect class="lid" x="-62" y="-46" width="48" height="36"/><rect class="lid" x="14" y="-46" width="48" height="36"/></g>
   
   <ellipse cx="0" cy="8" rx="94" ry="110" fill="none" stroke="#e7a3b6" stroke-width="24"/>
   <g id="rb-niqab"><path d="M-96,-4 C-40,-14 40,-14 96,-4 L104,150 Q0,238 -104,150Z" fill="#26262f"/>
    <path d="M-50,40 Q-40,120 -58,180 M50,40 Q40,120 58,180 M0,30 L0,200" fill="none" stroke="#3a3a46" stroke-width="5" stroke-linecap="round"/></g>
   <circle cx="78" cy="-62" r="8" fill="#f4d35e"/>
  </g>
 </g></g>
</svg>'''

COIN = '''<svg viewBox="0 0 200 200" width="170" height="170"><circle cx="100" cy="100" r="92" fill="#d79b1f"/><circle cx="100" cy="100" r="80" fill="#f6c443"/>
<circle cx="100" cy="100" r="62" fill="none" stroke="#d79b1f" stroke-width="6"/><path d="M100,62 L110,90 L140,90 L116,108 L125,138 L100,120 L75,138 L84,108 L60,90 L90,90Z" fill="#fff3c4"/></svg>'''
SPARK = '<svg viewBox="0 0 40 40" width="60" height="60"><path d="M20,0 L24,16 L40,20 L24,24 L20,40 L16,24 L0,20 L16,16Z" fill="#fff6c9"/></svg>'

js, ev = [], [(0.3, 'pop', -4)]
R = random.Random(7)
for x, y, s in [c[1:] for c in CAM[:1]]: js.append(f'tl.set("#cam", {{x: {x}, y: {y}, scale: {s}}}, 0);')
for t, x, y, s in CAM[1:]:
    js.append(f'tl.set("#cam", {{x: {x}, y: {y}, scale: {s}}}, {t});'); ev.append((t - 0.1, 'whoosh', -8))
# slow push-in inside each shot so it never feels static
for i, (t, x, y, s) in enumerate(CAM):
    t1 = CAM[i + 1][0] if i + 1 < len(CAM) else D
    s2 = s * 1.04; x2 = x - (s2 - s) * 540; y2 = y - (s2 - s) * 800
    js.append(f'tl.fromTo("#cam", {{x: {x}, y: {y}, scale: {s}}}, {{x: {x2:.1f}, y: {y2:.1f}, scale: {s2:.3f}, duration: {t1 - t - 0.02:.2f}, ease: "none", immediateRender: false}}, {t});')
js += ['tl.fromTo("#cl1", {x: 0}, {x: 70, duration: 10, ease: "none"}, 0);', 'tl.fromTo("#cl2", {x: 0}, {x: -50, duration: 10, ease: "none"}, 0);']
# breathing / idle sway
for who, amp in (('ruby', 6), ('amin', 7)):
    js.append(f'tl.to("#{who}", {{y: -{amp}, duration: 1.1, ease: "sine.inOut", repeat: 8, yoyo: true}}, 0);')
# blinks
for t in (1.6, 4.1, 6.4, 8.2):
    js.append(f'tl.fromTo("#rb-lids .lid", {{scaleY: 0}}, {{scaleY: 1, duration: 0.07, transformOrigin: "50% 0%", yoyo: true, repeat: 1}}, {t});')
for t in (0.9, 3.4, 5.5, 9.0):
    js.append(f'tl.fromTo("#am-lids .lid", {{scaleY: 0}}, {{scaleY: 1, duration: 0.07, transformOrigin: "50% 0%", yoyo: true, repeat: 1}}, {t});')
js += ['tl.set("#rb-lids .lid, #am-lids .lid", {scaleY: 0, transformOrigin: "50% 0%"}, 0);']
caps = ''
for i, (a, b, who, text) in enumerate(LINES):
    caps += f'<div class="cap" id="c{i}"><span>{gold(text)}</span></div>'
    js += [f'tl.fromTo("#c{i}", {{opacity: 0, scale: 0.85}}, {{opacity: 1, scale: 1, duration: 0.16, ease: "back.out(3)"}}, {a});',
           f'tl.to("#c{i}", {{opacity: 0, duration: 0.1}}, {b - 0.1});']
    ev.append((a, 'pop', -12))
    t = a + 0.05
    while t < b - 0.15:   # speech flaps
        on = R.uniform(0.08, 0.14); off = R.uniform(0.05, 0.1)
        if who == 'a':
            js += [f'tl.set("#am-mopen", {{opacity: 1}}, {t:.2f});', f'tl.set("#am-mclosed", {{opacity: 0}}, {t:.2f});',
                   f'tl.set("#am-mopen", {{opacity: 0}}, {t + on:.2f});', f'tl.set("#am-mclosed", {{opacity: 1}}, {t + on:.2f});']
        else:   # niqab moves softly as she talks
            js.append(f'tl.fromTo("#rb-niqab", {{scaleY: 1}}, {{scaleY: 1.035, duration: {on / 2:.2f}, transformOrigin: "50% 0%", yoyo: true, repeat: 1, immediateRender: false}}, {t:.2f});')
        t += on + off
    # head nods while talking
    hd = '#rb-face' if who == 'r' else '#am-head'
    js.append(f'tl.to("{hd}", {{rotation: {3 if who == "r" else -3}, duration: 0.35, transformOrigin: "50% 100%", yoyo: true, repeat: {int((b - a) / 0.35) // 2 * 2 - 1}, ease: "sine.inOut"}}, {a});')
# Ruby line 1: eyebrows up, hand gesture; Amin worried brows on "mahal"
js += ['tl.to("#rb-brows", {y: -8, duration: 0.2, yoyo: true, repeat: 1, repeatDelay: 1.0}, 0.5);',
       'tl.to("#rb-armR", {rotation: -12, svgOrigin: "130 190", duration: 0.3, ease: "back.out(2)"}, 0.6);',
       'tl.to("#rb-armR", {rotation: 0, duration: 0.3}, 2.1);',
       'tl.to("#am-brows rect:first-child", {rotation: 14, transformOrigin: "100% 50%", duration: 0.2}, 2.6);',
       'tl.to("#am-brows rect:last-child", {rotation: -14, transformOrigin: "0% 50%", duration: 0.2}, 2.6);',
       'tl.to("#am-armR", {rotation: -35, svgOrigin: "140 175", duration: 0.3, ease: "back.out(2)"}, 2.8);',
       'tl.to("#am-armR", {rotation: 0, duration: 0.3}, 4.2);',
       'tl.to("#am-brows rect", {rotation: 0, duration: 0.2}, 4.4);',
       # Ruby line 2: gesture + coin pops
       'tl.to("#rb-armR", {rotation: -16, svgOrigin: "130 190", duration: 0.3, ease: "back.out(2)"}, 4.9);',
       'tl.to("#rb-brows", {y: -10, duration: 0.2}, 5.5);', 'tl.to("#rb-brows", {y: 0, duration: 0.2}, 6.9);',
       'tl.fromTo("#coin", {opacity: 0, scale: 0.2, rotation: -40}, {opacity: 1, scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2.5)"}, 5.55);',
       'tl.to("#coin", {y: -18, duration: 0.5, yoyo: true, repeat: 2, ease: "sine.inOut"}, 6.0);',
       'tl.fromTo("#coin .sp", {opacity: 0, scale: 0}, {opacity: 1, scale: 1, duration: 0.25, stagger: 0.12, yoyo: true, repeat: 3}, 5.8);',
       'tl.to("#coin", {opacity: 0, scale: 0.6, duration: 0.2}, 7.05);',
       'tl.to("#rb-armR", {rotation: 0, duration: 0.3}, 7.0);',
       # Amin: surprised jump, then both happy
       'tl.set("#am-mclosed", {opacity: 0}, 7.35);', 'tl.set("#am-mO", {opacity: 1}, 7.35);', 'tl.set("#am-mO", {opacity: 0}, 7.95);',
       'tl.set("#am-mclosed", {opacity: 1}, 7.95);',
       'tl.to("#am-brows", {y: -16, duration: 0.15}, 7.35);', 'tl.to("#am-eyes", {scale: 1.15, transformOrigin: "50% 50%", duration: 0.15}, 7.35);',
       'tl.to("#amin", {y: -70, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1}, 7.4);',
       'tl.to("#am-brows", {y: 0, duration: 0.3}, 8.3);', 'tl.to("#am-eyes", {scale: 1, duration: 0.3}, 8.3);',
       'tl.to("#am-armR", {rotation: -150, svgOrigin: "140 175", duration: 0.35, ease: "back.out(2)"}, 8.4);',
       'tl.to("#am-armR", {rotation: -135, duration: 0.2, yoyo: true, repeat: 3}, 8.8);',
       'tl.set("#rb-eyes", {opacity: 0}, 8.6);', 'tl.set("#rb-happy", {opacity: 1}, 8.6);',
       'tl.to("#ruby", {rotation: -3, transformOrigin: "50% 100%", duration: 0.3, yoyo: true, repeat: 3}, 8.6);',
       # hook title
       'tl.fromTo("#title", {opacity: 0, y: -40}, {opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)"}, 0.15);',
       'tl.to("#title", {opacity: 0, y: -20, duration: 0.3}, 2.25);']
ev += [(5.55, 'coin', -2), (5.8, 'shimmer', -8), (7.4, 'boing', -4), (8.4, 'pop', -6)]

doc = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "PopBlack"; src: url("assets/Poppins-Black.ttf"); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #8fd3f4; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      #scene {{ display: block; }}
      .cap {{ position: absolute; left: 130px; right: 130px; top: 1150px; text-align: center; opacity: 0;
              font-family: "PopBlack"; font-size: 66px; line-height: 1.12; color: #fff;
              -webkit-text-stroke: 12px #111; paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.35); }}
      .cap b {{ color: #ffd23f; font-weight: inherit; }}
      #title {{ position: absolute; left: 130px; right: 130px; top: 260px; text-align: center; opacity: 0;
                font-family: "PopBlack"; font-size: 74px; line-height: 1.1; color: #fff;
                -webkit-text-stroke: 13px #111; paint-order: stroke fill; }}
      #title b {{ color: #ffd23f; font-weight: inherit; }}
      #coin {{ position: absolute; left: 730px; top: 610px; width: 170px; height: 170px; opacity: 0; }}
      #coin .sp {{ position: absolute; opacity: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D:.2f}" data-width="1080" data-height="1920">
      <audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{D:.2f}" data-track-index="1"></audio>
      <div id="stage" class="clip" data-start="0" data-duration="{D:.2f}" data-track-index="0" style="position:absolute;inset:0">
        <div id="cam">{SVG}</div>
        <div id="coin">{COIN}<div class="sp" style="left:-30px;top:-20px">{SPARK}</div><div class="sp" style="left:140px;top:-10px">{SPARK}</div><div class="sp" style="left:120px;top:130px">{SPARK}</div></div>
        <div id="title">Nak simpan emas,<br><b>takut mahal?</b></div>
        {caps}
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + x for x in js)}
      tl.set({{}}, {{}}, {D:.2f});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>'''
open(os.path.join(OUT, 'index.html'), 'w').write(doc)
sfx.render_track(ev, D, os.path.join(OUT, 'assets', 'sfx.wav'), gain_db=0)
print('ok', OUT)
