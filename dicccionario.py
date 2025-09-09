meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD", : " Se usa para terminar una oracion sarcastica", 
            "SKIBIDI", : " Se refiere a un meme que se hizo popular en el 2021 entre loa niños",
            "SIGMA" : " Se usa para referirse a alguien legendario", 
            "SHEESH", : "Se pude usar para expresar sorpresa", 
            "1000AURA", : " Se usa para expresasr una presona algo enbarazoso", 
            "ROFL", : " Siglas para rodando en el suelo riendo"
            }

print('Palabras disponibles:',meme_dict.keys())

word = input("Escribe una palabra que no entiendas : ").upper()

if word in meme_dict.keys():
    print('Significado:',meme_dict[word])
else:
    print('Esta palabra aun no esta disponible')
