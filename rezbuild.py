# rezbuild.py
# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (excluding build.rxt): {build_path}")
        for item in os.listdir(build_path):
            p = os.path.join(build_path, item)
            if os.path.isfile(p) and p.endswith(".rxt"):
                continue
            if os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path, ignore_errors=True)

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", f"libjpeg-turbo-{version}")
    if not os.path.exists(src):
        print("🔁 Source missing. Running get_source.sh…")
        run_cmd(f"bash {os.path.join(source_path, 'get_source.sh')}", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")

def copy_package_py(source_path, install_path):
    pkg = os.path.join(source_path, "package.py")
    if os.path.exists(pkg):
        dst = os.path.join(install_path, "package.py")
        print(f"📄 Copying package.py → {dst}")
        shutil.copy(pkg, dst)

def copy_license(src_dir, install_path):
    for fname in ("COPYING", "LICENSE", "LICENSE.md"):
        lic = os.path.join(src_dir, fname)
        if os.path.exists(lic):
            dst = os.path.join(install_path, "LICENSE")
            print(f"📄 Copying {fname} → {dst}")
            shutil.copy(lic, dst)
            break

def build(source_path, build_path, install_path, targets):
    version   = os.environ.get("REZ_BUILD_PROJECT_VERSION", "3.0.2")
    src_dir   = os.path.join(source_path, "source", f"libjpeg-turbo-{version}")
    build_dir = build_path

    if "install" in targets:
        install_path = f"/core/Linux/APPZ/packages/libjpeg/{version}"
        clean_install_dir(install_path)

    clean_build_dir(build_dir)
    ensure_source(version, source_path)
    os.makedirs(build_dir, exist_ok=True)

    # Configure & Make
    cmake_flags = (
        f"-DCMAKE_INSTALL_PREFIX={install_path}"
        " -DCMAKE_POSITION_INDEPENDENT_CODE=ON"
    )
    run_cmd(f"cmake {cmake_flags} {src_dir}", cwd=build_dir)
    run_cmd("make -j$(nproc)", cwd=build_dir)

    if "install" in targets:
        run_cmd("make install", cwd=build_dir)

        # Smoke-test: libjpeg가 pkg-config에 등록됐는지 확인
        run_cmd("pkg-config --exists libjpeg")

        # 라이선스 복사
        copy_license(src_dir, install_path)

        # package.py 복사
        copy_package_py(source_path, install_path)

    print(f"✅ libjpeg {version} build & install completed.")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )
