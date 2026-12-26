#!/bin/sh
# Gets libdave, Discord's library for the encryption of voice channels, and puts it into the folder `lib` of the project
# you are in. The package discord.voice of discord.blood loads it from there. Run it yourself: nothing else does.
#
#     sh install-libdave.sh
#     sh install-libdave.sh --system linux-x64    for another computer than this one, such as your server
#     sh install-libdave.sh --to /usr/local/lib   to another folder
#
# It downloads one release of https://github.com/discord/libdave, and goes on only if the file has the SHA-256 below.
set -eu

VERSION=1.3.0
MACOS_ARM64=111e46c61f2fa7ef23c7a2f7840330e59bcdb75e77728d2244536a031e601e02
MACOS_X64=041140b9fe4059e777d512219f796d00c8a3e38e98eb14cd49c9c5804b64367a
LINUX_ARM64=024bb556da335c884471256bcb30e4871e19b0a63aaaf9eec9898f83d8e5f81c
LINUX_X64=096e2b4cb64f4c9a5551b954ff717a89db7c5fe94e901860c339dd98d6f2c15d

stop() {
    echo "install-libdave: $1" >&2
    exit 1
}

system=
folder=lib
while [ $# -gt 0 ]; do
    [ $# -ge 2 ] || stop "$1 needs a value, such as --system linux-x64 or --to lib"
    case "$1" in
        --system) system=$2 ;;
        --to) folder=$2 ;;
        *) stop "there is no option $1, only --system and --to" ;;
    esac
    shift 2
done
if [ -z "$system" ]; then
    case "$(uname -sm)" in
        "Darwin arm64") system=macos-arm64 ;;
        "Darwin x86_64") system=macos-x64 ;;
        "Linux aarch64" | "Linux arm64") system=linux-arm64 ;;
        "Linux x86_64") system=linux-x64 ;;
        *) stop "libdave has no build for $(uname -sm)" ;;
    esac
fi
case "$system" in
    macos-arm64) name=macOS-ARM64 hash=$MACOS_ARM64 file=libdave.dylib ;;
    macos-x64) name=macOS-X64 hash=$MACOS_X64 file=libdave.dylib ;;
    linux-arm64) name=Linux-ARM64 hash=$LINUX_ARM64 file=libdave.so ;;
    linux-x64) name=Linux-X64 hash=$LINUX_X64 file=libdave.so ;;
    *) stop "there is no system $system: use macos-arm64, macos-x64, linux-arm64 or linux-x64" ;;
esac
for tool in curl unzip; do command -v "$tool" >/dev/null || stop "this needs $tool"; done

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
curl -fsSL -o "$work/libdave.zip" \
    "https://github.com/discord/libdave/releases/download/v$VERSION/cpp/libdave-$name-boringssl.zip" ||
    stop "can't download libdave $VERSION"
if command -v sha256sum >/dev/null; then
    found=$(sha256sum "$work/libdave.zip" | cut -d ' ' -f 1)
else
    found=$(shasum -a 256 "$work/libdave.zip" | cut -d ' ' -f 1)
fi
[ "$found" = "$hash" ] || stop "the download isn't the file it should be, so nothing was installed. Its SHA-256 is $found"
unzip -q "$work/libdave.zip" "lib/$file" 'licenses/*' -d "$work"

mkdir -p "$folder/libdave-licenses"
cp "$work"/licenses/* "$folder/libdave-licenses/"
# In one step, so that a running bot never sees half of it.
cp "$work/lib/$file" "$folder/$file.new"
chmod 755 "$folder/$file.new"
mv "$folder/$file.new" "$folder/$file"
echo "libdave $VERSION for $system is in $folder/$file. Its licenses are next to it, and go where it goes."
