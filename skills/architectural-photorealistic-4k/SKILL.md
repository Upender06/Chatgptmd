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
