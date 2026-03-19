# Minecraft Clone

## Overview
This project is a simple Minecraft clone developed in Java using the Lightweight Java Game Library (LWJGL). It serves as a basic framework for creating a 3D block-based game.

## Project Structure
```
minecraft-clone
├── src
│   ├── App.java               # Main entry point of the application
│   ├── graphics
│   │   └── Renderer.java      # Responsible for rendering graphics
│   ├── input
│   │   └── InputHandler.java   # Handles user input
│   ├── world
│   │   ├── Block.java         # Represents a block in the game world
│   │   └── World.java         # Represents the game world
├── lib
│   └── lwjgl.jar              # LWJGL dependency
├── .gitignore                 # Specifies files to ignore in version control
├── build.gradle               # Gradle build configuration
└── README.md                  # Project documentation
```

## Setup Instructions
1. Ensure you have Java Development Kit (JDK) installed on your machine.
2. Clone the repository:
   ```
   git clone <repository-url>
   ```
3. Navigate to the project directory:
   ```
   cd minecraft-clone
   ```
4. Open the project in your preferred IDE.
5. Build the project using Gradle:
   ```
   ./gradlew build
   ```
6. Run the application:
   ```
   ./gradlew run
   ```

## Features
- Basic window creation using GLFW.
- Simple rendering of a triangle as a placeholder for blocks.
- Input handling for future user interactions.

## Usage
- The application currently displays a window with a colored triangle.
- Future updates will include block placement, world generation, and more complex interactions.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.