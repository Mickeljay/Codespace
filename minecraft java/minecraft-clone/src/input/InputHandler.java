// filepath: /minecraft-clone/minecraft-clone/src/input/InputHandler.java
package input;

import org.lwjgl.glfw.GLFW;
import org.lwjgl.glfw.GLFWKeyCallback;

public class InputHandler {
    private boolean[] keys = new boolean[65536]; // Array to track key states

    public InputHandler() {
        // Set up key callback
        GLFW.glfwSetKeyCallback(GLFW.glfwGetCurrentContext(), new GLFWKeyCallback() {
            @Override
            public void invoke(long window, int key, int scancode, int action, int mods) {
                if (key >= 0 && key < keys.length) {
                    keys[key] = action != GLFW.GLFW_RELEASE; // Update key state
                }
            }
        });
    }

    public boolean isKeyPressed(int keyCode) {
        return keys[keyCode]; // Check if a specific key is pressed
    }

    public void update() {
        // Update input states if needed (e.g., reset states)
    }
}