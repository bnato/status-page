import requests

def check_website(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return "Website está funcionando corretamente."
        else:
            return "Website não está funcionando corretamente."
    except requests.exceptions.RequestException:
        return "Ocorreu um erro ao tentar acessar o website."

sites = ["https://google.com", "https://youtube.com", "https://github.com", ]
for site_url in sites:
    resultado = check_website(site_url)
    print(f"{site_url}: {resultado}")