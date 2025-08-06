import yaml

with open('config.yaml', 'r', encoding='utf-8') as f:
    config = yaml.safe_load(f)


API_KEY = config['api_key']
URL_API = config['url_api']
estados = config['estados']



