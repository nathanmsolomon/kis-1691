#!/bin/sh
# Zips for a GitHub Release, from the assembled release folder (make_release.sh):
#   Kis1691-<v>-OpenType.zip   fonts/*.otf + INSTALL.txt, OFL.txt, README.md
#   Kis1691-<v>-TrueType.zip   fonts/ttf/*.ttf + the same texts
# Usage: sh scripts/make_release_assets.sh <version>   -> ../kis-1691-dist/
set -e
cd "$(dirname "$0")/.."
V=${1:?version}
R=../kis-1691-release
D=../kis-1691-dist
rm -rf $D; mkdir -p $D
${PYTHON:-python} -I -X utf8 - "$R" "$D" "$V" <<'EOF'
import sys, os, glob, zipfile
R, D, V = sys.argv[1:4]
texts = ["release/INSTALL.txt", f"{R}/OFL.txt", f"{R}/README.md"]
def z(name, files, root):
    with zipfile.ZipFile(os.path.join(D, name), "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files + texts:
            zf.write(f, os.path.join(root, os.path.basename(f)))
    print(name, len(files), "fonts")
z(f"Kis1691-{V}-OpenType.zip", sorted(glob.glob(f"{R}/fonts/*.otf")), f"Kis1691-{V}-OpenType")
z(f"Kis1691-{V}-TrueType.zip", sorted(glob.glob(f"{R}/fonts/ttf/*.ttf")), f"Kis1691-{V}-TrueType")
EOF
ls -l $D
