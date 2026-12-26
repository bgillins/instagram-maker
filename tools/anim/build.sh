#!/bin/bash
# Needs: g++, EGL, OpenGL, cairo, freetype, glm, nlohmann-json (apt: libegl1-mesa-dev libglm-dev libcairo2-dev nlohmann-json3-dev)
cd "$(dirname "$0")" && mkdir -p bin && g++ -O2 -std=c++17 main.cpp -o bin/anim $(pkg-config --cflags --libs cairo freetype2) -lEGL -lOpenGL -lpthread
