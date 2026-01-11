class Rocket {
public:
    void draw();              // Draws rocket constructed from loaded models, or defaults primitives
    void animate(float dt);   // Handles detachment animation based on user input/timers
    void controlStage();      // Detaches stage and transfers control to next component
    // ... Load models, textures ...
};