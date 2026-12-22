import numpy as np
from vispy import app, scene

from ..engine.config import load_config
from ..engine.interaction import simulation_step
from ..engine.particles import ParticleState

# RGB Farbe
COLORS = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0]], dtype=np.float32)


def main() -> None:
    config = load_config()
    state = ParticleState(config)

    canvas = scene.SceneCanvas(title="Particle Life", size=(600, 600), show=True)
    view = canvas.central_widget.add_view()
    view.camera = scene.PanZoomCamera(aspect=1)
    view.camera.set_range(x=(0, config.world_size), y=(0, config.world_size))
    markers = scene.visuals.Markers(parent=view.scene)

    # Farbe für jede Partikle
    def draw() -> None:
        markers.set_data(
            state.position.copy(),
            face_color=COLORS[state.type % len(COLORS)],
            size=10,
        )

    # Wird vom VisPy-Timer bei jedem Tick aufgerufen. Der Timer übergibt immer ein Event-Objekt, daher ist der Parameter erforderlich, obwohl er nicht verwendet wird.
    def update(_event) -> None:
        simulation_step(state, config)
        draw()
        canvas.update()

    # FPS
    timer = app.Timer(interval=0.04, connect=update, start=True)
    app.run()
    timer.stop()


if __name__ == "__main__":
    main()
