
import time
import socket
import paho.mqtt.client as mqtt

socket.setdefaulttimeout(3)

def publier_mesure(topic, numero, qos):
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    try:
        client.connect("test.mosquitto.org", 1883)
    except OSError:
        print("Connexion impossible : réseau indisponible")
        return None

    client.loop_start()
    depart = time.time()

    try:
        message = f"QoS{qos}:{numero}:25"
        resultat = client.publish(topic, message, qos=qos)

        resultat.wait_for_publish(timeout=3)

        if not resultat.is_published():
            print("Publication non confirmée")
            return None

        duree = time.time() - depart
        return duree

    except (RuntimeError, OSError):
        print("Erreur pendant la publication")
        return None

    finally:
        client.disconnect()
        client.loop_stop()


topic = "tp/iiot/iman/temperature"

for qos in [1]:
    print("Test QoS", qos)

    for i in range(20):
        temps = publier_mesure(topic, i, qos)

        if temps is not None:
            print("Publication terminée :", i, "- Temps :", temps)
        else:
            print("Échec de publication :", i)

        time.sleep(1)
