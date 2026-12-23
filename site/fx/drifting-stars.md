# Drifting Stars (Backgrounds)

> Three layers of stars drifting upward at different speeds for quiet depth.

Source: https://promptium-jet.vercel.app/fx/drifting-stars.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#drifting-stars · Library: https://promptium-jet.vercel.app

Tags: css, background

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values in the CSS
- `size`: background-size / dimensions
- `duration`: animation speed

## Code

```html
<i class="s s1"></i><i class="s s2"></i><i class="s s3"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#05060d,#141a33)}.s{position:fixed;left:0;top:0;width:1px;height:1px;border-radius:50%;animation:up linear infinite}.s::after{content:'';position:absolute;left:0;top:100vh;width:1px;height:1px;border-radius:50%;box-shadow:inherit}.s1{box-shadow:23.5vw 23.6vh 0 1px #fff,19.4vw 36.6vh 0 1px #fff,7.3vw 65.1vh 0 1px #fff,95.4vw 39.0vh 0 1px #fff,71.9vw 93.3vh 0 1px #fff,4.3vw 14.2vh 0 1px #fff,80.6vw 83.8vh 0 1px #fff,63.9vw 16.0vh 0 1px #fff,41.3vw 86.8vh 0 1px #fff,88.6vw 80.3vh 0 1px #fff,20.3vw 85.4vh 0 1px #fff,37.5vw 71.7vh 0 1px #fff,13.7vw 97.1vh 0 1px #fff,60.4vw 72.3vh 0 1px #fff,21.2vw 61.7vh 0 1px #fff,58.1vw 59.1vh 0 1px #fff,35.9vw 72.8vh 0 1px #fff,34.1vw 29.5vh 0 1px #fff,16.4vw 68.4vh 0 1px #fff,11.2vw 22.6vh 0 1px #fff,6.9vw 64.4vh 0 1px #fff,55.6vw 54.3vh 0 1px #fff,3.9vw 44.0vh 0 1px #fff,34.3vw 9.3vh 0 1px #fff,0.3vw 99.8vh 0 1px #fff,12.2vw 30.2vh 0 1px #fff,26.9vw 59.7vh 0 1px #fff,7.7vw 47.0vh 0 1px #fff,36.7vw 83.5vh 0 1px #fff,0.6vw 33.5vh 0 1px #fff,49.7vw 97.0vh 0 1px #fff,51.7vw 47.4vh 0 1px #fff,67.0vw 29.7vh 0 1px #fff,3.2vw 50.1vh 0 1px #fff,91.0vw 73.8vh 0 1px #fff,25.8vw 68.4vh 0 1px #fff,84.9vw 25.9vh 0 1px #fff,58.8vw 35.6vh 0 1px #fff,24.4vw 28.7vh 0 1px #fff,20.4vw 35.1vh 0 1px #fff,3.8vw 39.8vh 0 1px #fff,8.7vw 75.8vh 0 1px #fff,60.0vw 0.4vh 0 1px #fff,77.4vw 19.0vh 0 1px #fff,48.1vw 55.5vh 0 1px #fff,33.3vw 28.9vh 0 1px #fff,43.5vw 13.7vh 0 1px #fff,86.4vw 11.2vh 0 1px #fff,82.4vw 21.8vh 0 1px #fff,30.3vw 38.8vh 0 1px #fff,3.3vw 12.8vh 0 1px #fff,36.1vw 44.2vh 0 1px #fff,87.6vw 99.0vh 0 1px #fff,4.4vw 53.5vh 0 1px #fff,12.9vw 80.4vh 0 1px #fff,32.3vw 89.3vh 0 1px #fff,54.5vw 12.6vh 0 1px #fff,0.5vw 24.8vh 0 1px #fff,86.8vw 15.0vh 0 1px #fff,47.9vw 37.2vh 0 1px #fff,34.5vw 80.2vh 0 1px #fff,21.4vw 71.8vh 0 1px #fff,66.7vw 93.5vh 0 1px #fff,52.0vw 92.0vh 0 1px #fff,44.1vw 57.3vh 0 1px #fff,62.1vw 84.0vh 0 1px #fff,89.8vw 11.5vh 0 1px #fff,13.7vw 53.4vh 0 1px #fff,81.2vw 53.4vh 0 1px #fff,30.0vw 96.2vh 0 1px #fff,29.8vw 8.7vh 0 1px #fff,5.2vw 3.0vh 0 1px #fff,72.7vw 10.7vh 0 1px #fff,71.6vw 86.6vh 0 1px #fff,100.0vw 80.9vh 0 1px #fff,42.4vw 62.2vh 0 1px #fff,83.3vw 71.6vh 0 1px #fff,29.0vw 76.2vh 0 1px #fff,10.9vw 30.8vh 0 1px #fff,99.6vw 47.1vh 0 1px #fff,26.8vw 78.5vh 0 1px #fff,45.0vw 0.4vh 0 1px #fff,2.9vw 25.9vh 0 1px #fff,33.2vw 93.7vh 0 1px #fff,24.7vw 85.0vh 0 1px #fff,85.4vw 41.6vh 0 1px #fff,99.3vw 76.2vh 0 1px #fff,48.4vw 26.1vh 0 1px #fff,46.1vw 90.2vh 0 1px #fff,53.7vw 19.4vh 0 1px #fff;animation-duration:160s;opacity:.5}.s2{box-shadow:37.6vw 47.6vh 0 1.5px #fff,19.1vw 57.3vh 0 1.5px #fff,3.4vw 82.1vh 0 1.5px #fff,17.9vw 10.3vh 0 1.5px #fff,58.9vw 30.7vh 0 1.5px #fff,88.5vw 49.7vh 0 1.5px #fff,52.1vw 83.5vh 0 1.5px #fff,21.4vw 74.5vh 0 1.5px #fff,64.9vw 42.8vh 0 1.5px #fff,95.9vw 2.2vh 0 1.5px #fff,86.2vw 14.3vh 0 1.5px #fff,84.0vw 15.4vh 0 1.5px #fff,5.4vw 50.1vh 0 1.5px #fff,92.6vw 25.7vh 0 1.5px #fff,48.6vw 60.8vh 0 1.5px #fff,24.4vw 53.0vh 0 1.5px #fff,1.0vw 44.9vh 0 1.5px #fff,76.0vw 34.0vh 0 1.5px #fff,22.0vw 5.1vh 0 1.5px #fff,70.1vw 42.7vh 0 1.5px #fff,91.4vw 74.1vh 0 1.5px #fff,10.0vw 91.4vh 0 1.5px #fff,93.2vw 81.7vh 0 1.5px #fff,83.1vw 68.1vh 0 1.5px #fff,72.1vw 66.7vh 0 1.5px #fff,59.1vw 25.7vh 0 1.5px #fff,13.4vw 72.6vh 0 1.5px #fff,59.7vw 5.6vh 0 1.5px #fff,64.2vw 61.0vh 0 1.5px #fff,51.2vw 77.5vh 0 1.5px #fff,87.6vw 38.1vh 0 1.5px #fff,81.5vw 49.9vh 0 1.5px #fff,57.2vw 41.4vh 0 1.5px #fff,93.3vw 44.4vh 0 1.5px #fff,95.2vw 33.8vh 0 1.5px #fff,67.2vw 91.3vh 0 1.5px #fff,68.4vw 37.5vh 0 1.5px #fff,7.8vw 47.8vh 0 1.5px #fff,41.4vw 81.4vh 0 1.5px #fff,78.4vw 98.6vh 0 1.5px #fff,44.8vw 41.1vh 0 1.5px #fff,56.4vw 75.0vh 0 1.5px #fff,8.0vw 21.5vh 0 1.5px #fff,14.6vw 32.5vh 0 1.5px #fff,30.0vw 96.8vh 0 1.5px #fff,20.8vw 93.3vh 0 1.5px #fff,29.5vw 20.4vh 0 1.5px #fff,97.4vw 8.9vh 0 1.5px #fff,11.3vw 12.9vh 0 1.5px #fff,6.7vw 38.7vh 0 1.5px #fff;animation-duration:100s;opacity:.75}.s3{box-shadow:21.2vw 15.9vh 0 2px #fff,1.6vw 69.8vh 0 2px #fff,4.9vw 23.1vh 0 2px #fff,56.5vw 88.4vh 0 2px #fff,65.9vw 70.9vh 0 2px #fff,70.1vw 79.7vh 0 2px #fff,85.3vw 15.5vh 0 2px #fff,5.4vw 62.1vh 0 2px #fff,51.9vw 52.1vh 0 2px #fff,78.2vw 17.4vh 0 2px #fff,70.6vw 42.6vh 0 2px #fff,42.2vw 24.5vh 0 2px #fff,28.2vw 57.9vh 0 2px #fff,55.4vw 90.7vh 0 2px #fff,28.0vw 71.6vh 0 2px #fff,9.7vw 65.2vh 0 2px #fff,16.1vw 85.8vh 0 2px #fff,96.5vw 25.4vh 0 2px #fff,80.8vw 22.0vh 0 2px #fff,30.5vw 10.3vh 0 2px #fff,44.2vw 10.4vh 0 2px #fff,70.4vw 57.6vh 0 2px #fff;animation-duration:60s;animation-name:up,tw;animation-duration:60s,7s;animation-timing-function:linear,ease-in-out}@keyframes up{to{transform:translateY(-100vh)}}@keyframes tw{0%,100%{opacity:1}50%{opacity:.5}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
