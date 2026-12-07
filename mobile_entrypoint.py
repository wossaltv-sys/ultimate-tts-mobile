
import os
from launch import create_gradio_interface, suppress_specific_warnings


def main():
    username = os.environ.get("APP_USERNAME", "").strip()
    password = os.environ.get("APP_PASSWORD", "")

    if not username or not password:
        raise RuntimeError(
            "Set APP_USERNAME and APP_PASSWORD first."
        )

    port = int(os.environ.get("PORT", "7860"))

    if not 1 <= port <= 65535:
        raise RuntimeError("Invalid PORT")

    print("Starting Ultimate TTS Studio...")

    with suppress_specific_warnings():
        demo = create_gradio_interface()
        demo.launch(
            server_name="0.0.0.0",
            server_port=port,
            share=False,
            show_error=True,
            auth=(username, password),
            analytics_enabled=False,
        )


if __name__ == "__main__":
    main()
