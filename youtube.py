from pytubefix import YouTube
from pytubefix.cli import on_progress

try:
    # Solicita a URL e inicializa o objeto do YouTube
    url = input("Digite a URL do vídeo: ")
    yt = YouTube(url, on_progress_callback=on_progress)

    print(yt.title)

    # Seleciona e baixa o vídeo na maior resolução disponível
    ys = yt.streams.get_highest_resolution()
    ys.download()

except Exception as erro:
    # Trata possíveis erros durante a obtenção ou download do vídeo
    print(f"Erro ao baixar o vídeo: {erro}")
