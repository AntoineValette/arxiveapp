import uvicorn
from FastAPIapp import app  # ou from app.FastAPIapp import app si tu as un sous-dossier
import time
from loadData2 import initialize
import threading


def run_server():
    uvicorn.run("FastAPIapp:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    server_thread = threading.Thread(target=run_server, daemon=False)
    server_thread.start()

    time.sleep(2)
    initialize()

    print("Les données sont chargées. Le serveur continue de tourner.")
    # Pour éviter que le script ne se termine tout de suite,
    # tu peux bloquer le thread principal par un .join(), un input(), etc.
    print("Fin du script (serveur arrêté).")