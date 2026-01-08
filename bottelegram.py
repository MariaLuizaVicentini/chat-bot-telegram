import telebot
from pprint import pprint

CHAVE_API = "8225414201:AAFjyXEhydr7F0WD2zcaUbF_frbZuUK8pQw"

bot = telebot.TeleBot(CHAVE_API)

@bot.message_handler(commands=["pizza"])
def pizza(mensagem):
    bot.send.message(mensagem.chat.id, "Saindo a pizza")

@bot.message_handler(commands=["salada"])
def salada(mensagem):
        bot.send.message(mensagem.chat.id, "Saindo a salada")

@bot.message_handler(commands=["hambuerguer"])
def haburguer(mensagem):
        bot.send.message(mensagem.chat.id, "Saindo o hamburguer")



@bot.message_handler(commands=["opcao1"])
def opcao1(mensagem):
    texto = """
            O que você quer? (Clique em uma opção)
            /pizza Pizza
            /salada Salada
            /hamburguer Hamburguer"""
    bot.send_message(mensagem.chat,id, texto)


@bot.message_handler(commands=["opcao2"])
def opcao2(mensagem):
    bot.send_message(mensagem.chat.id, "Para enviar uma reclamação, mande um e-mai para: vicentinimalu!@gmail.com" )

@bot.message_handler(commands=["opcao3"])
def opcao3(mensagem):
    bot.send_message(mensagem.chat.id, "Valeu, malu mandou um abraço de volta")


def verificar(mensagem):
    return True

@bot.message_handler(func=verificar)
def responder(mensagem):
    texto = """ Escolha uma opção para continuar (Clique no item):
    /opcao1 Fazer um pedido
    /opcao2 Reclamar de um pedido
    /opcao3 Mandar um abraço pra Malu

Responder qualquer outra coisa não vai funcionar, clique apenas em alguma das opções"""
    bot.reply_to(mensagem, texto)

bot.polling()

