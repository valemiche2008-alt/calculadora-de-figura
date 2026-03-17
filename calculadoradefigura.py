
import time

print("---calculadora de figura---")

#circulo
def area_circulo():
    radio = float(input("dijite el radio: "))
    area = 3.14 * radio** 2
    print(f"el area del circulo es: {area}")
    
#triangulo
def area_triangulo():
    base = float(input("dijite la base: "))
    altura = float(input("dijite la altura: "))
    area = (base * altura) / 2
    print(f"el area del triangulo es: {area}")
    
#trapecio
def area_trapecio():
    base_mayor = float(input("dijite la base mayor: "))
    base_menor = float(input("dijite la base menor: "))
    altura = float(input("dijite la altura: "))
    area = ((base_mayor + base_menor) * altura) / 2
    print(f"el area del trapecio es: {area}")
    
#rectangulo
def area_rectangulo():
    base = float(input("dijite la base: "))
    altura = float(input("dijite la altura: "))
    area = base * altura 
    print(f"el area del triangulo es: {area}")
    
#prisman
def volumen_prisman():
    area_base = float(input("dijite el area base: "))
    altura = float(input("dijite la altura: "))
    volumen = area_base * altura 
    print(f"el volumen de la  prisma es: {volumen}")
    
#piramide
def volumen_piramide():
    area_base = float(input("dijite el area base: "))
    altura = float(input("dijite la altura: "))
    volumen = (area_base * altura) / 3
    print(f"el volumen de la piramide es: {volumen}")
    
#cono
def volumen_cono():
    radio = float(input("dijite el radio: "))
    altura = float(input("dijite la altura: "))
    volumen = (math.pi * radio** 2 * altura) / 3
    print(f"el volumen del cono es: {volumen}")
    
#triangulo retangulo
def triangulo_rectangulo():
    cateto1 = float(input("dijite el primer cateto: "))
    cateto2 =  float(input("dijite el segundo cateto: "))
    hipotenusa = math.sqrt(cateto1** 2 + cateto2** 2)
    area = (cateto1 * cateto2) / 2
    print(f"la hipotenusa del triangulo rectangulo es: {hipotenusa}")
    print(f"el area del triangulo restangulo es: {area}")
    

opcione = 1

while opcione != 9:
    print("hola, que deseas escoger?:"+"\n 1.circulo"+"\n 2.triangulo"+"\n 3.trapecio"+"\n 4'hexagono"+"\n 5.toro"+"\n 6.cono"+"\n 7.prisman"+"\n 8.piramide"+"\n 9.triangulo rectangulo"+"\n 10.salir")
    escoger = int(input("elige el numero  de la figura: "))
    
    if escoger == 1:
        area_circulo()
    
    elif escoger == 2:
        area_rectangulo()
        
    elif escoger == 3:
        area_trapecio()
        
    elif escoger == 4:
        area_triangulo()
        
    elif escoger == 5:
        volumen_cono()
        
    elif escoger == 6:
        volumen_piramide()
        
    elif escoger == 7:
        volumen_prisman()
        
    elif escoger == 8:
        triangulo_rectangulo()
        
    elif escoger == 9:
        print("has saliedo")
    
    else:
        print("esta opcion no es valida")