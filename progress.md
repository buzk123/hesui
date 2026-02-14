Original prompt: $使用web game 做一个 万马奔腾的3d 贺岁网站

2026-02-13
- Initialized develop-web-game workflow for this request.
- Goal: build a 3D Lunar New Year site featuring a "thousands of horses galloping" scene.
- Requirements to satisfy from skill:
  - single canvas layout
  - expose `window.render_game_to_text`
  - expose deterministic `window.advanceTime(ms)`
  - try Playwright client test loop after meaningful implementation

TODO
- Replace current card page with new 3D horse-gallop scene and festive atmosphere.
- Add interactive controls (start burst, camera/fullscreen).
- Add deterministic simulation state for testing hooks.
- Run Playwright client if dependencies are present; log blockers if unavailable.

2026-02-13 Update #1
- Replaced `index.html` with a new Three.js 3D festive scene themed "万马奔腾".
- Implemented:
  - Single-canvas scene with horse herd animation and festive environment (banner, lanterns, dust, fireworks).
  - UI interactions: `开场奔腾`, `加速冲锋`.
  - Fullscreen toggle with `f` key.
  - Deterministic sim hook: `window.advanceTime(ms)`.
  - State output hook: `window.render_game_to_text`.
- Next:
  - Run Playwright client loop against localhost to validate interactions and check for runtime errors.

2026-02-13 Update #2 (Validation)
- Installed local runtime/test dependencies:
  - workspace: `playwright` (for local debugging)
  - skill dir: `playwright` (required because the client script resolves modules from its own location)
- Added `dev-server.js` and served `http://127.0.0.1:5173`.
- Ran skill client:
  - `web_game_playwright_client.js` with `--click-selector '#start-btn'` and action payloads.
  - Captured screenshots and state files under:
    - `output/web-game-horses`
    - `output/web-game-horses-fix`
- Validation outcomes:
  - No runtime console/page errors emitted by the client loop.
  - `render_game_to_text` produced valid JSON state snapshots.
  - Visual bug fixed after first pass: black background wedges at scene edges (resolved by adding sky dome).

Remaining notes
- The script warning about `MODULE_TYPELESS_PACKAGE_JSON` is non-blocking and does not affect behavior.
- Heading is intentionally split across two lines for stylized calligraphy layout.

TODO (optional polish)
- Add optional mobile touch drag inertia for camera movement.
- Add audio toggle (drum/hoofbeat loop) if the user wants sound.

2026-02-13 Update #3 (Direction change request)
- Updated horse movement from depth-forward to horizontal:
  - Horses now run from left to right (x increases over time).
  - Respawn now happens off-screen left and re-enters to the right.
  - Lane distribution now uses z-depth rows for side-scrolling look.
- Re-ran Playwright capture (`output/web-game-lr`) and verified:
  - state snapshots show sampled horses' `x` positions increasing between frames.
  - no runtime errors were logged.

2026-02-13 Update #4 (Model switch + red flags)
- Added UI control: `切换马型` button to cycle horse models live.
- Implemented 3 horse model variants:
  - `经典方马`
  - `轻骑修长`
  - `战骑重甲`
- Implemented red flags:
  - A subset of horses now carry animated red flags with cloth flutter motion.
  - Flags are rebuilt when switching horse model.
- Updated state output:
  - `horse_model`
  - `flag_horse_count`
- Validation:
  - Ran Playwright loop with model-switch click choreography.
  - Output: `output/web-game-model-flag`
  - No runtime errors logged; screenshots confirm model changes and visible red flags.

2026-02-13 Update #5 (User reference horse style)
- Adjusted default horse model to match user-provided reference direction:
  - Model 0 renamed to `写实棕马` and set as default button label.
  - Chestnut body palette + black mane/tail palette.
  - More organic geometry for body/neck/head/muzzle (capsule-based instead of pure boxes).
  - Slimmer cylindrical legs and adjusted hoof placement for a lighter stride silhouette.
- Preserved existing model switching and red-flag behavior.
- Validation:
  - Ran Playwright capture to `output/web-game-realhorse`.
  - No runtime errors logged; screenshots show updated chestnut/black horse style.

2026-02-13 Update #6 (Further realism upgrade)
- Upgraded model-0 (`照片写实马`) from procedural geometry to a real GLB horse asset:
  - Source: `https://threejs.org/examples/models/gltf/Horse.glb`
  - Added `GLTFLoader` + `SkeletonUtils` and import map for `three/addons`.
  - Added async preload + fallback behavior:
    - if GLB loads: use animated skinned horse instances.
    - if GLB fails: fallback to previous local realistic procedural horse.
- Tuned for visual quality/performance:
  - model-0 herd size reduced to `24` (clearer horses, better fps).
  - model-0 lane/depth/scale adjusted so horses appear larger and closer.
  - retained red-flag carriers and gallop motion.
- Validation:
  - Playwright run: `output/web-game-photoreal5`
  - No runtime errors.
  - Screenshots confirm larger GLB horse silhouettes and improved realism.

2026-02-13 Update #7 (Grass baseline like reference + Mario tone)
- Grass baseline direction updated toward bright vivid lawn:
  - Ground material tuned to green-forward color response.
  - Added hemisphere fill light to reduce yellow/red cast on grass.
  - Reworked fallback procedural ground texture to bright grass style.
  - Photoreal ground load retained, with normal map and green tint tuning.
- Added and validated foreground hero horse remains visible while herd runs.
- Validation:
  - Playwright run: `output/web-game-grass-mario`
  - No runtime errors.
  - State confirms `hero_horse_visible: true`.

2026-02-13 Update #8 (Personalized New Year elements)
- Added personal customization panel directly on the page:
  - name input
  - greeting copy input
  - upload personal photo
  - reset defaults
  - show/hide greeting QR badge
- Added animated personal 3D elements in-scene:
  - floating portrait card with decorative frame
  - personalized name plate
  - greeting plate
  - pseudo-QR plate generated from name + greeting
  - subtle motion animation (float/sway/halo pulse)
- Added live binding between panel controls and 3D scene updates.
- Added image upload pipeline (crop-to-cover into texture) and fallback portrait card when no photo is uploaded.
- Added state outputs:
  - `personal_name`
  - `personal_has_photo`
- Validation:
  - Playwright run: `output/web-game-personal`
  - no runtime errors.
  - screenshots confirm personal panel + dynamic personal card in scene.

2026-02-13 Update #9 (Video export)
- Added in-page video export button: `导出视频（12秒）`.
- Implemented canvas recording pipeline with `canvas.captureStream(60)` + `MediaRecorder`:
  - click once to start recording
  - click again to stop and export immediately
  - auto-stop at 12 seconds and trigger download
- Added compatibility handling:
  - MIME type probing (`vp9/vp8/webm`) with fallback
  - graceful tip message when browser does not support recording
  - cleanup for recorder timer and media tracks to avoid leaks
- Export format:
  - downloads a timestamped `.webm` file locally

2026-02-13 Update #10 (Portrait animation)
- Upgraded personal photo card from static image to animated portrait mode.
- After photo upload, the portrait now animates in-scene with:
  - subtle breathing scale/pitch/yaw movement on the portrait plane
  - cinematic pan/zoom motion (Ken Burns style) via animated canvas texture
  - gentle highlight sweep + vignette polish for a lively photo-card feel
- Reset/default path remains unchanged and falls back to the original generated placeholder portrait.

2026-02-13 Update #11 (Voice-driven talking/singing portrait)
- Added voice controls in personal panel:
  - `上传拜年语音`
  - `播放口播 / 暂停口播`
- Implemented audio pipeline with `AudioContext + AnalyserNode`:
  - upload local audio file
  - playback state reflected in UI button state
  - real-time amplitude tracking drives lip-sync intensity
- Upgraded animated portrait renderer with mouth region deformation:
  - dynamic mouth open/close based on live voice energy
  - subtle singing pulse blended with voice RMS
  - additional head micro-motion while speaking
- Reset profile now also clears loaded voice track.
- Added state outputs:
  - `personal_has_voice`
  - `personal_voice_playing`

2026-02-13 Update #12 (Auto TTS + one-click voice+record flow)
- Added one-click button: `文案口播+自动录制`.
- Implemented two-path auto workflow:
  - preferred: if user already uploaded voice, auto-play uploaded audio and auto-record, then auto-stop/export on voice end
  - fallback: if no uploaded audio, auto-generate speech from greeting text using browser `speechSynthesis`, auto-play and auto-record, then auto-stop/export on TTS end
- Recording pipeline upgrade:
  - when uploaded audio exists, recording now mixes canvas video track + audio track (via `MediaStreamDestination`)
  - exported file remains `.webm`
- Added voice source state output:
  - `personal_voice_source` (`upload` / `tts` / `none`)

2026-02-13 Update #13 (Lip-sync alignment tuning)
- Fixed common mismatch issue where mouth animation area did not align with the real mouth in user photos.
- Added in-panel mouth tuning controls:
  - horizontal X
  - vertical Y
  - mouth width
  - mouth height
  - debug guide toggle (`显示嘴型框`)
- Tuning is now live:
  - sliders update the mouth deformation area immediately
  - uploaded portrait renderer reads these values per-frame
- Updated defaults to a better initial mouth position (`Y=71%`) for frontal portraits.

2026-02-13 Update #14 (Click-to-place mouth center)
- Added one-click assisted alignment: `点图定位嘴巴中心`.
- New workflow:
  - click the button to enter pick mode
  - click directly on the portrait mouth in the 3D scene
  - mouth center (`X/Y`) auto-updates and sliders sync immediately
- Added visual pick-mode state:
  - button active style + instruction text
  - canvas cursor switches to crosshair while picking
- Added robust fallback for pick failure:
  - if exact 3D mouth hit-test misses, the click position is still used for coarse mouth placement
  - user can then fine-tune with sliders
- Added state output flag:
  - `mouth_tune.pick_mode`

2026-02-13 Update #15 (Fix: click not responding in pick mode)
- Root cause: bottom UI panel could intercept pointer events and block clicks from reaching the 3D canvas.
- Fix:
  - added `#actions-panel` id and, during mouth pick mode, set panel `pointer-events: none`
  - restored panel interactivity after pick completes/cancels
  - added `Esc` shortcut to exit pick mode quickly

2026-02-13 Update #16 (Draw-mouth mode)
- Added direct draw workflow for mouth alignment:
  - new button: `画嘴巴区域`
  - press and drag on canvas to draw a mouth rectangle
  - release to apply mouth center + width + height automatically
- Added visual drag box overlay during drawing.
- Integrated mode switching with existing pick mode:
  - pick and draw are mutually exclusive
  - both support `Esc` cancel
- Added state output:
  - `mouth_tune.draw_mode`

2026-02-13 Update #17 (MP4 export preference)
- Upgraded recorder format selection logic:
  - prefer MP4 (`video/mp4`) when browser supports MediaRecorder MP4
  - auto-fallback to WebM when MP4 is not supported
- Export filename extension now follows actual output format (`.mp4` or `.webm`).
- Updated in-page tip text to clearly indicate recording/export format.

2026-02-13 Update #18 (Fix: exported file cannot play)
- Fixed a compatibility issue where exported suffix/format could mismatch real recorder output.
- Improvements:
  - final file extension is now resolved from actual blob MIME type
  - uncertain MIME now falls back to safer WebM label/extension
  - when mixed audio track is present, recorder prefers WebM for broader playback compatibility
- Validation:
  - no-voice export -> `.mp4` in current test browser
  - with uploaded voice export -> `.webm` (stable path), playable
