"""Voiced 9:16 reels per language (35–45 s), brand colours + logo + music bed.

    python3 tools/lang_reels.py <tts_dir> fr [de it ...]
Output: reels/lang/<code>-cosmetics-checklist.mp4
"""
import sys, os, json, subprocess, base64
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(__file__))
from theme import CSS, MOTIF
from lang_content import LANGS, TOPICS
LANGS = {**LANGS, **TOPICS}  # topic reels are keyed '<code>-<slug>'
import music

W, H, FPS, SR = 1080, 1920, 30, 44100
GAP, TAIL, LEAD = 0.3, 0.5, 0.25  # LEAD short: voice starts almost immediately (hook in first 2 s)
END = 3.4  # end card: save / follow / WhatsApp
ROOT = os.path.join(os.path.dirname(__file__), "..")
LOGO = "data:image/png;base64," + base64.b64encode(open(os.path.join(ROOT, "branding", "logo-crop.png"), "rb").read()).decode()
DARK = "--bg:#0A2350;--bg2:#13306A;--ink:#F3F6FA;--mint:#7CC47E;--mute:rgba(243,246,250,.74);--line:rgba(124,196,126,.30)"
LIGHT = "--bg:#F2F6F9;--bg2:#FFFFFF;--ink:#022356;--mint:#0B6A80;--mute:rgba(2,35,86,.70);--line:rgba(11,106,128,.24)"

def _v(bg, card, ink, acc):
    def rgba(h, a):
        h = h.lstrip('#'); return "rgba(%d,%d,%d,%s)" % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
    return f"--bg:{bg};--bg2:{card};--ink:{ink};--mint:{acc};--mute:{rgba(ink,.74)};--line:{rgba(acc,.30)}"

# Each language gets its own (dark, light) palette pair. fr/de use the brand navy.
PALETTES = {
 "de": (_v("#14181F", "#1F2530", "#F2F4F8", "#4FB3FF"), _v("#EEF3F8", "#FFFFFF", "#14181F", "#1F6FD1")),  # graphite + electric blue
 "it": (_v("#3B1410", "#52201A", "#FBF1EC", "#F2A65A"), _v("#FBF3EA", "#FFFFFF", "#3B1410", "#B5452B")),  # terracotta + apricot
 "es": (_v("#2A1B3D", "#3A2854", "#FBF6FF", "#FFC857"), _v("#FFF8E6", "#FFFFFF", "#2A1B3D", "#B4541A")),  # aubergine + saffron
 "nl": (_v("#2B1A0E", "#3D2716", "#FFF4EA", "#FF9F43"), _v("#FFF4EA", "#FFFFFF", "#2B1A0E", "#C2410C")),  # cocoa + orange
 "pl": (_v("#0E2A33", "#173C47", "#F2F8F9", "#FF7A6B"), _v("#F3F8F9", "#FFFFFF", "#0E2A33", "#C2453A")),  # slate teal + coral
 "pt": (_v("#0F3B2E", "#16503F", "#F1FAF5", "#F2C14E"), _v("#EEF6F0", "#FFFFFF", "#0F3B2E", "#2E7D4F")),  # forest + gold
 "sv": (_v("#0B2545", "#13315C", "#F4F7FB", "#FFD23F"), _v("#F4F7FB", "#FFFFFF", "#0B2545", "#B88A00")),  # deep blue + yellow
 "fi": (_v("#1E1B3A", "#2A2650", "#F3F1FF", "#6EE7B7"), _v("#F2FBF7", "#FFFFFF", "#1E1B3A", "#0F8A5F")),  # aurora violet + mint
 "da": (_v("#3A0A10", "#52121B", "#FFF5EE", "#FFB38A"), _v("#FFF5EE", "#FFFFFF", "#3A0A10", "#C8102E")),  # Danish red + peach
 "hr": (_v("#2D3319", "#3B4322", "#F7F8EF", "#C4B5FD"), _v("#F6F7EE", "#FFFFFF", "#2D3319", "#6D28D9")),  # olive + lavender
 "sk": (_v("#2B1030", "#3D1A44", "#FBF3FC", "#5EEAD4"), _v("#F0FBF9", "#FFFFFF", "#2B1030", "#0F766E")),  # deep plum + aqua
 "hu": (_v("#1C1917", "#292524", "#F7F5F2", "#A3E635"), _v("#F7FBEF", "#FFFFFF", "#1C1917", "#4D7C0F")),  # warm black + lime
 "ro": (_v("#0C4A6E", "#115E82", "#F0F9FF", "#FDA4AF"), _v("#FFF1F3", "#FFFFFF", "#0C4A6E", "#BE185D")),  # petrol blue + rose
 "bg": (_v("#1E2A78", "#2B3A9C", "#F4F6FF", "#FF8A3D"), _v("#EEF1FF", "#FFFFFF", "#1E2A78", "#C2410C")),  # royal blue + tangerine
 "el": (_v("#1F2A1F", "#2D3B2D", "#F6FAF3", "#FFC9A8"), _v("#FFF6EF", "#FFFFFF", "#1F2A1F", "#B4532A")),  # charcoal green + peach
 "sl": (_v("#4A0D35", "#5E1745", "#FDF2F8", "#86EFAC"), _v("#F0FDF4", "#FFFFFF", "#4A0D35", "#9D174D")),  # deep berry + mint
 "lt": (_v("#241A14", "#33261D", "#F5FBFC", "#67E8F9"), _v("#ECFEFF", "#FFFFFF", "#241A14", "#0E7490")),  # espresso + sky cyan
 "lv": (_v("#1A2E05", "#263F0B", "#F7FEE7", "#F0ABFC"), _v("#FDF4FF", "#FFFFFF", "#1A2E05", "#A21CAF")),  # deep moss + orchid
 "et": (_v("#3B2A0A", "#4D3913", "#FFF8EB", "#93C5FD"), _v("#EFF6FF", "#FFFFFF", "#3B2A0A", "#1D4ED8")),  # amber brown + periwinkle
 "no": (_v("#3D0F1F", "#541A2E", "#FFF1F4", "#A7F3D0"), _v("#F0FDF8", "#FFFFFF", "#3D0F1F", "#047857")),  # fjord crimson + mint
 "de-perfume": (_v("#2B0F2E", "#3C1A40", "#FBF3FF", "#E8C27A"), _v("#FBF4E6", "#FFFFFF", "#2B0F2E", "#92400E")),  # velvet plum + champagne gold
 "fr-preservatives": (_v("#0F3D4C", "#17536A", "#F0FAFD", "#FDBA74"), _v("#FFF6EC", "#FFFFFF", "#0F3D4C", "#C2410C")),  # deep lagoon + orange
 "es-uv": (_v("#1F2937", "#2B3849", "#F5F7FA", "#FB923C"), _v("#FFF4EA", "#FFFFFF", "#1F2937", "#C2410C")),  # slate + sun orange
 "it-cmr": (_v("#1C1033", "#2B1A4B", "#F6F1FF", "#F9A8D4"), _v("#FDF2F8", "#FFFFFF", "#1C1033", "#BE185D")),  # night violet + pink
 "pl-poison": (_v("#0B2A2B", "#133C3E", "#F0FAF9", "#F87171"), _v("#FEF2F2", "#FFFFFF", "#0B2A2B", "#B91C1C")),  # dark spruce + coral red
 "en-hexyl": (_v("#062A35", "#0B3A48", "#EFFAFC", "#FDE047"), _v("#FEFCE8", "#FFFFFF", "#062A35", "#A16207")),  # midnight teal + lemon (2 Dec English update reel)
 "ro-labels": (_v("#262A10", "#353A18", "#FAFBF2", "#FF6B6B"), _v("#FFF1F0", "#FFFFFF", "#262A10", "#C81E1E")),  # graphite olive + coral red (3 Dec ro label language reel)
 "en-shipping": (_v("#2A0E0A", "#3D1812", "#FFF5F0", "#FBBF24"), _v("#FFFBEB", "#FFFFFF", "#2A0E0A", "#B45309")),  # oxblood + amber (4 Dec English reel: shipping perfume = dangerous goods)
 "en-clp": (_v("#151515", "#232323", "#F7F7F7", "#F97316"), _v("#FFF7ED", "#FFFFFF", "#151515", "#C2410C")),  # carbon + hazard orange (5 Dec English update reel: CLP label deadline 2030)
 "en-labelcheck": (_v("#0B1D51", "#142A6B", "#F4F6FF", "#FDBA8C"), _v("#FFF5EE", "#FFFFFF", "#0B1D51", "#C2410C")),  # dark cobalt + peach (6 Dec English lead reel: free label check)
 "en-rebrand": (_v("#1E1B3A", "#2B2752", "#F5F3FF", "#6EE7B7"), _v("#F0FDF8", "#FFFFFF", "#1E1B3A", "#047857")),  # dark slate violet + mint (8 Dec English reel: rebranding = Responsible Person)
 "en-omnibus9": (_v("#0F2A1D", "#173D2A", "#F0FDF4", "#F472B6"), _v("#FDF2F8", "#FFFFFF", "#0F2A1D", "#BE185D")),  # deep forest + hot pink (9 Dec English update reel: Omnibus IX draft)
 "nl-borderline": (_v("#073B3A", "#0E4E4C", "#F0FDFA", "#C4B5FD"), _v("#F5F3FF", "#FFFFFF", "#073B3A", "#6D28D9")),  # deep jade + lavender (7 Dec nl reel: cosmetic or medicine?)
 "pt-shades": (_v("#3B0A2A", "#521236", "#FFF7FB", "#FDE68A"), _v("#FEFCE8", "#FFFFFF", "#3B0A2A", "#A16207")),  # rosewood + butter yellow (10 Dec pt reel: shades & variants)
 "en-foodlook": (_v("#2B1B17", "#3D2820", "#FFF7ED", "#5EEAD4"), _v("#F0FDFA", "#FFFFFF", "#2B1B17", "#0F766E")),  # cocoa + aqua mint (11 Dec English reel: cosmetics that look like food)
 "en-eudrsoap": (_v("#052E16", "#0B3D22", "#F0FDF4", "#FB923C"), _v("#FFF7ED", "#FFFFFF", "#052E16", "#C2410C")),  # dark palm green + mango (12 Dec English update reel: EUDR palm soap)
 "en-pifcheck": (_v("#3F0D12", "#561A20", "#FFF5F5", "#7DD3FC"), _v("#F0F9FF", "#FFFFFF", "#3F0D12", "#0369A1")),  # deep burgundy + sky blue (13 Dec English lead reel: free PIF/CPSR gap check)
 "en-madeabroad": (_v("#0B3B2E", "#134E3D", "#F0FDF7", "#FDBA74"), _v("#FFF7ED", "#FFFFFF", "#0B3B2E", "#C2410C")),  # deep bottle green + apricot (15 Dec English reel: made in Pakistan/India, selling in UK)
 "en-silvernano": (_v("#0F172A", "#1E293B", "#F8FAFC", "#C4B5FD"), _v("#F5F3FF", "#FFFFFF", "#0F172A", "#6D28D9")),  # midnight slate + silver lilac (16 Dec English update reel: UK nano silver + 13 CMR bans)
 "sv-influencer": (_v("#2A1E2C", "#3A2A3D", "#FFF8F0", "#FCD34D"), _v("#FFFBEB", "#FFFFFF", "#2A1E2C", "#B45309")),  # aubergine grey + honey (14 Dec sv reel: influencer collab products)
 "cs-salon": (_v("#231942", "#33265A", "#FBF7FF", "#F5D0A9"), _v("#FFF7ED", "#FFFFFF", "#231942", "#B45309")),  # salon violet + champagne (17 Dec cs reel: salon/professional-use products)
 "en-organic": (_v("#231A0E", "#33270F", "#FBFAF2", "#BEF264"), _v("#F7FEE7", "#FFFFFF", "#231A0E", "#4D7C0F")),  # earth brown + leaf lime (18 Dec English reel: organic/COSMOS certificates are not legal compliance)
 "en-k1oxide": (_v("#1E0B2E", "#2E1245", "#FAF5FF", "#22D3EE"), _v("#ECFEFF", "#FFFFFF", "#1E0B2E", "#0E7490")),  # midnight plum + electric cyan (19 Dec ⚡ reel: SCCS vitamin K1 oxide not safe)
 "da-custom": (_v("#1A1440", "#271F57", "#FFF7ED", "#FDBA74"), _v("#FFF7ED", "#FFFFFF", "#1A1440", "#C2410C")),  # indigo night + apricot (21 Dec da reel: made-to-order custom blends)
 "en-perfumelabel": (_v("#0B2530", "#12333F", "#F2FAFB", "#FB7185"), _v("#FFF1F2", "#FFFFFF", "#0B2530", "#BE123C")),  # navy teal + coral blush (20 Dec 💬 lead reel: send us your perfume label)
 "en-edpedt": (_v("#111827", "#1F2937", "#FAF5FF", "#E879F9"), _v("#FDF4FF", "#FFFFFF", "#111827", "#A21CAF")),  # graphite blue + orchid fuchsia (22 Dec English reel: EDP/EDT not legal categories)
 "en-mpsreport": (_v("#00382B", "#0B4A3A", "#F0FDF4", "#FACC15"), _v("#FEFCE8", "#FFFFFF", "#00382B", "#A16207")),  # Commons green + gold (23 Dec ⚡ reel: UK MPs report on beauty regulation gaps)
 "en-filters": (_v("#2B0B1E", "#3D1230", "#FFF1F2", "#FCA5A5"), _v("#FFF1F2", "#FFFFFF", "#2B0B1E", "#BE123C")),  # dark mulberry + salmon (24 Dec reel: filters & before/after photos in beauty ads, ASA)
 "en-12rules": (_v("#0A2620", "#123A31", "#F0FDF4", "#F4C542"), _v("#F7F5EA", "#FFFFFF", "#0A2620", "#8A6A00")),  # deep spruce + gold (25 Dec reel: 12 quick cosmetic rules)
 "en-henna": (_v("#2A0F14", "#3D1820", "#FFF8F0", "#D4C14A"), _v("#FEFCE8", "#FFFFFF", "#2A0F14", "#854D0E")),  # black cherry + mehndi olive gold (26 Dec reel: black henna / PPD on skin not allowed)
 "en-tattoo": (_v("#14101F", "#221B33", "#FFF8F0", "#F25C3B"), _v("#FFF4EE", "#FFFFFF", "#14101F", "#C2410C")),  # ink black-violet + vermilion (27 Dec reel: tattoo/PMU inks not cosmetics, REACH)
 "en-perfumemistakes": (_v("#2E1065", "#3B1A7A", "#FAF5FF", "#FBBF24"), _v("#FFFBEB", "#FFFFFF", "#2E1065", "#B45309")),  # aubergine + amber (28 Dec reel: 3 common perfume compliance mistakes)
 "en-glyoxylic": (_v("#1C1410", "#2A1E17", "#FFF7ED", "#38BDF8"), _v("#F0F9FF", "#FFFFFF", "#1C1410", "#0369A1")),  # dark chocolate + sky blue (29 Dec \u26a1 reel: SCCS glyoxylic acid hair straighteners not safe)
 "en-resolution": (_v("#13293D", "#1D3A55", "#F8FAFC", "#F9A8D4"), _v("#FDF2F8", "#FFFFFF", "#13293D", "#BE185D")),  # harbour blue + blossom pink (30 Dec reel: 2027 compliance resolution, 3 things)
 "en-sagcs": (_v("#3A0B1F", "#521230", "#FFF1F5", "#86EFAC"), _v("#F0FDF4", "#FFFFFF", "#3A0B1F", "#15803D")),  # wine + mint (31 Dec \u26a1 reel: UK SAG-CS benzyl salicylate limits + 56 allergens recommendation)
 "en-omnibus6": (_v("#082F6B", "#0E3D86", "#F8FAFC", "#FFD43B"), _v("#FFFBEB", "#FFFFFF", "#082F6B", "#B45309")),  # EU navy + star yellow (1 Jan 2027 \u26a1 reel: Omnibus VI Reg 2026/2655 published)
 "en-ifracat": (_v("#10231C", "#173328", "#F7FAF8", "#F5A88E"), _v("#FFF4EF", "#FFFFFF", "#10231C", "#C2410C")),  # dark eucalyptus + rose gold (2 Jan 2027 reel: same perfume oil, different IFRA category limits)
 "cs": (_v("#12203F", "#1C2E57", "#F5F7FB", "#FF5C5C"), _v("#F6F7FB", "#FFFFFF", "#12203F", "#D7141A")),  # ink navy + Czech red
}

_kok = None
PIPER_DIR = os.environ.get("PIPER_DIR", "")
def say(text, tts):
    global _kok
    if tts[0] == "kokoro":
        from kokoro_onnx import Kokoro
        if _kok is None:
            _kok = Kokoro(os.path.join(TTS_DIR, "kokoro-q8.onnx"), os.path.join(TTS_DIR, "voices.bin"))
        s, sr = _kok.create(text, voice=tts[1], lang=tts[2], speed=1.12)
    elif tts[0] == "piper":
        tmp = "/tmp/_piper.wav"
        model = os.path.join(PIPER_DIR, tts[1] + ".onnx")
        subprocess.run(["python3", "-m", "piper", "-m", model, "-f", tmp, "--length-scale", str(tts[2] if len(tts) > 2 else 0.92)],
                       input=text.encode(), check=True, capture_output=True)
        s, sr = sf.read(tmp, dtype="float32")
        if s.ndim > 1: s = s.mean(1)
    else:
        tmp = "/tmp/_esp.wav"
        subprocess.run(["espeak-ng", "-v", tts[1], "-s", "165", "-w", tmp, text], check=True, capture_output=True)
        s, sr = sf.read(tmp, dtype="float32")
        if s.ndim > 1: s = s.mean(1)
    s = resample_poly(np.asarray(s, np.float32), SR, sr).astype(np.float32)
    return s / (np.abs(s).max() or 1) * 0.85

# End-card call to action, per language: (kicker, title, [save line, follow line, WhatsApp line]).
# Add an entry for every new language (natural native wording); falls back to English.
CTA = {
 "sv": ("Innan du går", "<em>Spara</em> den här checklistan", ["Spara den inför din lansering", "Följ oss för EU- och UK-regler", "Gratis koll: WhatsApp +44 7868 737497"]),
 "cs": ("Než odejdete", "<em>Uložte</em> si tento přehled", ["Uložte si ho na uvedení produktu", "Sledujte nás: pravidla EU a UK", "Bezplatná kontrola: WhatsApp +44 7868 737497"]),
 "en": ("Before you go", "<em>Save</em> this checklist", ["Save it for your launch", "Follow for UK &amp; EU cosmetic rules", "Free check: WhatsApp +44 7868 737497"]),
 "sl": ("Preden greste", "<em>Shranite</em> ta seznam", ["Shranite ga za lansiranje", "Sledite nam za pravila EU in UK", "Brezplačen pregled: WhatsApp +44 7868 737497"]),
 "lv": ("Pirms dodaties tālāk", "<em>Saglabājiet</em> šo sarakstu", ["Saglabājiet to produkta laišanai tirgū", "Sekojiet mums par ES un AK noteikumiem", "Bezmaksas pārbaude: WhatsApp +44 7868 737497"]),
 "lt": ("Prieš išeidami", "<em>Išsaugokite</em> šį sąrašą", ["Išsaugokite produkto pristatymui", "Sekite mus dėl ES ir JK taisyklių", "Nemokama patikra: WhatsApp +44 7868 737497"]),
 "de": ("Bevor Sie gehen", "<em>Speichern</em> Sie diese Checkliste", ["Für Ihren Launch speichern", "Folgen für EU- &amp; UK-Kosmetikregeln", "Kostenloser Check: WhatsApp +44 7868 737497"]),
 "fr": ("Avant de partir", "<em>Enregistrez</em> cette liste", ["Enregistrez-la pour votre lancement", "Suivez-nous pour les règles UE &amp; UK", "Vérification gratuite : WhatsApp +44 7868 737497"]),
 "es": ("Antes de irse", "<em>Guarde</em> esta lista", ["Guárdela para su lanzamiento", "Síganos para las normas UE y UK", "Revisión gratuita: WhatsApp +44 7868 737497"]),
 "it": ("Prima di andare", "<em>Salva</em> questa lista", ["Salvala per il tuo lancio", "Seguici per le regole UE e UK", "Controllo gratuito: WhatsApp +44 7868 737497"]),
 "pl": ("Zanim pójdziesz", "<em>Zapisz</em> tę listę", ["Zapisz ją na czas premiery", "Obserwuj nas: zasady UE i UK", "Bezpłatna weryfikacja: WhatsApp +44 7868 737497"]),
 "et": ("Enne lahkumist", "<em>Salvestage</em> see nimekiri", ["Salvestage see turuletuleku jaoks", "Jälgige meid ELi ja UK reeglite jaoks", "Tasuta kontroll: WhatsApp +44 7868 737497"]),
 "no": ("Før du går", "<em>Lagre</em> denne listen", ["Lagre den til lanseringen", "Følg oss for EU- og UK-regler", "Gratis sjekk: WhatsApp +44 7868 737497"]),
 "ro": ("Înainte să plecați", "<em>Salvați</em> această listă", ["Salvați-o pentru lansare", "Urmăriți-ne pentru regulile UE și UK", "Verificare gratuită: WhatsApp +44 7868 737497"]),
 "nl": ("Voordat u gaat", "<em>Bewaar</em> deze checklist", ["Bewaar hem voor uw lancering", "Volg ons voor EU- &amp; VK-cosmeticaregels", "Gratis check: WhatsApp +44 7868 737497"]),
 "pt": ("Antes de sair", "<em>Guarde</em> esta lista", ["Guarde-a para o seu lançamento", "Siga-nos para as regras da UE e do Reino Unido", "Análise gratuita: WhatsApp +44 7868 737497"]),
 "da": ("Før du går", "<em>Gem</em> denne tjekliste", ["Gem den til din lancering", "Følg os for EU- og UK-regler", "Gratis tjek: WhatsApp +44 7868 737497"]),
 "hr": ("Prije nego odete", "<em>Spremite</em> ovaj popis", ["Spremite ga za lansiranje", "Pratite nas za pravila EU i UK", "Besplatna provjera: WhatsApp +44 7868 737497"]),
}

def with_end(lang, scenes, tl, start=None):
    """Append the end-card scene (visual only, music continues). Returns scenes, tl, total."""
    k, t, lines = LANGS[lang].get("cta") or CTA.get(LANGS[lang].get("base", lang)) or CTA["en"]
    st = start if start is not None else tl[-1]["start"] + tl[-1]["dur"]
    tl = tl[:-1] + [dict(tl[-1], dur=st - tl[-1]["start"])] + [{"start": st, "dur": END, "seg": [0.25, 0.75, 1.25]}]
    scenes = list(scenes) + [(k, t, False, [(None, b) for b in lines])]
    return scenes, tl, st + END

def synth(scenes, tts):
    tl, parts, t = [], [np.zeros(int(LEAD * SR), np.float32)], LEAD
    for kicker, title, big, segs in scenes:
        st, seg = t, []
        for text, _ in segs:
            a = say(text, tts); seg.append(t - st); parts.append(a); t += len(a) / SR
            parts.append(np.zeros(int(GAP * SR), np.float32)); t += GAP
        parts.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
        tl.append({"start": st, "dur": t - st, "seg": seg})
    return np.concatenate(parts), tl

JS = r"""
const ease=t=>t<0?0:t>1?1:1-Math.pow(1-t,3);
window.render=function(t){
  const T=window.TL; let cur=0; for(let i=0;i<T.length;i++) if(t>=T[i].start) cur=i;
  document.querySelectorAll('.scene').forEach((el,i)=>{
    const s=T[i], lt=t-s.start; let o=i===cur?Math.min(ease(lt/0.45),1-ease((lt-(s.dur-0.4))/0.4)):0;
    if(i===0&&i===cur){ // intro is fully visible from frame 0 so the auto thumbnail is never black
      o=1-ease((lt-(s.dur-0.4))/0.4); el.style.opacity=o; el.style.visibility='visible';
      el.querySelectorAll('.ttl').forEach(h=>h.style.transform='none'); return;}
    if(i===T.length-1&&i===cur) o=Math.min(1,ease(lt/0.45));
    el.style.opacity=Math.max(0,o); el.style.visibility=o>0?'visible':'hidden'; if(i!==cur&&!(i===0&&t<s.start)) return;
    el.querySelectorAll('.ttl').forEach(h=>{const p=ease((Math.max(lt,0))/0.7); h.style.transform=`translateY(${(1-p)*60}px)`;});
    el.querySelectorAll('.card').forEach(c=>{const q=ease((lt-s.seg[+c.dataset.seg])/0.5); c.style.opacity=q; c.style.transform=`translateX(${(1-q)*-90}px)`;});
  });
  const tot=T[T.length-1].start+T[T.length-1].dur; document.getElementById('bar').style.width=(Math.min(t/tot,1)*100)+'%';
  document.getElementById('fr').className='frame s'+cur;
  const m=document.getElementById('mot'); m.style.transform=`rotate(${t*3}deg)`;
};
"""

def page(lang, scenes, tl):
    css = ""; html = ""
    for i, (kicker, title, big, segs) in enumerate(scenes):
        dk, lt = PALETTES.get(lang, (DARK, LIGHT)); css += f".s{i}{{{dk if i % 2 == 0 else lt}}}"
        cards = "".join(
            f'<div class="item card" data-seg="{j}" style="opacity:0;padding:24px 30px"><div class="num" style="width:62px;height:62px;font-size:30px">{n}</div>'
            f'<div class="itext" style="font-size:42px">{b}</div></div>'
            for n, (j, b) in enumerate([(j, b) for j, (_, b) in enumerate(segs) if b], 1))
        logo = (f'<div class="ttl" style="width:420px;height:420px;background:#fff;border-radius:44px;display:flex;align-items:center;justify-content:center;'
                f'box-shadow:0 30px 80px rgba(0,0,0,.28);margin-bottom:70px"><img src="{LOGO}" style="width:350px"></div>') if big and i > 0 else ""
        hook = i == 0  # first scene = the hook: no big logo, title larger and lower so it fills the frame from frame 0
        html += (f'<div class="scene s{i}" style="position:absolute;inset:0;background:var(--bg);opacity:0">'
                 f'<div style="position:absolute;left:90px;right:90px;top:{560 if hook else 330 if big else 380}px">{logo}'
                 f'<div class="kicker" style="font-size:32px;margin-bottom:30px">{kicker}</div>'
                 f'<h1 class="ttl" style="font-size:{124 if hook else 100 if big else 92}px">{title}</h1>'
                 f'<div class="items" style="gap:20px;margin-top:56px">{cards}</div></div></div>')
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>{CSS}{css}
.scene .kicker{{color:var(--mint)}} .scene h1{{color:var(--ink)}} .scene h1 em{{color:var(--mint)}}
.scene .item{{background:var(--bg2);border-color:var(--line)}} .scene .num{{background:var(--mint);color:var(--bg)}} .scene .itext{{color:var(--ink)}}
</style></head><body><div id="fr" class="frame s0" style="width:{W}px;height:{H}px">{html}
<div id="mot" style="position:absolute;right:-300px;top:1150px;width:820px;opacity:.13;color:var(--mint);z-index:3;pointer-events:none">{MOTIF}</div>
<div class="brand" style="position:absolute;left:90px;right:90px;top:90px;z-index:5">
 <div style="display:flex;align-items:center;gap:20px"><span style="background:#fff;border-radius:18px;padding:8px 12px;display:inline-flex"><img src="{LOGO}" style="height:96px"></span><span style="font-size:28px">COSMETIC SAFETY PRO</span></div>
 <div class="pill" style="font-size:26px">{LANGS[lang]['flag']} · UK · EU</div></div>
<div style="position:absolute;left:90px;right:90px;bottom:120px;font-size:30px;color:var(--mute);z-index:5;line-height:1.5">cosmeticsafetypro.com<br>WhatsApp +44 7868 737497</div>
<div id="bar" style="position:absolute;left:0;bottom:0;height:12px;background:var(--mint);z-index:6"></div>
</div><script>window.TL={json.dumps(tl)};{JS}</script></body></html>"""

def build(lang):
    spec = LANGS[lang]; scenes = spec["scenes"]
    voice, tl = synth(scenes, spec["tts"])
    scenes, tl, total = with_end(lang, scenes, tl)
    bed = music.make(total, seed=hash(lang) % 1000).astype(np.float32)[:, 0] / 32767 * 0.20
    v = np.zeros_like(bed); v[:len(voice)] = voice
    mix = np.clip(v + bed, -0.98, 0.98)
    out_dir = os.path.join(ROOT, "reels", "lang"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, spec.get("out", f"{lang}-cosmetics-checklist") + ".mp4"); wav = out + ".wav"
    sf.write(wav, np.stack([mix, mix], 1), SR)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(page(lang, scenes, tl)); pg.wait_for_timeout(300)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-", "-i", wav,
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-r", str(FPS), "-af", "loudnorm=I=-14:TP=-1.5",
            "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            pg.evaluate(f"render({f / FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        ff.stdin.close(); ff.wait()
        pg.evaluate(f"render({tl[1]['start'] + tl[1]['dur'] - 1})")
        pg.screenshot(path=out.replace(".mp4", "-cover.jpg"), type="jpeg", quality=88); b.close()
    os.remove(wav)
    print("ok", lang, round(total, 1), "s", flush=True)

if __name__ == "__main__":
    TTS_DIR = sys.argv[1]
    for l in sys.argv[2:]: build(l)
