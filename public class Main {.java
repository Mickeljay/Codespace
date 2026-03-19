public class Main {
    public static void main(String[] args) {
        Game game = new Game();
        game.start();
    }
}

class Game {
    private boolean running = false;

    public void start() {
        running = true;
        run();
    }

    private void run() {
        while (running) {
            update();
            render();
            try {
                Thread.sleep(16); // Simulate ~60 FPS
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
    }

    private void update() {
        // Update game logic here
        System.out.println("Updating game...");
    }

    private void render() {
        // Render game here
        System.out.println("Rendering game...");
    }

    public void stop() {
        running = false;
    }
}
