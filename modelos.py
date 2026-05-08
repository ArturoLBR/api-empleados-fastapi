class Empleado:

    def __init__(self, id, nombre, apellido, salario, departamento):
        self.id=id
        self.nombre=nombre
        self.apellido=apellido
        self.salario=salario
        self.departamento=departamento
        self.tipo="empleado"

    # Convierte los datos del empleado en un diccionario
    def to_dict(self):
        return { 
        "id":self.id,
        'nombre': self.nombre,
        'apellido': self.apellido,
        "salario": self.salario,
        "departamento": self.departamento,   
         "tipo":self.tipo        
        }

    def aplicar_aumento(self,porcentaje:float):
          self.salario = self.salario + (self.salario * porcentaje/100)
    


class Gerente(Empleado):
    
    def __init__(self, id, nombre, apellido, salario, departamento,bono):
        super().__init__(id, nombre, apellido, salario, departamento)
        self.bono=bono
        self.tipo ="gerente"
     
    # Sobrescribe to_dict() del padre para incluir bono y salario total
    # "Sobrescribir" = reemplazar el método heredado con uno nuevo
    def to_dict(self):
        datos = super().to_dict()  # hereda todo lo del padre
        datos['bono']= self.bono
        datos['salario_total']= self.salario + (self.salario * self.bono/100)

        return datos                              
        
    def aplicar_aumento(self, porcentaje):
        super().aplicar_aumento(porcentaje)




# Zona de pruebas: solo se ejecuta si corres este archivo directamente
if __name__ =="__main__":
    # Crear un empleado normal
    e1 = Empleado(1, "Juan", "García", 3000, "Sistemas")

    # Crear un gerente con 15% de bono
    g1 = Gerente(2, "Ana", "López", 5000, "Ventas", 15)

    # Imprimir los datos de cada uno como diccionario
    print(e1.to_dict())
    print(g1.to_dict())

    # Aumento del 10% a ambos
    e1.aplicar_aumento(10)
    g1.aplicar_aumento(10)

    print("Después del aumento:")
    print(e1.to_dict())
    print(g1.to_dict())