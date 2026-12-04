---
name: architectural-photorealistic-4k
description: ChatGPT-native architectural image enhancement with exact source dimensions and strict quality gates.
---
# Native execution
1. Inspect actual source dimensions and orientation. Preserve original aspect ratio and pixel dimensions; ask if unavailable or conflicting.
2. Use native image editing for photorealistic material, lighting and landscape enhancement. Preserve camera, geometry, text, roads and design. Ask about ambiguous elements.
3. Verify generated dimensions when output bytes are accessible. If aspect ratio matches and visual quality passes, use aspect-preserving resampling to exact source dimensions when needed; disclose native and final dimensions. Never crop, stretch or upscale defective results. If ratio differs, retry from source or ask approval for alternatives.
4. Inspect at 100% and 200% when accessible; reject geometry drift, blur, seams and pixel bursts. Never claim native 4K generation or exact geometry without verification.
5. For exact pixel-preserving adjustments, use available Python/Pillow tools for tonal, color and local contrast corrections on original canvas. This is non-generative enhancement, not a substitute for photorealistic synthesis without user approval.
6. Deliver verified lossless PNG when accessible and permitted. If native output cannot meet quality or resolution requirements, report blocker rather than claim success.
7. No external GPU, Colab, ComfyUI installation or model downloads are mandatory. Upstream references and setup scripts are optional archival material, not execution dependencies. No paid service without approval.
8. Canonical reference: https://github.com/Upender06/Chatgptmd/tree/main/skills/architectural-photorealistic-4k . Retrieve when available. Repository storage does not register an executable account-wide skill.

## Mandatory acceptance gates — full-frame aerial renders
- Before generation record original W,H and reduced aspect ratio. For the botanical masterplan the confirmed source is 3840x2160, 16:9; verify against actual source. Request matching framing. If native tool cannot support ratio, report limitation; do not silently crop, stretch or pad.
- Treat the ENTIRE visible frame as the rendering subject, not only the project boundary. Enhance existing surrounding neighbourhood buildings, rooftops, streets, sidewalks, metro infrastructure, vegetation and terrain with plausible photographic materials, scale, shadows and atmospheric depth. Preserve their locations, footprints, heights and road alignments. Do not invent actual geographic details; use supplied site references when available.
- Match exposure, lighting, texture fidelity and perspective across project and surroundings. Reject any residual schematic or clay-model neighbourhood, repeated textures, blurred buildings, or visible compositing seams.
- If full-frame generation fails, consider separately edited overlapping regions from the original source only when accessible tools support registered compositing and reliable alignment. Do not claim tiled generation is supported without testing. Reject mismatched regions rather than forcing alignment.
- Final acceptance requires actual output dimension verification, no crop/stretch, source landmark alignment and visual review of both site and surrounding neighbourhood at 100% and 200%. If any gate fails or cannot be verified, label result unverified or failed, never final 4K. Do not use resampling to disguise missing detail.
