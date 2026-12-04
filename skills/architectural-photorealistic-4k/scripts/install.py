"""Clone upstream repositories locally. Run in an isolated environment after reviewing upstream code."""
import subprocess, pathlib, sys
root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else pathlib.Path("archviz-runtime").resolve()
def clone(repo, dest):
    if dest.exists():
        raise SystemExit(f"Destination exists: {dest}; use a fresh runtime directory.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git","clone","https://github.com/"+repo+".git",str(dest)],check=True)
    subprocess.run(["git","-C",str(dest),"rev-parse","HEAD"],check=True)
engine=root/"ComfyUI"
clone("Comfy-Org/ComfyUI",engine)
for repo,name in [("shiimizu/ComfyUI-TiledDiffusion","ComfyUI-TiledDiffusion"),("Fannovel16/comfyui_controlnet_aux","comfyui_controlnet_aux"),("Comfy-Org/ComfyUI-Manager","comfyui-manager")]:
    clone(repo,engine/"custom_nodes"/name)
clone("lllyasviel/ControlNet",root/"references"/"ControlNet")
print("Cloning complete. Review code, install compatible PyTorch and requirements in isolated venv, add licensed model weights, then validate workflow.")
