class Animal:                                                                                                                  
                                                                                                                           
    def __init__(self, id, nombre, edad, especie, ciudad, peso, vacunas=None):

        self.id = id
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.ciudad = ciudad
        self.peso = peso

        if vacunas is None:
            vacunas = []

        self.vacunas = vacunas

    def envejecer(self, años=1):                                                             
                                                                                                                                                                                                                                                                                                                                                                                 
        if type(años) != int:                                                                                                  
                                                                                                                               
            raise ValueError("Tiene que ser un número.")                                                                       
                                                                                                                               
                                                                                                                               
                                                                                                                               
        elif años <= 0:                                                                                                        
                                                                                                                               
            raise ValueError("Los años deben ser positivos.")                                                                  
                                                                                                                               
                                                                                                                               
                                                                                                                               
        nueva_edad = self.edad + años                                                                                          
                                                                                                                               
        self.edad = nueva_edad                                                                                                 
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
                                                                                                                               
    @property                                                                                                                  
                                                                                                                               
    def edad(self):                                                                                                            
                                                                                                                               
         return self._edad                                                                                                     
                                                                                                                               
                                                                                                                               
                                                                                                                               
    @edad.setter                                                                                                               
                                                                                                                               
    def edad(self, edad_nueva):                                                                                                
                                                                                                                               
        if type(edad_nueva) != int:                                                                                            
                                                                                                                               
            raise ValueError("Tiene que ser un número.")                                                                       
                                                                                                                               
        elif 1 <= edad_nueva <= 120:                            
                                                                                                                               
            self._edad = edad_nueva                                                                                            
                                                                                                                               
        else:                                                                                                                  
                                                                                                                               
            raise ValueError("Edad no válida")                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
    @property                                                                                                                  
                                                                                                                               
    def ciudad(self):                                                                                                          
                                                                                                                               
        return self._ciudad                                                                                                    
                                                                                                                               
                                                                                                                               
                                                                                                                               
    @ciudad.setter                                                                                                             
                                                                                                                               
    def ciudad(self, nueva_ciudad):                                                                                            
                                                                                                                               
                                                                                                                               
                                                                                                                               
        if type(nueva_ciudad) != str:                                                                                          
                                                                                                                               
            raise ValueError("La ciudad debe ser texto.")                                                                      
                                                                                                                               
                                                                                                                               
                                                                                                                               
        nueva_ciudad = nueva_ciudad.strip()                                                                                    
                                                                                                                               
                                                                                                                               
                                                                                                                               
        if nueva_ciudad == "":                                                                                                 
                                                                                                                               
            raise ValueError("Ciudad no válida")                                                                               
                                                                                                                               
                                                                                                                               
                                                                                                                               
        self._ciudad = nueva_ciudad                                                                                            
                                                                                                                               
                                                                                                                               
                                                                                                                               
    def es_mayor(self):                                                                                                        
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      
                                                                                                                               
        return self.edad >= 18                                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
    @property                                                                                           
                                                                                                                               
    def especie(self):                                                                                                         
                                                                                                                               
        return self._especie                                                                                                   
                                                                                                                               
                                                                                                                               
                                                                                                           
    @especie.setter                                                                                        
                                                                                                                               
    def especie(self, nueva_especie):                                                                                          
                                                                                                                               
                                                                                                                               
                                                                                                                               
            if type(nueva_especie) != str:                                                                                     
                                                                                                                               
                raise ValueError("La especie debe ser texto.")                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
            nueva_especie = nueva_especie.strip()                                                                              
                                                                                                                               
                                                                                                                               
                                                                                                                               
            if nueva_especie != "":                                                                                            
                                                                                                                               
                self._especie = nueva_especie                                                                                  
                                                                                                                               
                                                                                                                               
                                                                                                                               
            else :                                                                                                             
                                                                                                                               
                raise ValueError("Especie no válida")                                                                                                                                                                                                                                                                                                                                                                                                                                                                 
                                                                                                                               
    @property                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      
    def vacunado(self):
        return len(self.vacunas) > 0


    @property                                                                                                                  
                                                                                                                               
    def nombre(self):                                                                                                          
                                                                                                                               
        return self._nombre                                                                                                    
                                                                                                                               
                                                                                                                               
                                                                                                                               
    @nombre.setter                                                                                                             
                                                                                                                               
    def nombre(self, nuevo_nombre):                                                                                            
                                                                                                                               
        if type(nuevo_nombre) != str:                                                                                          
                                                                                                                               
            raise ValueError("El nombre debe ser texto.")                                                                      
                                                                                                                               
                                                                                                                               
                                                                                                                               
        nuevo_nombre = nuevo_nombre.strip()                                                                                    
                                                                                                                               
                                                                                                                               
                                                                                                                               
        if nuevo_nombre == "":                                                                                                 
                                                                                                                               
            raise ValueError("Nombre no válido")                                                                               
                                                                                                                               
                                                                                                                               
                                                                                                                               
        self._nombre = nuevo_nombre                                                                                            
                                                                                                                               
                                                                                                                               
                                                                                                                               
    @property                                                                                                                  
                                                                                                                               
    def peso(self):                                                                                                            
                                                                                                                               
        return self._peso                                                                                                      
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           
                                                                                                                               
    @peso.setter                                                                                                               
                                                                                                                               
    def peso(self, nuevo_peso):                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
                                                                                                                               
        if type(nuevo_peso) not in (int, float):                                                                                           
                                                                                                                               
            raise ValueError("Tiene que ser un número.")                                                                                                                                                                                                                                                                                                                                                                                                                                                  
        elif nuevo_peso <= 0:                                                                                                  
                                                                                                                               
            raise ValueError("El peso debe ser positivo.")                                                                     
                                                                                                                               
        elif 1 <= nuevo_peso <= 200:                                                                                           
                                                                                                                               
                self._peso = nuevo_peso                                                                                        
                                                                                                                               
        else:                                                                                                                  
                                                                                                                               
            raise ValueError("Peso no válida")                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
    def ganar_peso(self, kg):                                                                                                  
                                                                                                                               
                                                                                                                               
                                                                                                                               
        if type(kg) != int:                                                                                                    
                                                                                                                               
            raise ValueError("Tiene que ser un número.")                                                                       
                                                                                                                               
                                                                                                                               
                                                                                                                               
        elif kg <= 0:                                                                                                          
                                                                                                                               
            raise ValueError("El peso debe ser positivo.")                                                                     
                                                                                                                               
                                                                                                                               
                                                                                                                               
        nuevo_peso = self.peso + kg                                                                                            
                                                                                                                               
        self.peso = nuevo_peso                                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
    def perder_peso(self, kg):                                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
        if type(kg) != int:                                                                                                    
                                                                                                                               
            raise ValueError("Tiene que ser un número.")                                                                       
                                                                                                                               
                                                                                                                               
                                                                                                                               
        elif kg <= 0:                                                                                                          
                                                                                                                               
            raise ValueError("El peso debe ser positivo.")                                                                     
                                                                                                                               
                                                                                                                               
                                                                                                                               
        nuevo_peso = self.peso - kg                                                                                            
                                                                                                                               
        self.peso = nuevo_peso                                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
    def puede_adoptarse(self):                                                                                                 
                                                                                                                               
                                                                                                                               
                                                                                                                               
        if self._vacunado and self.edad >=18 and self.peso >= 5 :                                                              
                                                                                                                               
            return True                                                                                                        
                                                                                                                               
        else:                                                                                                                  
                                                                                                                               
            return False                                                                                                       
                                                                                                                               
                                                                                                                               
                                                                                                                               
    def resumen(self):                                                                                                         
                                                                                                                               
        texto = f"{self.nombre} | {self.edad} años | {self.especie} | {self.ciudad} | {self.peso} | Vacunado: {self.vacunado} "
                                                                                                                               
        return texto                                                                                                           
                                                                                                                               
                                                                                                                               
    def agregar_vacuna(self, nueva_vacuna):
        if nueva_vacuna in self.vacunas:
            return "La vacuna ya existe"

        self.vacunas.append(nueva_vacuna)
        return "Vacuna agregada correctamente"