import os

from discord_webhook import send_to_discord
from modules.shared import cmd_opts


is_colab = "COLAB_RELEASE_TAG" in os.environ or "COLAB_BACKEND_VERSION" in os.environ

if is_colab and cmd_opts.googleusercontent:
    print("googleusercontent detected, trying to connect...")

    if not getattr(cmd_opts, "no_gradio_queue", True):
        msg = " * If without `--no-gradio-queue` option, it will not work on google colab."
        print(msg)

    from google.colab.output import eval_js

    port = cmd_opts.port if cmd_opts.port else 7860
    js = "google.colab.kernel.proxyPort(" + str(port) + ", {'cache': false})"
    try:
        tunnel_url = eval_js(js)
    except Exception as e:
        print(f" * Failed to get the tunnel url: {e}")
        print(" * Try running the following in a new colab cell to get the tunnel url:")
        print("from google.colab.output import eval_js")
        print(f'print(eval_js("{js}"))')
    else:
        print(f" * Running on {tunnel_url}")

        if cmd_opts.tunnel_webhook:
            send_to_discord(tunnel_url, cmd_opts.tunnel_webhook)
