#pragma once
#include <assimp/Importer.hpp>
#include <assimp/scene.h>
#include <assimp/postprocess.h>
#include <vector>
struct Model { ... }; // mesh data

namespace AssetLoader {
    extern Model rocketModel, capsuleModel, asteroidModel;
    void loadAllAssets();
    Model loadModel(const char* path);
}