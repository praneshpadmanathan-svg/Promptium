# Upload Dropzone (Buttons & Hover)

> A file dropzone whose dashed border starts marching when a file hovers, then shows a file card with a progress bar and a drawn checkmark.

Source: https://promptium-jet.vercel.app/fx/upload-dropzone.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#upload-dropzone · Library: https://promptium-jet.vercel.app

Tags: css, upload, dropzone, form

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `stroke-dasharray`: dash pattern of the border
- `1.4s`: progress fill duration (replace with real upload progress)
- `states`: 'over', 'up' and 'done' classes on .dz

## Code

```html
<div class="dz"><svg class="bd" aria-hidden="true"><rect width="100%" height="100%" rx="20"/></svg><div class="idle"><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/></svg></div><p class="t1">Drop files to upload</p><p class="t2">or <u>browse</u></p></div><div class="fl"><i class="doc"></i><div class="mt"><b>notes-final.pdf</b><span class="pb"><span></span></span></div><svg class="ok" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.dz{position:relative;width:min(86vw,380px);height:min(70vh,250px);display:grid;place-items:center;border-radius:20px;background:#fff;transition:background .35s,transform .45s cubic-bezier(.2,.8,.2,1)}
.bd{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.bd rect{fill:none;stroke:#c7c7cc;stroke-width:1.5;stroke-dasharray:8 7;transition:stroke .3s}
.dz.over{background:#f0f6ff;transform:scale(1.02)}.dz.over .bd rect{stroke:#0071e3;animation:march .8s linear infinite}@keyframes march{to{stroke-dashoffset:-15}}
.idle{display:flex;flex-direction:column;align-items:center;transition:opacity .3s}.up .idle,.done .idle{opacity:0}
.ic{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:#f2f2f7;transition:transform .45s cubic-bezier(.2,1.4,.4,1),background .3s}
.ic svg{width:26px;height:26px;fill:none;stroke:#86868b;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:stroke .3s}
.over .ic{transform:translateY(-6px) scale(1.08);background:#0071e3}.over .ic svg{stroke:#fff}
.t1{margin:14px 0 4px;font-weight:600;font-size:16px}.t2{margin:0;color:#86868b;font-size:14px}.t2 u{color:#0071e3;text-decoration:none;cursor:pointer}
.fl{position:absolute;left:20px;right:20px;top:50%;display:flex;align-items:center;gap:12px;padding:14px;border-radius:14px;background:#f5f5f7;opacity:0;transform:translateY(-50%) scale(.96);transition:opacity .3s,transform .45s cubic-bezier(.2,1.2,.4,1)}
.up .fl,.done .fl{opacity:1;transform:translateY(-50%)}
.doc{flex:none;width:32px;height:40px;border-radius:6px;background:linear-gradient(135deg,#ff6b5b,#ff375f)}
.mt{flex:1;min-width:0}.mt b{display:block;font-size:14px;margin-bottom:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pb{display:block;height:5px;border-radius:3px;background:#e3e3e8;overflow:hidden}.pb span{display:block;height:100%;border-radius:inherit;background:#0071e3;transform:scaleX(0);transform-origin:left}
.up .pb span{transform:scaleX(1);transition:transform 1.4s cubic-bezier(.4,0,.2,1)}.done .pb span{transform:scaleX(1);background:#34c759}
.ok{flex:none;width:24px;height:24px;fill:none;stroke:#34c759;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:22;stroke-dashoffset:22;transition:stroke-dashoffset .4s .1s}.done .ok{stroke-dashoffset:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const dz=document.querySelector('.dz');let auto=true;const st=s=>dz.className='dz '+s;
function upload(){st('up');setTimeout(()=>st('done'),1600);setTimeout(()=>st(''),3400)}
const seq=[['over',1200],['up',1700],['done',1500],['',1100]];let k=0;
(function step(){if(!auto)return;const [s,ms]=seq[k++%seq.length];st(s);setTimeout(step,ms)})();
addEventListener('pointerdown',()=>auto=false,{once:true});
dz.addEventListener('dragover',e=>{e.preventDefault();auto=false;st('over')});dz.addEventListener('dragleave',()=>st(''));
dz.addEventListener('drop',e=>{e.preventDefault();upload()});dz.querySelector('u').addEventListener('click',()=>{auto=false;upload()});
</script>
```
