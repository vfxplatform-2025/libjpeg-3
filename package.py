# package.py
# -*- coding: utf-8 -*-
name        = "libjpeg"
version     = "3.0.2"
authors     = ["libjpeg-turbo Project"]
description = "Fast JPEG image codec based on libjpeg"

build_requires = [
    "gcc-11.5.0",
    "cmake-3.26.5",
    #"nasm-2.15.05"        # Assembler for optimized SIMD builds
]

requires = []

build_command = 'python {root}/rezbuild.py {install}'

def commands():
    # 바이너리 검색 경로
    env.PATH.prepend("{root}/bin")
    # 런타임 라이브러리 로딩
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    # pkg-config 검색 경로
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")

