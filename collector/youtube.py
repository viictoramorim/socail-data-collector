from googleapiclient.discovery import build 
import pandas as pd 

#Guarda sua chave de acesso ao YouTube.  
#Sem isso, você não tem permissão para pegar dados.
API_KEY = "SUA_CHAVE_AQUI"

youtube = build("Youtube", "v3", developerKey=API_KEY)

#Cria uma função que vai buscar vídeos baseados numa palavra:
def buscar_videos(termo):
    request = youtube.search().list(
        q=termo,
        part="snippet",
        type="video",
        maxResults=20
    )
    response = request.execute()

    videos = []

    for item in response["items"]:
        videos.append({
            "video_id": item["id"]["videoId"],
            "titulo": item["snippet"]["title"],
            "canal": item["snippet"]["channelTitle"],
            "publicado_em": item["snippet"]["publisheAt"]
        })
    
    #Converte a lista de dicionários em uma **tabela** (DataFrame).  
    #Isso é exatamente o que vai para um banco de dados depois.
    return pd.DataFrame(videos)

df = buscar_videos("tecnologia")
print(df.head())

def buscar_metricas(video_ids):
    request = youtube.videos().list(
        part="statistics",
        id=",".join(video_ids)
    )
    response = request.execute()

    stats = []

    for item in response["item"]:
        stats.append({
            "videos_id": item["id"],
            "views": item["statistics"].get("viewCount", 0),
            "likes": item["statistics"].get("likeCount", 0),
            "comments": item["statistics"].get("commentCount", 0)
        })

    return pd.DataFrame(stats)