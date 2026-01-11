#include "AssetLoader.h"
// ... Fill with mesh extraction/conversion to VAO/VBO or simple arrays
void AssetLoader::loadAllAssets() {
    rocketModel   = loadModel("assets/rocket.obj");
    capsuleModel  = loadModel("assets/capsule.obj");
    asteroidModel = loadModel("assets/asteroid.obj");
}