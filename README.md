# 🛡️ Wazuh Indexer Alerts to Discord

Este projeto é uma ferramenta de automação para **Blue Team/SOC** que realiza consultas ativas (polling) na API do **Wazuh Indexer** para identificar alertas de segurança críticos e encaminhá-los instantaneamente para um canal do **Discord**.

Diferente das integrações passivas, esta abordagem utiliza queries DSL diretamente no banco de dados do SIEM, permitindo maior flexibilidade na filtragem e formatação dos dados antes do envio.

---

## 🚀 Funcionalidades

* **Consulta via API**: Busca direta no Indexer do Wazuh (Elasticsearch/OpenSearch).
* **Filtragem Dinâmica**: Captura alertas com nível de criticidade customizável (ex: Nível 5+).
* **Destaque Visual**: Alertas de nível 12 ou superior recebem cores distintas para priorização.
* **Segurança**: Gerenciamento de credenciais sensíveis via variáveis de ambiente (`.env`).
* **Moderno**: Gerenciamento de dependências e ambiente virtual utilizando o **uv**.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Função |
| :--- | :--- |
| **Python 3.13+** | Linguagem base e lógica de integração. |
| **Wazuh Indexer** | Fonte de dados e logs de segurança. |
| **Discord Webhook** | Plataforma de destino das notificações. |
| **uv** | Gerenciador de pacotes e ambiente virtual. |

---

## 📦 Como Instalar e Rodar

### 1. Clonar e Instalar

Primeiro, clone o repositório e utilize o **uv** para sincronizar o ambiente e as dependências:

```bash
git clone [https://github.com/ThiagoMaschietto/wazuh-indexer-alerts-discord.git](https://github.com/ThiagoMaschietto/wazuh-indexer-alerts-discord.git)
cd wazuh-indexer-alerts-discord
uv sync
```

### 2. Configuração (.env)

Crie um arquivo `.env` na raiz do projeto seguindo o modelo abaixo e preencha com suas credenciais reais:

```env
WAZUH_URL=https://<IP_DO_INDEXER>:9200/wazuh-alerts/_search
DISCORD_URL=[https://discord.com/api/webhooks/sua-url](https://discord.com/api/webhooks/sua-url)
USER=admin
PASSWORD=sua-senha
```

### 3. Execução

Para rodar o script utilizando o ambiente gerenciado pelo uv:

```bash
uv run main.py
```

---

## 📊 Demonstração

Abaixo, um exemplo de como o alerta é exibido no Discord após o processamento do script (alerta gerado por um falso positivo de um possivel rootcheck):

(![Demonstração do Alerta no Discord, gerado por um falso positivo de um rootcheck](image.png))

> **Nota:** Certifique-se de que a máquina executando o script possui conectividade de rede com o IP do Indexer na porta configurada (padrão 9200).

---

## 🎓 Contexto Acadêmico

Este projeto foi desenvolvido como parte dos meus estudos práticos de **Cibersegurança e Automação** no 7º semestre de Ciência da Computação no **IFSP - Campus Salto**. O objetivo é consolidar conhecimentos em defesa cibernética, integração de APIs e observabilidade de segurança.

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---
