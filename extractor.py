import json

def load_config():
    with open('config.json', 'r') as file:
        config = json.load(file)
    return config

def start_extraction():
    settings = load_config()
    print(f"Démarrage de l'extraction vers la base de données : {settings['db_host']}")
    print(f"En cas d'erreur critique, un rapport sera envoyé à : {settings['admin_email']}")

if __name__ == "__main__":
    start_extraction()