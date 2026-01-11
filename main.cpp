#include <GL/glut.h>
#include "Camera.h"
#include "Rocket.h"
#include "Capsule.h"
#include "AsteroidField.h"
#include "AssetLoader.h"

// Global game objects
Camera camera;
Rocket rocket;
Capsule capsule;
AsteroidField asteroids;

enum GameState { ON_PAD, ASCENDING, STAGE1_DETACHED, STAGE2_DETACHED, CAPSULE_ACTIVATED, IN_SPACE, GAMEOVER };
GameState gameState = ON_PAD;

void resetAll() {
    gameState = ON_PAD;
    rocket.reset();
    capsule.reset();
    asteroids.reset();
    camera.reset();
}

void display() {
    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT);
    camera.applyView();

    // Draw background (Earth/space)
    if (gameState == ON_PAD || gameState == ASCENDING) {
        drawTexturedSphere(0, -40, 0, 32, "assets/earth.jpg");
    } else {
        drawSkybox("assets/space.jpg");
    }

    // Draw rocket & detached stages
    if (gameState < CAPSULE_ACTIVATED) rocket.draw();
    if (gameState >= CAPSULE_ACTIVATED) capsule.draw();
    if (gameState >= CAPSULE_ACTIVATED) asteroids.draw();

    glutSwapBuffers();
}

void idle() {
    float dt = 0.017f;
    rocket.update(dt, gameState);
    capsule.update(dt, gameState);
    asteroids.update(dt);

    // Asteroid collision detection
    if ((gameState == CAPSULE_ACTIVATED || gameState == IN_SPACE) && asteroids.checkCollision(capsule)) {
        gameState = GAMEOVER;
    }
    glutPostRedisplay();
}

void keyboard(unsigned char key, int, int) {
    switch (key) {
        case 27: exit(0);
        case 'r': resetAll(); break;
        case '1': if (gameState == ASCENDING) gameState = STAGE1_DETACHED, rocket.detachStage(1); break;
        case '2': if (gameState == STAGE1_DETACHED) gameState = STAGE2_DETACHED, rocket.detachStage(2); break;
        case '3': if (gameState == STAGE2_DETACHED) gameState = CAPSULE_ACTIVATED, rocket.detachStage(3), capsule.activate(); break;

        // Space flight controls:
        case 'w': if (gameState >= CAPSULE_ACTIVATED) capsule.thrust(); break;
        case 's': if (gameState >= CAPSULE_ACTIVATED) capsule.brake(); break;
        case 'a': if (gameState >= CAPSULE_ACTIVATED) capsule.yawLeft(); break;
        case 'd': if (gameState >= CAPSULE_ACTIVATED) capsule.yawRight(); break;
        case 'q': if (gameState >= CAPSULE_ACTIVATED) capsule.pitchUp(); break;
        case 'e': if (gameState >= CAPSULE_ACTIVATED) capsule.pitchDown(); break;

        default: camera.handleKey(key); break;
    }
}

void special(int key, int, int) {
    camera.handleSpecialKey(key);
}

void setupGLUT(int* argc, char** argv) {
    glutInit(argc, argv);
    glutInitDisplayMode(GLUT_DOUBLE|GLUT_RGB|GLUT_DEPTH);
    glutInitWindowSize(1280, 800);
    glutCreateWindow("Realistic Rocket Simulation Game");
    glEnable(GL_DEPTH_TEST);

    glutDisplayFunc(display);
    glutIdleFunc(idle);
    glutKeyboardFunc(keyboard);
    glutSpecialFunc(special);
}

int main(int argc, char** argv) {
    setupGLUT(&argc, argv);

    // Asset and model loading:
    AssetLoader::loadAllAssets();
    rocket.setModels(AssetLoader::rocketModel);
    capsule.setModel(AssetLoader::capsuleModel);
    asteroids.setModel(AssetLoader::asteroidModel);

    camera.reset();

    glutMainLoop();
    return 0;
}