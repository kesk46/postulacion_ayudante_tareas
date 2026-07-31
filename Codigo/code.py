# Rellenar con el código solución

# PEACHY (THE GOAT) HEAD class
class peachy_head():
    def __init__(self, hp, fuerza, multiplicador, defensa):
        self.hp = hp
        self.fuerza = fuerza
        self.multiplicador = multiplicador
        self.defensa = defensa
        self.nombre = "Peachy Head"

    def ataque(self, dano):
        self.caso_base = 2

        #Si el daño es impar, lo volvemos par
        if dano % 2 != 0:
            dano_par = dano - 1
        #Si es par, lo dejamos
        else:
            dano_par = dano

        #Caso base, tb se puede "=="
        if dano_par <= self.caso_base:
            return 2*self.multiplicador
        
        #Recursividad
        else:
            return dano_par*self.multiplicador + self.ataque(dano_par - 2)

    def recibir_dano(self, dano):
        self.hp -= dano // self.defensa
        print(f"{self.nombre} ha recibido {dano // self.defensa} de daño y le queda {self.hp} de vida!")

# Héroe class
class heroe():
    def __init__(self, hp, fuerza, multiplicador, defensa):
        self.hp = hp
        self.fuerza = fuerza
        self.multiplicador = multiplicador
        self.defensa = defensa
        self.nombre = "Heroe"

    def ataque(self):
        # Si mi multiplicador es par, ataco con impar
        if self.multiplicador*self.fuerza % 2 == 0:
            return self.multiplicador*self.fuerza - 1
        # Si no, entonces ataco normalmente
        return self.multiplicador*self.fuerza

    def recibir_dano(self, dano):
        self.hp -= (dano - self.defensa)
        print(f"{self.nombre} ha recibido {dano - self.defensa} de daño y le queda {self.hp} de vida!")


# Simulación batalla épica
RONDAS = 10
P = peachy_head(30, 4, 1, 1)
H = heroe(200, 3, 2, 2)

def batalla(rondas):
    for i in range(rondas):
        # Imprimimos número de ronda
        print(f"Ronda {i}")

        #Peachy head recibe daño
        P.recibir_dano(H.ataque())
        if P.hp <= 0:
            print("PEACHY HEAD CAE NUEVAMENTE ANTE EL BIEN.")
            return
        #Nosotros recibimos daño
        H.recibir_dano(P.ataque(P.fuerza))
        if H.hp <= 0:
            print("PEACHY HEAD SALE NUEVAMENTE VICTORIOSO. GLORIA A PEACHY HEAD.")
            return

    print("Ambos contrincantes estan cansados y dejaran su duelo a muerte para la proxima")

batalla(RONDAS)