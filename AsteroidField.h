class AsteroidField {
public:
    void spawnAsteroids(int n);
    void draw();
    void update(float dt); // move asteroids
    bool checkCollision(const Capsule& capsule);
};