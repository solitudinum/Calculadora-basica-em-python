import tkinter as tk

janela = tk.Tk()
janela.title('Minha calculadora')
janela.geometry('300x400')


tk.Label(janela, text='Calculadora', font=('Arial', 20),  bg='#1e3a5f',
    fg='white').pack(pady = 10)

visor = tk.Label(janela, text= '0', font=('Arial', 20),   bg='#1e3a5f',
    fg='white')

visor.pack(pady = 10)
teclado = tk.Frame(janela, bg='#1e3a5f')
teclado.pack()
janela.configure(bg='#1e3a5f')



def adicionar_digito(digito):
    atual = visor.cget('text')
    if atual == '0':
        visor.config(text = digito)
    else:
        visor.config(text = atual + digito)

def limpar_visor():
    visor.config(text = '0')


numero_guardado = 0
operacao_atual = None

def selecionar_operacao(sinal):
    global numero_guardado, operacao_atual
    numero_guardado = float(visor.cget('text'))
    operacao_atual = sinal
    visor.config(text = '0')


def calcular():
    if operacao_atual == '+':
        resultado = numero_guardado + float(visor.cget('text'))
        resultado = round(resultado, 2)
        if resultado.is_integer():
            resultado = int(resultado)
        visor.config(text = str(resultado))

    elif operacao_atual == '-':
        resultado = numero_guardado - float(visor.cget('text'))
        resultado = round(resultado, 2)
        if resultado.is_integer():
            resultado = int(resultado)
        visor.config(text = str(resultado))

    elif operacao_atual == 'x':
        resultado = numero_guardado * float(visor.cget('text'))
        resultado = round(resultado, 2)
        if resultado.is_integer():
            resultado = int(resultado)
        visor.config(text = str(resultado))

    elif operacao_atual == '/':
        if float(visor.cget('text')) == 0:
            visor.config(text = 'Erro: Divisão por zero')

        else:  
            resultado = numero_guardado / float(visor.cget('text'))
            resultado = round(resultado, 2)
            if resultado.is_integer():
                resultado = int(resultado)
            visor.config(text = str(resultado))
        

def adicionar_ponto():
    atual = visor.cget('text')
    if '.' not in atual:
        visor.config(text = atual + '.')
    else:
        visor.config(text = atual)


tk.Button(teclado, text='1', font=('Arial', 20),  bg='#3c4043',
    fg='white', command= lambda: adicionar_digito('1')).grid(row = 2, column= 0)

tk.Button(teclado, text='2', font=('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda: adicionar_digito('2')).grid(row = 2, column= 1)

tk.Button(teclado, text='3', font=('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda: adicionar_digito('3')).grid(row = 2, column= 2)

tk.Button(teclado, text='4', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= lambda: adicionar_digito('4')).grid(row = 3, column= 0)

tk.Button(teclado, text='5', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= lambda: adicionar_digito('5')).grid(row = 3, column= 1)

tk.Button(teclado, text='6', font=('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda: adicionar_digito('6')).grid(row = 3, column= 2)

tk.Button(teclado, text='7', font=('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda: adicionar_digito('7')).grid(row = 4, column= 0)

tk.Button(teclado, text='8', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= lambda: adicionar_digito('8')).grid(row = 4, column= 1)

tk.Button(teclado, text='9', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= lambda: adicionar_digito('9')).grid(row = 4, column= 2)

tk.Button(teclado, text='0', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= lambda: adicionar_digito('0')).grid(row = 5, column=0 )

tk.Button(teclado, text='c', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= limpar_visor).grid(row = 5, column= 1)


tk.Button(teclado, text='+', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= lambda: selecionar_operacao('+')).grid(row = 2, column= 3)

tk.Button(teclado, text='=', font=('Arial', 20),     bg='#3c4043',
    fg='white',command= calcular).grid(row = 5, column= 2)

tk.Button(teclado, text= '-', font= ('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda:  selecionar_operacao('-')).grid(row = 3, column = 3)

tk.Button(teclado, text= 'x', font= ('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda:  selecionar_operacao('x')).grid(row = 4, column = 3)

tk.Button(teclado, text= '/', font= ('Arial', 20),    bg='#3c4043',
    fg='white', command= lambda:  selecionar_operacao('/')).grid(row = 5, column = 3)

tk.Button(teclado, text= '.', font= ('Arial', 20),    bg='#3c4043',
    fg='white', command= adicionar_ponto).grid(row = 6, column = 0)

janela.mainloop()