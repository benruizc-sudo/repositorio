edad = int(input("Ingrese su edad: "))
tramo = (input("Ingrese su tramo(A,B,C o D): ")).strip()
tramo = tramo.lower()

med = 60000
desp = 8000

desc1 = med - (med * 0.18)
desc2 = med - (med * 0.12)
desc3 = med - (med * 0.08)

if(tramo!="a") and (tramo!="b") and (tramo!="c") and (tramo!="d"):
    print("Ingrese un tramo valido")
    exit()
else:
    if(edad<=0):
        print("Ingrese una edad valida")
        exit()
    else:
        if(edad<55) and (tramo=="a") or (tramo=="b"):
            desp = desp - 800
        elif(edad>=55) and (tramo=="a") or (tramo=="b"):
            desp = desp - 1200

    

        if(edad<=30) and (tramo=="a") or (tramo=="b"):
            print(f"El valor del medicamento es: {desc1}")
            print(f"El valor del despacho es: {desp}")
            exit()
    
        elif(edad<=30) and (tramo=="c") or (tramo=="d"):
            print(f"El valor del medicamento es: {desc2}")
            print(f"El valor del despacho es: {desp}")
            exit()
    
        elif(31<=edad<=60) and (tramo=="a") or (tramo=="b"):
            print(f"El valor del medicamento es: {desc2}")
            print(f"El valor del despacho es: {desp}")
            exit()
    
        elif(31<=edad<=60) and (tramo=="c") or (tramo=="d"):
            print(f"El valor del medicamento es: {desc3}")
            print(f"El valor del despacho es: {desp}")
            exit()
