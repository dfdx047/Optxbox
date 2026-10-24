#!/usr/bin/env bash
# SDK unico dos ports: prepara um ReXGlue SDK na pasta pedida (base de versions.env) e aplica a serie de
# patches de sdk/patches/ por ordem. Idempotente: os patches ja aplicados sao saltados (lista em
# <pasta>/.optxbox-sdk-patches), e com a base noutro commit para sem apagar nada.
#
# Uso:
#   bash <optxbox>/sdk/setup.sh <pasta-do-sdk>          # ex.: external/rexglue-sdk de um port
#   bash <optxbox>/sdk/setup.sh <pasta-do-sdk> --no-submodules   # so o codigo (analise, testes)
#
# Regra: nunca alterar um patch publicado. Uma correcao e sempre o patch seguinte (NNNN+1), aqui no
# Optxbox, e vale para todos os ports.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=versions.env
source "$HERE/versions.env"
SDK="${1:?uso: setup.sh <pasta-do-sdk> [--no-submodules]}"
WITH_SUBMODULES=1
[ "${2:-}" = "--no-submodules" ] && WITH_SUBMODULES=0

# Submodulos que os builds usam (moltenvk, tracy e catch2 ficam de fora: macOS, profiler e testes).
SUBMODULES=(
  libmspack glslang FFmpeg tomlplusplus simde xxHash spdlog fmt utfcpp
  vulkan-headers vulkan-memory-allocator imgui spirv-tools spirv-headers cli11
  o1heap sdl3 inja vulkan-loader
)

if [ ! -d "$SDK/.git" ]; then
  echo "== clonar o SDK ($SDK_REPO)"
  git clone --filter=blob:none "$SDK_REPO" "$SDK"
fi

STAMP="$SDK/.optxbox-sdk-patches"
# Ports antigos marcavam os patches noutro ficheiro: aproveitar a lista.
for OLD in "$SDK/.swordman-patches"; do
  if [ -f "$OLD" ] && [ ! -f "$STAMP" ]; then cp "$OLD" "$STAMP"; fi
done

HEAD="$(git -C "$SDK" rev-parse HEAD)"
if [ "$HEAD" != "$SDK_COMMIT" ]; then
  if [ -s "$STAMP" ] || [ -n "$(git -C "$SDK" status --porcelain --untracked-files=no)" ]; then
    echo "ERRO: $SDK esta em $HEAD (esperado $SDK_COMMIT) e tem alteracoes." >&2
    echo "  Para recomecar do zero: apague a pasta e corra de novo." >&2
    exit 1
  fi
  echo "== checkout $SDK_COMMIT"
  git -C "$SDK" fetch -q origin
  git -C "$SDK" checkout -q "$SDK_COMMIT"
fi

if [ "$WITH_SUBMODULES" = 1 ]; then
  echo "== submodulos"
  for S in "${SUBMODULES[@]}"; do
    git -C "$SDK" submodule update --init --recursive --filter=blob:none "thirdparty/$S" > /dev/null
  done
fi

echo "== patches ($HERE/patches)"
touch "$STAMP"
cd "$SDK"
APPLIED_NOW=0
for PATCH in "$HERE"/patches/[0-9][0-9][0-9][0-9]-*.patch; do
  NAME="$(basename "$PATCH")"
  if grep -qxF "$NAME" "$STAMP"; then
    continue
  fi
  if patch -p1 --dry-run --reverse --force --silent < "$PATCH" > /dev/null 2>&1; then
    echo "$NAME" >> "$STAMP"
    continue
  fi
  if ! patch -p1 --dry-run --forward --silent < "$PATCH" > /dev/null 2>&1; then
    echo "ERRO: $NAME nao aplica de forma limpa:" >&2
    patch -p1 --dry-run --forward < "$PATCH" >&2 || true
    exit 1
  fi
  patch -p1 --forward --silent < "$PATCH"
  echo "$NAME" >> "$STAMP"
  echo "aplicado: $NAME"
  APPLIED_NOW=$((APPLIED_NOW + 1))
done
echo "== SDK pronto em $SDK ($(wc -l < "$STAMP") patches, $APPLIED_NOW novos)"
