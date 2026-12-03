#!/usr/bin/env python3
# build_and_run.py
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD_DIR = ROOT / "build"

# 执行程序名
EXE_NAME = "lvgl_cpp_simulator" + (".exe" if os.name == "nt" else "")

def run(cmd, cwd=None):
    print(f"\n>>> {' '.join(map(str, cmd))}   (cwd={cwd or ROOT})", flush=True)
    ret = subprocess.run(cmd, cwd=cwd)
    if ret.returncode != 0:
        sys.exit(ret.returncode)


def main():
    parser = argparse.ArgumentParser(description="Build and run lvgl_cpp_simulator")
    parser.add_argument("--clean", action="store_true", help="删除 build 目录后重新构建")
    parser.add_argument("--build-only", action="store_true", help="只构建，不运行")
    parser.add_argument("--run-only", action="store_true", help="只运行，不构建")
    parser.add_argument("-j", "--jobs", type=int, default=os.cpu_count() or 4,
                        help="并行编译任务数")
    args = parser.parse_args()

    if args.clean and BUILD_DIR.exists():
        print(f"删除 {BUILD_DIR}")
        shutil.rmtree(BUILD_DIR)

    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    if not args.run_only:
        run(["cmake", ".."], cwd=BUILD_DIR)
        run(["cmake", "--build", ".", "--", f"-j{args.jobs}"], cwd=BUILD_DIR)

    if not args.build_only:
        exe = BUILD_DIR / EXE_NAME
        if not exe.exists():
            sys.exit(f"未找到可执行文件: {exe}")
        run([str(exe)], cwd=BUILD_DIR)


if __name__ == "__main__":
    main()