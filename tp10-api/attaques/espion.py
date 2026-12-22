
import socket
import sys
import threading

ECOUTE = int(sys.argv[1])
CIBLE = int(sys.argv[2])


def relayer(source, destination, afficher=False):
    try:
        while True:
            donnees = source.recv(65536)
            if not donnees:
                break

            if afficher:
                print(f"\n--- {len(donnees)} octets interceptes ---")
                lisible = all(
                    32 <= b < 127 or b in (9, 10, 13)
                    for b in donnees[:200]
                )

                if lisible:
                    print(donnees[:400].decode(errors="replace"))
                else:
                    print(donnees[:24].hex(" "), "...")

            destination.sendall(donnees)

    except OSError:
        pass
    finally:
        try:
            destination.shutdown(socket.SHUT_WR)
        except OSError:
            pass


serveur = socket.socket()
serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
serveur.bind(("127.0.0.1", ECOUTE))
serveur.listen()

print(f"Espion en ecoute sur {ECOUTE}, vers {CIBLE}", flush=True)

try:
    while True:
        client, _ = serveur.accept()
        cible = socket.create_connection(("127.0.0.1", CIBLE))

        threading.Thread(
            target=relayer,
            args=(client, cible, True),
            daemon=True
        ).start()

        threading.Thread(
            target=relayer,
            args=(cible, client),
            daemon=True
        ).start()

except KeyboardInterrupt:
    print("\nEspion arrete.")
finally:
    serveur.close()
