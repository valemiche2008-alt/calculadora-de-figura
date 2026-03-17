#calculadora de figura 
print("--- calculadora de figuras ---")

opcion = 1

while opcion != 10:
    try:
        escoger = int(input("hola, que deseas escoger?\n1. circulo \n2. triangulo \n3. rectangulo \n4. trapecio \n5. cono \n6. cilindro \n7. piramide \n8. esfera \n9. triangulo restangulo \n10. salir \n"))
    
    except ValueError:
             
             print("Error")
             continue
#circulo
    if escoger ==  1:
        try:
            circulo = int(input("menu del circulo:\n"
                                "1. radio \n" \
                                "2. diametro \n"
                                "3. area \n"
                                ""))
        except ValueError:
             print("Error")
             continue
                    
        if circulo == 1:
            diametro = float(input("diga el diametro en numero decimal (float): "))
            if diametro < 0:
                print("numero no valido")
            radio = diametro / 2
            print(f"{radio}")


        elif circulo == "2":
            radio = float(input("diga el radio en numero decimal (float): "))
            if radio < 0:
                print("numero no valido")
            diametro = radio * 2
            print(f"{diametro}")

        elif circulo == 3:
            radio = float(input("diga el radio en numero decimal (float):"))
            if radio < 0:
                print("numero no valido")
            area = 3.14 * (radio ** 2)
            print(f"{area}")
    
#triangulo
    elif escoger == 2:
        try: 
            triangulo = int(input("menu del triangulo:\n "
            "1.area \n"
            "2. perimetro \n"
            "3.suma de los angulos \n "
            ""))
        except ValueError:
             print("Error")
             continue

        if triangulo == 1:
            base = float(input(f"dijite la base en numero decimal (float): "))
            altura = float(input(f"dijite la altura en numero decimal (float): "))
            if base < 0:
                print("numero no valido")
            elif altura < 0:
                print("numero no valido")
            area = (base * altura) / 2
            print(f"{area}")

        elif triangulo == 2:
            a = float(input("dijite el primer lado en numero decimal (float): "))
            b = float(input("dijite el segundo ladoen numero decimal (float): "))
            c = float(input("dijite el tercer lado en numero decimal (float): "))
            if a < 0:
                print("numero no valido")
            elif b < 0:
                print("numero no valido")
            elif c < 0:
                print("numero no valido")
            perimetro = a + b + c 
            print(f"{perimetro}")

        elif triangulo == 3:
            a = float(input("dijite el primer lado  en numero decimal (float): "))
            b = float(input("dijite el segundo lado en numero decimal (float): "))
            c = float(input("dijite el tercer lado  en numero decimal (float): "))
            if a < 0:
                print("numero no valido")
            elif b < 0:
                print("numero no valido")
            elif c < 0:
                print("numero no valido")
            angulos = (a + b + c ) / 2 
            print(f"{angulos}")

#rectangulo
    elif escoger == 3:
        try:
            rectangulo = int(input("menu del rectangulo:\n"
                               "1.area \n"
                               "2.perimetro \n"
                               "3.diagonal \n"
                               "\n "))
        except ValueError:
            print("Error")
            continue
        
        if rectangulo == 1:
            base = float(input("dijite la base en numero decimal (float): "))
            altura = float(input("dijite la altura en numero decimal (float): "))
            if base < 0:
                print("numero no valido")
            elif altura < 0:
                print("numero no valido")
            area = base * altura
            print(f"{area}")

        elif rectangulo == 2:
            base = float(input("dijite la base en numero decimal (float): "))
            altura = float(input("dijite la altura en numero decimal (float): "))
            if base < 0:
                print("numero no valido")
            elif altura< 0:
                print("numero no valido")
            perimetro = (base + altura) * 2
            print(f"{perimetro}")

        elif rectangulo == 3:
            base = float(input("dijite la base en numero decimal (float): "))
            altura = float(input("dijite la altura en numero decimal (float): "))
            if base < 0:
                print("numero no valido")
            elif altura < 0:
                print("numero no valido")
            diagonal = ((base ** 2) + (altura ** 2))
            print(f"{diagonal}")
        
#trapecio
    elif escoger == 4:
        try:
            trapecio = int(input("menu del trapecio: \n"
                             "\n 1.area "
                             "\n 2.perimetro"
                             "\n 3.altura"
                             "\n "))
        except ValueError:
             print("Error")
             continue
    
        if trapecio == 1:
            base_mayor = float(input("dijite la base mayor en numero decimal (float): "))
            base_menor = float(input("dijite la base menor en numero decimal (float): "))
            altura = float(input("dijite la altura: "))
            if base_mayor < 0:
                print("numero no valido")
            elif base_menor < 0:
                print("numero no valido")
            elif altura< 0:
                print("numero no valido")
            area = ((base_mayor + base_menor) * altura) / 2
            print(f"{area}")

        elif trapecio == 2:
            a = float(input("dijite el numero  del lado 1 en numero decimal (float): "))
            b = float(input("dijite el numero  del lado 2 en numero decimal (float): "))
            c = float(input("dijite el numero  del lado 3 en numero decimal (float): "))
            d = float(input("dijite el numero  del lado 4 en numero decimal (float): "))
            if a < 0:
                print("numero no valido")
            elif b < 0:
                print("numero no valido")
            elif c < 0:
                print("numero no valido")
            elif a < 0:
                print("numero no valido")
            angulos = (a + b + c ) / 2 
            perimetro = a + b + c + d
            print(f"{perimetro}")

        elif trapecio == 3:
            base_mayor = float(input("dijite la base mayor en numero decimal (float): "))
            base_menor = float(input("dijite la base menor en numero decimal (float): "))
            area  = float(input("dijite el area: "))
            if base_mayor < 0:
                print("numero no valido")
            elif base_menor < 0:
                print("numero no valido")
            elif area< 0:
                print("numero no valido")
            altura = ((base_mayor + base_menor) * area) / 2
            print(f"{altura}")
        
#cono
    elif escoger == 5:
        try:
            cono = int(input("\n menu del cono: "
                         "\n 1.volumen"
                         "\n 2.area"
                         "\n 3.area total"
                         "\n")) 
        except ValueError:
             print("Error")
             continue
        
        if cono == 1:
            radio = float(input("dijite el radio en numero decimal (float): "))
            altura = float(input("dijite la altura en numero decimal (float): "))
            if radio < 0:
                print("numero no valido")
            elif altura< 0:
                print("numero no valido")
            volumen = (1/3) * 3.14 * (radio ** 2) * altura 
            print(f"{volumen}")

        elif cono == 2:
            radio = float(input("dijite el radioen numero decimal (float): "))
            if radio < 0:
                print("numero no valido")
            area = 3.14 * radio **2
            print(f"{area}")

        elif cono == 3:
            radio = float(input("dijite el radio en numero decimal (float): "))
            generatriz = float(input("dijite la generatriz en numero decimal (float): "))
            if radio < 0:
                print("numero no valido")
            elif generatriz < 0:
                print("numero no valido")
            area_total = 3.14 * radio * (radio + generatriz)
            print(f"{area_total}")
        
#cilindro    
    elif escoger == 6:
        try:
            cilindro = int(input("menu de el cilindro"
                             "\n 1.volumen"
                             "\n 2.area"
                             "\n 3.area total"
                             "\n "))
        except ValueError:
             print("Error")
             continue
                       
        if cilindro == 1:
                radio = float(input("dijite el radio en numero decimal (float): "))
                altura = float(input("dijite la altura en numero decimal (float): "))
                if radio < 0:
                    print("numero no valido")
                elif altura < 0:
                    print("numero no valido")
                volumen = 3.14 * radio **2 * altura
                print(f"{volumen}")

        elif cilindro == 2:
                radio = float(input("dijite el radio en numero decimal (float): "))
                if radio < 0:
                    print("numero no valido")
                area = 3.14 * radio ** 2
                print(f"{area}")

        elif cilindro == 3:
                radio = float(input("dijite el radio en numero decimal (float): "))
                altura = float(input("dijite la altura en numero decimal (float): "))
                if radio < 0:
                    print("numero no valido")
                elif altura < 0:
                    print("numero no valido")
                area_total = 2 * 3.14 * radio * (altura + radio)
                print(f"{area_total}")
            
#piramide
    elif escoger == 7:
        try:
            piramide = int(input("\n menu de la piramide"
                             "\n 1.volumen"
                             "\n 2.area latera"
                             "\n 3.area total"
                             "\n "))
        except ValueError:
             print("Error")
             continue
        if piramide == 1:
            area_base = float(input("dijite el area de la base en numero decimal (float): "))
            altura = float(input("dijite la altura en numero decimal (float): "))
            if area_base < 0:
                    print("numero no valido")
            elif altura < 0:
                    print("numero no valido")
            volumen = (area_base * altura) / 3
            print(f"{volumen}")

        elif piramide == 2:
            perimetro = float(input("dijite el perimetro de la base en numero decimal (float): "))
            apotema = float(input("dijite el apotema en numero decimal (float): "))
            if perimetro < 0:
                    print("numero no valido")
            elif apotema < 0:
                    print("numero no valido")
            area_lateral = (perimetro * apotema) / 2
            print(f"{area_lateral}")

        elif piramide == 3: 
            area_base = float(input("dijite el area de la base en numero decimal (float): "))
            area_lateral = float(input("dijite el area de lateral en numero decimal (float): "))
            if area_base < 0:
                    print("numero no valido")
            elif area_lateral < 0:
                    print("numero no valido")
            area_total = area_base + area_lateral
            print(f"{area_total}")
        
#esfera
    elif escoger == 8:
        try:
            esfera = int(input("menu de la esfera:"
                             "\n 1.volumen"
                             "\n 2.area"
                             "\n 3.radio"
                             "\n"))
        except ValueError:
             print("Error")
             continue
        if esfera == 1:
            radio = float(input("dijite el radio en numero decimal (float): "))
            if radio < 0:
                    print("numero no valido")
            volumen = (3/4) * 3.14 * radio ** 3
            print(f"{volumen}")

        elif esfera == 2:
            radio = float(input("dijite el radio en numero decimal (float): "))
            if radio < 0:
                    print("numero no valido")
            area = 4 * 3.14 * radio ** 2
            print(f"{area}")

        elif esfera == 3:
            volumen =  radio = float(input("dijite el volumen en numero decimal (float): "))
            if volumen < 0:
                    print("numero no valido")
            radio = ((3 * volumen) / (4 * 3.14)) ** (1/3)
            print(f"{radio}")
        
#triangulo rectangulo
    elif escoger == 9:
        try:
            triangulo_rectangulo = int(input("menu del triangulo  rectangulo:"
                                         "\n 1.hipotenusa" \
                                         "\n 2.cateto c" \
                                         "\n 3.cateto b" \
                                         "\n "))
        except ValueError:
             print("Error")
             continue
        if triangulo == 1:
            catetoc = float(input("dijite el cateto cen numero decimal (float): "))
            catetob = float(input("dijite el cateto b en numero decimal (float): "))
            if catetoc < 0:
                    print("numero no valido")
            elif catetob < 0:
                    print("numero no valido")
            hipotenusa = ((catetoc ** 2)+ (catetob ** 2) ** (1/2))  
            print(f"{hipotenusa}")      

        elif triangulo == 2:
            hipotenusa = float(input("dijite la hipotenusa en numero decimal (float): "))
            catetob = float(input("dijite el cateto b en numero decimal (float): "))
            if hipotenusa < 0:
                    print("numero no valido")
            elif catetob < 0:
                    print("numero no valido")
            catetoc = ((hipotenusa ** 2) - (catetob ** 2)) ** (1/2)
            print(f"{catetoc}")

        elif triangulo == 3:
            hipotenusa = float(input("dijite la hipotenusa en numero decimal (float): "))
            catetoc  = float(input("dijite el cateto c en numero decimal (float): "))
            if hipotenusa < 0:
                    print("numero no valido")
            elif catetoc < 0:
                    print("numero no valido")
            catetob = ((hipotenusa ** 2) - (catetoc ** 2)) ** (1/2)
            print(f"{catetob}")

    elif escoger == 10:
        opcion = 10
        print("adios")
    
    else:
         print("no valido")
