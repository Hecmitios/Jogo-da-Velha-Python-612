import os
from colorama import init, Fore, Back, Style #colorir, pq sou um programador criativo e ruim (não-preguiçoso)
jogador=""
a=[1,2,3,4,5,6,7,8,9] #posições
i=1 #variável a ser usada no meu while (meu For sempre dava errado)
lisp=[] #lista de posições
def mudar(jogador): #troca de jogador e menos inputs
	if  jogador=="X":
		jogador="O"
	else:
		jogador="X"
	return jogador
def pintar(v): #pintar X ou O
	if v=='X':
		return (Fore.RED + "X" + Style.RESET_ALL)
	if v=='O':
		return (Fore.BLUE + "O" + Style.RESET_ALL)
	if v!='O' and v!='X':
		return str(v)
def velha(a): #tabuleiro
	os.system("cls") ##limpa a tela
	print(f"  {pintar(a[0])}  |  {pintar(a[1])}  |  {pintar(a[2])}  ")
	print("-----------------")
	print(f"  {pintar(a[3])}  |  {pintar(a[4])}  |  {pintar(a[5])}  ")
	print("-----------------")
	print(f"  {pintar(a[6])}  |  {pintar(a[7])}  |  {pintar(a[8])}  ")
velha(a)
while i<=9: #repetição do jogo
	if i==1: #pedir jogador inicial
		jogador=str(input(Fore.YELLOW+"Com quem você vai começar: X ou O? "+Style.RESET_ALL)).upper()
		if jogador not in ["X", "O"]:
			print(Fore.RED+"Digite X ou O, jogador >:("+ Style.RESET_ALL)
			continue #volta no input
	p=-10
	try: #pedir posição
		p=int(input(Fore.YELLOW+ f"Digite a posição, jogador {jogador}: " + Style.RESET_ALL))
	except: #se a posição não for em Int...
		print(Fore.RED + "Digite um número válido >:(" + Style.RESET_ALL)
		print("-"*35)	
		continue
	if p<0 or p>9: #erro posição inexistente
		print(Fore.RED + "Essa posição nem existe, campeão" + Style.RESET_ALL)
		print("-"*35)
		continue
	if p in lisp: #erro posição ocupada
		print(Fore.RED +"Digite uma posição não ocupada >:("+ Style.RESET_ALL)
		print("-"*35)
		continue
	if p not in lisp: #colocar posição na lista de posições jogadas
		lisp.append(p)
	if p==1 and not(a in ['X', 'O']): a[0]=jogador #colocando X ou O 
	if p==2 and not(a in ['X', 'O']): a[1]=jogador
	if p==3 and not(a in ['X', 'O']): a[2]=jogador
	if p==4 and not(a in ['X', 'O']): a[3]=jogador
	if p==5 and not(a in ['X', 'O']): a[4]=jogador
	if p==6 and not(a in ['X', 'O']): a[5]=jogador
	if p==7 and not(a in ['X', 'O']): a[6]=jogador
	if p==8 and not(a in ['X', 'O']): a[7]=jogador
	if p==9 and not(a in ['X', 'O']): a[8]=jogador #acaba os colocamento
	velha(a) #printa o tabuleiro
	jogador=mudar(jogador) #troca de jogador!
	cond_vitx=("X"==a[0]==a[1]==a[2]) or ("X"==a[3]==a[4]==a[5]) or ("X"==a[6]==a[7]==a[8]) or ("X"==a[0]==a[4]==a[8]) or ("X"==a[2]==a[4]==a[6]) or ("X"==a[0]==a[3]==a[6]) or ("X"==a[1]==a[4]==a[7]) or ("X"==a[2]==a[5]==a[8]) 
	cond_vito=("O"==a[0]==a[1]==a[2]) or ("O"==a[3]==a[4]==a[5]) or ("O"==a[6]==a[7]==a[8]) or ("O"==a[0]==a[4]==a[8]) or ("O"==a[2]==a[4]==a[6]) or ("O"==a[0]==a[3]==a[6]) or ("O"==a[1]==a[4]==a[7]) or ("O"==a[2]==a[5]==a[8])
	velhaa= i==9 and cond_vito==False and cond_vitx==False #essas são as condições da vitória e velha
	if cond_vitx==True: #vitória X
		print(Fore.GREEN + "O Jogador X ganhou XD" + Style.RESET_ALL) 
	if cond_vito==True: #vitória O
		print(Fore.GREEN + "O jogador bolinha ganhou \O/"+ Style.RESET_ALL) 
	if velhaa==True:  #velha
		print(Fore.YELLOW + "Deu velha :/" + Style.RESET_ALL)
	if velhaa==True or cond_vito==True or cond_vitx==True: break
	input()
	i+=1
	
