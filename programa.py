meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "SHEESH": "Ligera desaprobación",
    "AGGRO": "Ponerse agresivo/enojado",
    "XD": "Expresión gráfica de internet que representa una carcajada o una risa muy fuerte"
}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict:
    print(meme_dict[word])
else:
    print("Esa palabra no está.")
