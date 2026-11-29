phrases = {
    "olá": "Oi! como posso lhe ajudar? :]",
    "tudo bem?": "Sim! e você?",
    "help": "As frases e palavras são: Olá, Tudo bem?, Qual a sua versão, Sou seu criador, Qual é seu nome, Qual é seu gênero, Qual é o nome do seu criador? e help! Não posso esperar para mais mensagens e respostas na minha próxima versão que é o 0.1-alpha.2!",
    "sou seu criador": "OI HEITOR OMGGGGGGGGGGGG!!!!1!!1111!!!",
    "qual é seu nome?": "Meu nome é H.I.A (Heitor's Artificial Inteligence)!",
    "qual seu gênero?": "Nenhum",
    "qual é o nome do seu criador?": "Oxi, o nome dele tá em meu nome, Heitor é o nome do meu criador.",
    "qual a sua versão?": "Minha versão é a HIA 0.1-alpha.1!"
}

# Motorzin do HIA e como você pode falar com ele/ela

print("A HIA está carregada com todas as mensagens e respostas dela/dele (Ela n tem gênero, ent chamo ela de ela ou as vezes ele, escreva exit para sair.)")

while True:
    you = input("Você: ").lower().strip()

    if you == "exit":
        print("Tchau!")
        break

    if you in phrases:
        print("HIA:", phrases[you], "\n")

    else:
        print("HIA: Não tenho uma resposta para isso, talvez, essa mensagem pode ser adicionada.")
