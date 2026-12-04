---
name: architectural-photorealistic-4k
description: Render architectural source images photorealistically at exact original pixel dimensions using ComfyUI and tiled ControlNet img2img. Use for render and image enhancement requests.
---
# Mandatory workflow
1. Inspect original file dimensions and EXIF orientation. Confirm conflicting dimensions with user. Preserve exact displayed width and height, not a preview. 3840x2160 only for a source of that size or explicit request.
2. Check installed ComfyUI, GPU, model licenses, compatible checkpoint and ControlNet weights. Never claim execution without a successful render.
3. Preserve camera, massing, openings, roads, text, materials and landscape geometry. Ask about ambiguous regions. Use source edge and optional depth maps and protected masks.
4. Use source-resolution img2img with Tiled Diffusion and tiled VAE. Start SDXL tests at denoise 0.20–0.35, 30 steps, Canny strength 0.9, tiles 1024 pixels and overlap 128–256 pixels. These are experimental, not guarantees. Check actual node schemas and model compatibility. Pad only for model alignment and remove only added padding.
5. Inspect representative region before full rendering. Composite protected source regions where necessary. Reject seams, pixel bursts, blur and geometry drift; restart from original. Never upscale defective outputs.
6. Verify exact dimensions with scripts/verify.py and inspect at 100% and 200%. Deliver lossless PNG; disclose native versus resampled output and limitations. Do not claim physical ray tracing from diffusion.
7. See references/repositories.md and scripts/install.py. A validated local workflow and model weights are prerequisites; this file does not install an app skill or execute a render.
