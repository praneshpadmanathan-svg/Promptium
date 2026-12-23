from fx1 import fx

FP = [("<link> tag","the Google Fonts import; keep it in <head>"),("font-family","heading and body fonts"),("colors","background and text colors")]

def font_card(display, dw, body, bw, head, sub, bg, fg, accent, style, extra_css=""):
    fam = lambda f, w: f.replace(" ", "+") + ":wght@" + w
    fams = [fam(display, dw)] + ([fam(body, bw)] if body != display else [])
    link = "https://fonts.googleapis.com/css2?" + "&".join("family=" + f for f in fams) + "&display=swap"
    gen = 'serif' if any(k in display for k in ('Serif','Garamond','Playfair','Bodoni','Fraunces','Lora','Crimson','Old Standard','Slab','Instrument','Great Vibes','Unifraktur')) else ('monospace' if 'Mono' in display else 'sans-serif')
    return f'''
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{link}" rel="stylesheet">
<main><small>{display} + {body}</small><h1>{head}</h1><p>{sub}</p></main>
<style>
html,body{{margin:0;height:100%;overflow:hidden;background:{bg};color:{fg}}}
main{{position:fixed;inset:0;display:grid;align-content:center;gap:2.4vmin;padding:0 9vw}}
small{{font:500 2.6vmin/1 '{body}',system-ui,sans-serif;color:{accent};opacity:.9}}
h1{{margin:0;font-family:'{display}',{gen};font-weight:{dw.split(';')[0]};font-size:12vmin;line-height:1;{style}}}
p{{margin:0;max-width:34em;font:{bw.split(';')[0]} 3.3vmin/1.5 '{body}',system-ui,sans-serif;opacity:.75}}
main>*{{opacity:0;transform:translateY(14px);animation:in 1s cubic-bezier(.2,.8,.2,1) forwards}}
h1{{animation-delay:.12s}}p{{animation-delay:.24s}}
@keyframes in{{to{{opacity:1;transform:none}}}}
{extra_css}
</style>
'''

F = [
("font-editorial","Editorial Serif","Playfair Display","700","Inter","400","The quiet art of attention.","A magazine-style pairing: a high-contrast serif headline over clean, modern body text.","#faf7f2","#1b1a17","#b0472d","letter-spacing:-.02em"),
("font-swiss","Swiss Grotesk","Inter Tight","800","Inter","400","Fewer things, done well.","Tight, heavy grotesk headlines with neutral body text. The default for modern product sites.","#fff","#111","#0071e3","letter-spacing:-.05em"),
("font-tech-mono","Tech Mono","JetBrains Mono","700","Inter","400","build --fast","A developer-tool look: monospace headlines with a friendly sans for paragraphs.","#0d1117","#e6edf3","#3fb950","letter-spacing:-.03em"),
("font-geometric","Geometric Clean","Outfit","700","Outfit","300","Shapes that feel friendly.","Round geometric letterforms, perfect for startups, apps and playful brands.","#f2f0ff","#24205a","#6c5ce7","letter-spacing:-.03em"),
("font-luxury","Luxury Didone","Bodoni Moda","600","Montserrat","300","Maison Lumière","A fashion and luxury pairing: a thin, elegant didone with spaced-out sans details.","#0c0c0c","#f1e9dc","#c9a86a","letter-spacing:.02em"),
("font-humanist","Warm Humanist","Fraunces","600","Source Sans 3","400","Made by hand, with care.","A soft, characterful serif that feels warm and crafted, paired with an easy-reading sans.","#fff4e8","#3b2414","#d9622b","letter-spacing:-.02em"),
("font-brutal","Brutal Display","Archivo Black","400","Archivo","400","LOUD AND CLEAR","Heavy, wide, all-caps impact for bold landing pages and posters.","#ffde03","#000","#000","letter-spacing:-.03em;text-transform:uppercase"),
("font-condensed","Condensed Sport","Bebas Neue","400","Barlow","400","GAME DAY ENERGY","Tall condensed caps with a sporty sans, great for events and big numbers.","#0b1d3a","#fff","#ff4d2e","letter-spacing:.02em;font-size:16vmin"),
("font-rounded","Soft Rounded","Nunito","800","Nunito","400","Hello, friend!","Fully rounded terminals that feel gentle and approachable, ideal for kids and wellness.","#e8f7f1","#0f3d2e","#1aa179","letter-spacing:-.02em"),
("font-classic-book","Classic Book","EB Garamond","600","EB Garamond","400","Once upon a time","A timeless book typeface for long reading, essays and literary sites.","#f6f1e7","#2a2118","#8a5a2b","letter-spacing:-.01em;font-style:italic"),
("font-space","Space Grotesk","Space Grotesk","700","Space Grotesk","400","Into the unknown.","Quirky grotesk with technical details, popular for crypto, AI and science brands.","#08080f","#f5f5ff","#8b7bff","letter-spacing:-.04em"),
("font-neo-serif","Modern Serif","Instrument Serif","400","Inter","400","Design with intent.","The refined serif that many modern studios use for elegant, calm headlines.","#f4f4f2","#151515","#7a7a7a","letter-spacing:-.03em;font-size:14vmin"),
("font-handwritten","Handwritten Note","Caveat","700","Nunito","400","Thanks for being here!","A natural handwriting script for personal notes, invitations and friendly accents.","#fffbea","#2d2a26","#e8590c","font-size:15vmin"),
("font-retro","Retro Seventies","Righteous","400","Poppins","400","Groovy Sounds","Bold retro display letters straight out of a seventies record sleeve.","#2b1a0f","#ffcf70","#ff7b3a","letter-spacing:.01em;text-shadow:.05em .05em 0 #ff7b3a"),
("font-pixel","Pixel Arcade","Press Start 2P","400","VT323","400","PRESS START","Chunky pixel lettering for game sites and retro arcade vibes.","#120a24","#7cfc9a","#ff4ecd","font-size:7.5vmin;line-height:1.3"),
("font-gothic","Blackletter","UnifrakturMaguntia","400","Cormorant Garamond","500","Fable & Folklore","Old-world blackletter headlines with a refined companion serif.","#1a120d","#efe2c8","#b88a3c","font-size:13vmin"),
("font-elegant-script","Elegant Script","Great Vibes","400","Cormorant Garamond","500","Save the Date","A flowing calligraphic script for weddings, invitations and beauty brands.","#fbf5f2","#3b2b2f","#b06a7a","font-size:16vmin;line-height:1.1"),
("font-ultra-thin","Ultra Thin","Manrope","200","Manrope","400","Quiet confidence.","Feather-light display weights for minimal, high-end product pages.","#000","#f5f5f7","#86868b","letter-spacing:-.04em;font-size:13vmin"),
("font-mixed-weight","Mixed Weights","Inter Tight","300;800","Inter","400","Think <b>bigger.</b>","One family, two extremes: light and black weights in the same line for contrast.","#fff","#111","#ff375f","letter-spacing:-.05em","h1 b{font-weight:800}"),
("font-outline-display","Outline Display","Syne","800","Syne","400","Creative Studio","Wide, expressive outlined letters with a bright accent label, a favorite for agencies.","#0e0e0e","#fff","#e9ff4f","letter-spacing:-.03em;-webkit-text-stroke:2px #fff;color:transparent"),
("font-japanese-minimal","Zen Minimal","Zen Kaku Gothic New","700","Zen Kaku Gothic New","400","静けさ Stillness","A calm Japanese-inspired pairing that handles both Japanese and Latin text beautifully.","#f3efe6","#2b2b2b","#b33a3a","letter-spacing:.02em"),
("font-variable-wave","Variable Weight Wave","Roboto Flex","100..1000","Inter","400","Elastic","A variable font that pulses smoothly from hairline to ultra-black, showing off its weight axis.","#0b0b0f","#fff","#64d2ff","font-size:20vmin;font-weight:400;animation:vw 3s ease-in-out infinite","@keyframes vw{0%,100%{font-weight:150}50%{font-weight:1000}}h1{opacity:1!important;transform:none!important}"),
("font-newspaper","Newspaper","Old Standard TT","700","Libre Franklin","400","The Daily Ledger","Classic newsprint headlines with a sturdy sans for captions and articles.","#f4efe4","#121212","#121212","letter-spacing:-.02em"),
("font-chunky-serif","Chunky Slab","Roboto Slab","800","Roboto","400","Built to last.","Heavy slab serifs that feel solid and trustworthy, good for tools and outdoors brands.","#1f3b2d","#f3efe0","#e0b84b","letter-spacing:-.02em"),
("font-futuristic","Futuristic","Orbitron","800","Exo 2","400","HYPERDRIVE","Squared, sci-fi letterforms for gaming, tech launches and space themes.","#02040c","#bff7ff","#00e5ff","letter-spacing:.06em;text-shadow:0 0 30px #00e5ff88"),
("font-friendly-serif","Friendly Serif","Lora","700","Lato","400","Stories worth sharing.","A balanced serif and sans pairing for blogs, newsletters and personal sites.","#fff","#222","#2f7d6d","letter-spacing:-.01em"),
("font-display-italic","Italic Accent","DM Serif Display","400","DM Sans","400","Fresh <i>ideas</i> daily.","A display serif with a single italic word for emphasis, a modern editorial trick.","#f2f6ff","#0f1b3d","#3b5bdb","letter-spacing:-.02em","h1 i{color:#3b5bdb}"),
("font-stencil","Stencil Utility","Big Shoulders Stencil Display","800","Barlow","400","FIELD KIT 01","Industrial stencil lettering for utility, military-inspired and outdoor brands.","#2f3326","#e8e2c4","#d7a33a","letter-spacing:.03em;font-size:15vmin"),
("font-cute-display","Bubbly Display","Fredoka","700","Fredoka","400","Snack Time!","Puffy, bouncy letters that feel fun, perfect for kids, food and games.","#ffe3ec","#7a1f3d","#ff4d8d","letter-spacing:-.01em;font-size:14vmin"),
("font-academic","Academic","Crimson Pro","600","IBM Plex Sans","400","On the Origin of Ideas","A scholarly serif with a precise sans, suited for research and documentation.","#fdfcf8","#1c2733","#6b4f9e","letter-spacing:-.01em"),
]
for row in F:
    slug,name,disp,dw,body,bw,head,sub,bg,fg,acc,style,*extra = row
    fx(slug,name,"Fonts",sub,["typography","google-fonts","pairing"],FP,font_card(disp,dw,body,bw,head,sub,bg,fg,acc,style,extra[0] if extra else ""))
