import sys, os, json, subprocess
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(__file__))
from theme import CSS, MOTIF, WHATSAPP, SITE, theme_css
from music import add_music

OUT = os.path.join(os.path.dirname(__file__), "..", "reels")
os.makedirs(OUT, exist_ok=True)
FPS = 30
W, H = 1080, 1920

REELS = [
 ("2026-10-19-sell-uk", "Before you sell", "3 things you need before selling cosmetics in the <em>UK</em>",
  "Your checklist", ["A Cosmetic Product Safety Report (CPSR)", "A UK-based Responsible Person", "An SCPN notification before launch"]),
 ("2026-10-20-etsy-myth", "Myth vs fact", "“I only sell on Etsy, so I don't need a <em>CPSR</em>.”",
  "Fact", ["Every cosmetic sold in the UK or EU needs a CPSR", "Etsy, Amazon, markets: same law", "No size exemption for small makers"]),
 ("2026-10-22-cpnp-steps-r", "EU launch", "How to notify your product on the <em>CPNP</em>",
  "The process", ["Appoint an EU Responsible Person", "Complete your CPSR and PIF", "Submit the CPNP notification", "Start selling across the EU"]),
 ("2026-10-25-pif-r", "Audit-ready?", "Could you show an inspector your <em>PIF</em> today?",
  "It must contain", ["Product description", "Safety report (CPSR)", "GMP statement", "Proof of claims", "Animal testing data"]),
 ("2026-10-21-label", "Label check", "Is your cosmetic label <em>legally compliant</em>?",
  "It must show", ["Responsible Person name + address", "Nominal content", "Best-before or PAO symbol", "Batch number", "Full INCI ingredient list"]),
 ("2026-10-23-scpn-cpnp-r", "UK vs EU", "<em>SCPN</em> or <em>CPNP</em>? Which do you need?",
  "Quick answer", ["Great Britain → SCPN", "EU countries → CPNP", "Northern Ireland → CPNP", "Selling in both → you need both"]),
 ("2026-10-24-rp-r", "Explained", "What is a <em>Responsible Person</em>?",
  "They", ["Are your legal contact for regulators", "Keep your PIF and CPSR on file", "Notify your products", "Appear on your label"]),
 ("2026-10-26-how-long-r", "FAQ", "How long does a <em>CPSR</em> take?",
  "With us", ["Free formula review first", "Standard report: 1–2 weeks", "Express: 24–48 hours", "Valid for UK and EU"]),
]

NEWS = [
 ("2026-10-27-allergens-81", "⚡ Regulatory update · EU", "EU perfume labels now list <em>81 allergens</em>",
  "What changed", ["56 new fragrance allergens added (26 → 81)", "Label if above 0.001% leave-on / 0.01% rinse-off",
   "New units placed since 31 July 2026", "Older stock sellable until 31 July 2028"], "Regulation (EU) 2023/1545"),
 ("2026-10-30-uk-4mbc-tpo", "⚡ Regulatory update · UK", "UK bans <em>4-MBC</em> and <em>TPO</em> in cosmetics",
  "Key dates", ["4-MBC (UV filter): no new stock from 15 Jul 2026", "TPO (gel nails): no new stock from 15 Aug 2026",
   "Off shelves: 14 Jan 2027 / 14 Feb 2027", "“Releases formaldehyde” warning above 0.001%"], "UK Cosmetics Regulation annex amendments, Jan 2026"),
 ("2026-11-03-ifra-52", "⚡ Perfume update · IFRA", "<em>IFRA 52</em> is coming for fragrances",
  "What to expect", ["48 new restriction standards", "Notification expected January 2027", "New creations: 11 months to comply",
   "Existing creations: 30 months to comply"], "IFRA, End of Consultation Letter, Aug 2026"),
 ("2026-11-06-retinol", "⚡ Regulatory update · EU", "New EU <em>retinol limits</em>: is your serum compliant?",
  "The rules", ["Face & hand products: max 0.3% RE", "Body lotions: max 0.05% RE", "New products: since 1 Nov 2025",
   "Off shelves by 1 May 2027"], "Regulation (EU) 2024/996"),
 ("2026-11-10-omnibus-vi", "⚡ Regulatory update · EU", "<em>Omnibus VI</em>: what it means for cosmetics",
  "Agreed June 2026", ["CMR substances stay banned", "Faster exit: 6 months to stop sales, 12 to withdraw",
   "12 months to request a derogation", "Nanomaterial notification kept"], "EU political agreement, June 2026"),
 ("2026-11-13-microplastics", "⚡ Regulatory update · EU", "The EU <em>microplastics</em> countdown",
  "Deadlines", ["Rinse-off products: October 2027", "Leave-on products: October 2029", "Make-up, lip & nail: October 2035",
   "Microparticle label from 2031 (make-up, lip, nail)"], "Regulation (EU) 2023/2055"),
 ("2026-11-19-supplier-docs", "Ask your suppliers", "Which documents should your <em>ingredient suppliers</em> send you?",
  "Your assessor will need", ["Identity, purity and function of each ingredient", "Fragrance composition code + supplier details",
   "Impurities and traces data", "Microbiological specifications"], "Regulation (EC) 1223/2009, Annex I Part A"),
 ("2026-11-20-fake-cosmetics", "⚡ Update · UK", "Selling online? Know the <em>fake product</em> warning signs",
  "What the IPO found", ["Trading Standards tested 50 seized fakes", "40% contained potentially harmful substances",
   "Found: mercury, lead and methanol", "Red flags: no batch number or company details"], "UK IPO, Face the Fakes campaign, 2 Nov 2026"),
 ("2026-11-22-contract-manufacturer", "Contract manufacturing", "Another company makes your product. Who is <em>responsible</em>?",
  "You still need", ["Manufacturer follows GMP (Art. 8)", "Responsible Person ensures compliance (Art. 5)",
   "Safety assessment before launch (Art. 10)", "Corrective action if a product is non-compliant"], "Regulation (EC) 1223/2009, Arts 5, 8 and 10"),
 ("2026-11-23-eu-green-claims", "⚡ Regulatory update · EU", "Is your pack <em>“eco-friendly”</em>? EU rules changed",
  "Since 27 Sep 2026", ["Generic claims (“eco”, “green”) need proof", "Sustainability labels need a recognised scheme",
   "No whole-product claim for one aspect only", "Packaging, ads and online all count"], "Directive (EU) 2024/825"),
 ("2026-11-25-children-under-3", "Children's products", "Product for <em>children under 3</em>? Your CPSR needs more",
  "What changes", ["Part B needs a specific assessment for under-3s", "Extra attention to microbiological quality",
   "Label warnings reviewed in the assessment"], "Regulation (EC) 1223/2009 Annex I; Decision 2013/674/EU"),
 ("2026-11-26-cpsr-red-flags", "Safety report check", "Is your safety report <em>really</em> solid? 3 red flags",
  "Watch out for", ["A conclusion with no scientific reasoning", "A report never kept up to date",
   "No statement on required label warnings"], "Regulation (EC) 1223/2009, Art. 10 and Annex I Part B"),
 ("2026-11-28-exposure", "How assessors think", "A safe ingredient is not always safe. <em>Exposure</em> decides",
  "Your assessor checks", ["Where on the body it is applied", "How much is used, and how often",
   "How long it stays on the skin", "Sprays: inhalation counts too"], "Regulation (EC) 1223/2009, Annex I Part A"),
 ("2026-11-29-samples-testers", "Samples & testers", "Handing out <em>samples and testers</em>? Check the label first",
  "The rule", ["Samples and testers need an ingredient list", "Professional and hotel products too",
   "Free samples: no nominal content needed"], "UK Business Companion; Regulation (EC) 1223/2009, Art. 19"),
 ("2026-12-01-attar-oud-oils", "Perfume oils · UK &amp; EU", "Selling <em>attar or oud oil</em> in the UK or EU? Is it a cosmetic?",
  "Worn on skin = cosmetic. You need", ["A safety report (CPSR) before you sell", "IFRA certificate for your assessor",
   "Allergens on the label above 0.001%", "A Responsible Person + SCPN / CPNP"], "Regulation (EC) 1223/2009, Arts 2, 10, 13, 19; UK Cosmetics Regulation"),
]

JS = r"""
const ease=t=>t<0?0:t>1?1:1-Math.pow(1-t,3);
function show(el,t0,t,dur=0.6,dy=60){const p=ease((t-t0)/dur);el.style.opacity=p;el.style.transform=`translateY(${(1-p)*dy}px)`;}
function hide(el,t1,t,dur=0.4){const p=ease((t-t1)/dur);if(t>=t1){el.style.opacity=Math.min(+el.style.opacity,1-p);}}
window.render=function(t){
  const D=window.D, n=D.n;
  const listStart=3.2, itemGap=1.0, ctaStart=listStart+0.8+n*itemGap+1.6, total=ctaStart+4.0;
  document.getElementById('bar').style.width=(Math.min(t/total,1)*100)+'%';
  // hook
  const hk=document.getElementById('hookK'), hh=document.getElementById('hookH');
  show(hk,-1,t); show(hh,-1,t,0.8,90); /* hook fully visible from frame 0 */ hide(hk,listStart-0.5,t); hide(hh,listStart-0.5,t);
  // list
  const lk=document.getElementById('listK'); show(lk,listStart,t); hide(lk,ctaStart-0.4,t);
  document.querySelectorAll('.ri').forEach((el,i)=>{show(el,listStart+0.6+i*itemGap,t,0.55,0);
     const p=ease((t-(listStart+0.6+i*itemGap))/0.55); el.style.transform=`translateX(${(1-p)*-120}px)`; hide(el,ctaStart-0.4,t);});
  const sr=document.getElementById('src'); show(sr,listStart+0.6,t,0.6,0); hide(sr,ctaStart-0.4,t);
  // cta
  ['ctaA','ctaB','ctaC'].forEach((id,i)=>show(document.getElementById(id),ctaStart+i*0.35,t));
  // motif slow drift
  document.getElementById('mot').style.transform=`rotate(${t*3}deg)`;
  return total;
};
"""

def html(reel):
    name, kicker, hook, listk, items = reel[:5]
    source = reel[5] if len(reel) > 5 else ""
    rows = "".join(f'<div class="item ri" style="opacity:0;padding:30px 34px"><div class="num" style="width:68px;height:68px;font-size:34px">{i+1}</div>'
                   f'<div class="itext" style="font-size:44px">{t}</div></div>' for i, t in enumerate(items))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{theme_css(name, reel=True)}
.L{{position:absolute;left:90px;right:90px}}</style></head><body>
<div class="frame" style="width:{W}px;height:{H}px">
 <div id="mot" style="position:absolute;right:-260px;top:520px;width:760px;opacity:.22">{MOTIF}</div>
 <div style="position:absolute;left:0;top:0;height:10px;background:var(--mint)" id="bar"></div>
 <div class="L brand" style="top:150px;font-size:28px"><div><span class="dot"></span>COSMETIC SAFETY PRO</div><div class="pill" style="font-size:24px">UK · EU</div></div>
 <div class="L" style="top:640px">
   <div id="hookK" class="kicker" style="opacity:0;font-size:34px;margin-bottom:34px">{kicker}</div>
   <h1 id="hookH" style="opacity:0;font-size:{108 if len(hook)<60 else 96}px">{hook}</h1>
 </div>
 <div class="L" style="top:560px">
   <div id="listK" class="kicker" style="opacity:0;font-size:34px;margin-bottom:40px">{listk}</div>
   <div class="items" style="gap:22px">{rows}</div>
 </div>
 <div id="src" class="L" style="top:1480px;opacity:0;font-size:26px;color:var(--mute);letter-spacing:.02em">{("Source: " + source) if source else ""}</div>
 <div class="L" style="top:700px;text-align:left">
   <h1 id="ctaA" style="opacity:0;font-size:104px;margin-bottom:46px"><em>Save this</em> for your launch.</h1>
   <div id="ctaB" style="opacity:0;display:inline-block" class="cta"><span style="font-size:40px;padding:6px 10px;display:inline-block">Follow for UK &amp; EU cosmetic rules</span></div>
   <div id="ctaC" style="opacity:0;margin-top:56px;font-size:40px;color:var(--mute);line-height:1.5">Free formula check · WhatsApp<br><b style="color:var(--ink)">{WHATSAPP}</b><br>{SITE}</div>
 </div>
</div>
<script>window.D={{n:{len(items)}}};{JS}</script></body></html>"""

def render_reel(pg, reel):
    name = reel[0]
    pg.set_content(html(reel)); pg.wait_for_timeout(200)
    total = pg.evaluate("render(0)")
    nframes = int(total * FPS)
    final = os.path.join(OUT, name + ".mp4")
    out = os.path.join(OUT, name + "-silent.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-",
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-crf", "20", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(nframes):
        pg.evaluate(f"render({f / FPS})")
        ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
    ff.stdin.close(); ff.wait()
    add_music(out, final, seed=int(name[8:10]) * 7 + len(name)); os.remove(out)
    # cover frame (mid-hook)
    pg.evaluate("render(2.5)"); pg.screenshot(path=os.path.join(OUT, name + "-cover.jpg"), type="jpeg", quality=90)
    print("ok", name, round(total, 1), "s")

if __name__ == "__main__":
    which = [r[0] for r in NEWS] if sys.argv[1:] == ['news'] else (sys.argv[1:] or [r[0] for r in REELS])
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        for r in REELS + NEWS:
            if r[0] in which: render_reel(pg, r)
        b.close()
