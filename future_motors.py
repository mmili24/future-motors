'''Heu de crear la classe `Vehicle`.

 1. Té una **matrícula** (Pública, tothom la veu).
     
 2. Té un **model** (Protegit `_`, només per la marca i subclasses).
     
 3. Té els **quilòmetres** (Privat `__`, SECRET D'ESTAT).
     
 4. Crea un mètode `actualitzar_kms(nous_kms)`:
     
     - Si els nous kms són menors que els actuals -> **ERROR** (Algú intenta trucar el comptador!). Retorna `False`.
         
     - Si són majors -> Actualitza i retorna `True`.
         

Entregueu l'enllaç al vostre repositor'''

class Vehicle:
    def __init__(self, matricula, model, kms):
        self.matricula = matricula
        self._model = model
        self.__kms = kms
    
    def llegir_kms(self):
        return self.__kms

    def actualitzar_kms(self, nous_kms):
        if nous_kms < self.__kms:
            return False

        self.__kms = nous_kms
        return True
                

