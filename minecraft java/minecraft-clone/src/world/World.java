// filepath: /minecraft-clone/minecraft-clone/src/world/World.java
package world;

import java.util.ArrayList;
import java.util.List;

public class World {
    private List<Block> blocks;

    public World() {
        blocks = new ArrayList<>();
        generateWorld();
    }

    private void generateWorld() {
        // Placeholder for world generation logic
        for (int x = 0; x < 10; x++) {
            for (int y = 0; y < 10; y++) {
                blocks.add(new Block(x, y, "grass")); // Example block type
            }
        }
    }

    public List<Block> getBlocks() {
        return blocks;
    }

    public void update() {
        // Placeholder for world update logic
    }
}