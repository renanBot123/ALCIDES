def calcular_media(prod, qual, pont):
    return (prod + qual + pont) / 3 

def classificar(media):
    if media >= 8:
        return 'Excelente'
    elif media >= 6:
        return 'bom'
    else:
        return 'critico'
    
    def avaliar_funcionario():
        total = 0
        exc = 0 
        bom = 0
        crit = 0 
        melhorNome = ''
        melhorMedia = -1
    while True:
        nome = (input("nome: "))
        if nome == 'fim':
            break
        prod = float(input('Produtividade'))
        qual = float(input('Qualidade'))
        pont = float(input('Pontualidade'))
        
        media = calcular_media(prod,qual,pont)
        categoria = classificar(media)
        print(f'{nome}, media {media}, {categoria}')
        
        total +=1
        if categoria == 'Excelente':
            exc += 1
        elif categoria == 'Bom':
            bom += 1
        else:
            crit +=1 
            if media > melhorMedia:
                melhorMedia = media
                melhorNome = Nome 
            if total == 0:
                print('Nada para calcular')
                return
            print("-"* 50)
            print('Relatorio')
            print("-" * 50)
            print(f'Total de func: {total}')
            print(f'Excelente: {exc}') 
            print(f'Bom: {bom}')
            print(f'Critico: {crit}')
            print(f'Melhor func: {melhorNome}')
            print(f'Melhor func media: {melhorMedia}')              