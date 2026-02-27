class Persona:
    nombre=""
    edad=0
    altura=0
    genero=""



    def caminar(self):
        return f"Hola soy {self.nombre} tengo {self.edad} años,mido {self.altura} y mi genero es {self.genero}"

persona1= Persona()
persona2= Persona()
persona3= Persona()

persona1.nombre="Nicol"
persona1.edad=18
persona1.altura= 1.62
persona1.genero= "femenino"


persona2.nombre="Nicolas"
persona2.edad= 21
persona2.altura= 1.81
persona2.genero= "Masculino"

persona3.nombre="Juanda"
persona3.edad= 18
persona3.altura= 1.64
persona3.genero= "Masculino"


print("\n=============================================\n")
print(persona1.caminar())

print("\n=============================================\n")
print(persona2.caminar())

print("\n=============================================\n")
print(persona3.caminar())
