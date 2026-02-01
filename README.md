# Modern Snake Game 🐍

Una versión moderna y pulida del clásico juego de la serpiente (Snake), desarrollada en Python utilizando la librería `pygame`. Este proyecto ofrece una experiencia de juego fluida con múltiples modos de juego y una interfaz visual atractiva.

![Snake Game Screenshot](https://via.placeholder.com/600x400?text=Snake+Game+Preview)
*(Nota: Puedes reemplazar este enlace con una captura de pantalla real de tu juego)*

## 📋 Características

*   **3 Modos de Juego Únicos**:
    *   **1. Clásico (Classic)**: La serpiente atraviesa las paredes y aparece por el lado opuesto (Wraparound).
    *   **2. Caja (Box)**: Las paredes son sólidos; si chocas contra ellas, pierdes (Walls Kill).
    *   **3. Arcade**: Similar al modo clásico, pero la velocidad del juego aumenta progresivamente a medida que comes.
*   **Interfaz Gráfica Mejorada**: Diseño con tema oscuro, cuadrícula visible y detalles visuales como los ojos de la serpiente.
*   **Sistema de Puntuación**: Visualización en tiempo real del puntaje y pantalla de "Game Over" con estadísticas finales.
*   **Navegación Fluida**: Menú principal interactivo y opciones rápidas tras terminar la partida.

## 🎮 Controles

| Acción | Tecla | Contexto |
| :--- | :---: | :--- |
| **Mover** | `⬆️` `⬇️` `⬅️` `➡️` | Durante el juego |
| **Iniciar Juego** | `Espacio` | Menú Principal |
| **Modo Clásico** | `1` | Menú Principal |
| **Modo Caja** | `2` | Menú Principal |
| **Modo Arcade** | `3` | Menú Principal |
| **Reiniciar** | `R` | Game Over |
| **Volver al Menú** | `M` | Game Over |
| **Salir** | `Q` | Game Over |

## 🛠️ Requisitos e Instalación

Para ejecutar este juego necesitas tener instalado **Python 3.x** y la librería **pygame**.

1.  **Clonar o descargar** este repositorio.
2.  **Instalar las dependencias**:
    Abre tu terminal o línea de comandos y ejecuta:
    ```bash
    pip install pygame
    ```

## 🚀 Cómo Jugar

Ejecuta el archivo principal `snake_game.py` desde tu terminal:

```bash
python snake_game.py
```

1.  Selecciona tu modo de juego favorito con las teclas `1`, `2` o `3`.
2.  Presiona `ESPACIO` para comenzar.
3.  ¡Come la comida roja para crecer y evita chocar contra tu propio cuerpo (o las paredes en modo Caja)!

## 📂 Estructura del Código

*   `snake_game.py`: Contiene toda la lógica del juego, incluyendo las clases `Snake`, `Food` y `Game`.

---
¡Diviértete jugando! 🎮
