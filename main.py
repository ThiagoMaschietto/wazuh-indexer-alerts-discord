import requests
import os
from dotenv import load_dotenv
import urllib3

#Carrega as credenciais do wazuh no arquivo .env
load_dotenv()
wazuh_url = os.getenv("WAZUH_URL")
discord_url = os.getenv("DISCORD_URL")
user = os.getenv("USER")
password = os.getenv("PASSWORD")
port_indexer = os.getenv("PORT_INDEXER")

#Desativa avisos de HTTPS inseguro (para certificados SSL autoassinados)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

#Recebe os logs diretamente do wazuh via api
def recebe_logs(nivel_minimo:int):
    url_logs = f"{wazuh_url}"
    
    query = {
        "size": 5,
        "sort": [{"timestamp": {"order": "desc"}}],
        "query": {
            "range": {
                "rule.level": {"gte": nivel_minimo}
            }
        }
    }

    try:
        response = requests.post(url_logs, auth=(user, password), json=query, verify=False)
        
        if response.status_code == 200:
            dados = response.json()
            hits = dados.get('hits', {}).get('hits', [])
            return [h['_source'] for h in hits]
        else:
            print(f"Erro no Indexer: ({response.status_code}):{response.text}")
            return []
        
    except Exception as e:
        print(f"Erro na requisição ao Indexer: {e}")
        return []

#Manda os Logs para o discord
def integra_discord(lista_logs:list):
    for log in lista_logs:
        nivel = int(log.get('rule', {}).get('level', 0))
        descricao = log.get('rule', {}).get('description', 'Sem descrição')
        agente = log.get('agent', {}).get('name', 'Wazuh-Manager')
        id_alerta = log.get('id', 'N/A')
        if nivel >= 12:
            cor = 15158332
        else:
            cor = 15844367
        payload = {
            "embeds": [{
                "title": f"🚨 Alerta Wazuh - Nível {nivel}",
                "description": descricao,
                "color": cor,
                "fields": [
                    {"name": "Agente", "value": agente, "inline": True},
                    {"name": "ID do Alerta", "value": id_alerta, "inline": True}
                ],
                "footer": {"text": "Monitoramento Wazuh em Tempo Real"},
                "timestamp": log.get('timestamp')
            }]
        }
        try:
            response = requests.post(discord_url, json=payload)
            if response.status_code == 204:
                print(f"✅ Alerta enviado ao Discord: {descricao[:30]}...")
            else:
                print(f"❌ Erro Discord: {response.status_code}")
        except Exception as e:
            print(f"❌ Falha ao conectar ao Discord: {e}")
    



def main():
    lista_logs = recebe_logs(5)
    integra_discord(lista_logs)

if __name__ == "__main__":
    main()
