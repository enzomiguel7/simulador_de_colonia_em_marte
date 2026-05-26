import random

class Colony:
    MAXIMUM_CAPACITY = 100

    def __init__(self):
        self.energy = 10
        self.consumption = 0
        self.energyReserve = 0
        self.weather = self.define_weather()
        self.systems = []

    def update_consumption(self):
        self.consumption = sum(
            system.consumption
            for system in self.systems
            if system.is_on
        )
    def define_weather(self):
        sunny = random.choice([True, False])

        if sunny:
            windspeed = random.randint(5, 10)
        else:
            windspeed = random.randint(20, 60)

        return {
            "sunny": sunny,
            "windSpeed": windspeed
        }


class EnergySystems:
    def __init__(self):
        self.powerGenerated = 0
        self.energySource = "Indefinido"


class SolarGenerator(EnergySystems):
    def __init__(self):
        super().__init__()
        self.energySource = "Solar"

    def GenerateEnergy(self, host: Colony, is_sunny):
        if is_sunny:
            self.powerGenerated += 10
            print("GERADOR SOLAR: +10 de energia solar")

            if host.energy + 10 >= host.MAXIMUM_CAPACITY:
                rest = host.energy + 10 - host.MAXIMUM_CAPACITY
                host.energyReserve += rest
                host.energy += 10 - rest
            else:
                host.energy += 10

        else:
            print("GERADOR SOLAR: Sem luz solar disponível")


class WindGenerator(EnergySystems):
    def __init__(self):
        super().__init__()
        self.energySource = "Wind"

        self.historical_wind = [5, 8, 10, 12, 15]
        self.historical_energy = [10, 18, 23, 27, 34]

        self.coef = 0
        self.intercept = 0

        self._train()

    def _train(self):
        n = len(self.historical_wind)

        mean_w = sum(self.historical_wind) / n
        mean_e = sum(self.historical_energy) / n

        numerador = sum(
            (self.historical_wind[i] - mean_w)
            * (self.historical_energy[i] - mean_e)
            for i in range(n)
        )

        denominador = sum(
            (self.historical_wind[i] - mean_w) ** 2
            for i in range(n)
        )

        self.coef = numerador / denominador
        self.intercept = mean_e - self.coef * mean_w

    def GenerateEnergy(self, host: Colony, wind_speed):
        generated = round(self.coef * wind_speed + self.intercept)

        self.powerGenerated += generated

        print(
            f"GERADOR EÓLICO: +{generated} "
            f"da energia do vento (velocidade: {wind_speed})"
        )

        if host.energy + generated >= host.MAXIMUM_CAPACITY:
            excess = (
                (host.energy + generated)
                - host.MAXIMUM_CAPACITY
            )

            host.energy = host.MAXIMUM_CAPACITY
            host.energyReserve += excess

        else:
            host.energy += generated





class ColonySystems:
    def __init__(self, name, consumption, priority):
        self.name = name
        self.is_on = True
        self.consumption = consumption
        self.priority = priority

    def Run(self, host):
        if self.is_on:
            if host.energy >= self.consumption:
                print(f"{self.name}: Ligado")
                print(f"{self.name}: Consumo de energia: {self.consumption}")
                host.energy -= self.consumption
            else:
                print(f"{self.name}: Energia insuficiente, desligando...")
                self.is_on = False
        else:
            print(f"{self.name}: Desligado")

    def turn_off(self):
        self.is_on = False


class LightingSystem(ColonySystems):
    def __init__(self):
        super().__init__(
            name="SISTEMAS DE ILUMINAÇÃO",
            consumption=15,
            priority=3
        )


class AtmosphereManager(ColonySystems):
    def __init__(self):
        super().__init__(
            name="GERENCIADOR DE ATMOSFERA",
            consumption=15,
            priority=1
        )


class RadiationManager(ColonySystems):
    def __init__(self):
        super().__init__(
            name="GERENCIADOR DE RADIAÇÃO",
            consumption=20,
            priority=2
        )


class EmergencySystems(ColonySystems):
    def __init__(self):
        super().__init__(
            name="SISTEMAS DE EMERGÊNCIA",
            consumption=5,
            priority=1
        )


class EnergyManager:
    def __init__(self, host: Colony):
        self.host = host

    def Run(self):
        print("[FASE 2: GERENCIAMENTO DE ENERGIA]")
        
        sistemas_ordenados = sorted(self.host.systems, key=lambda s: s.priority, reverse=True)
        
        for system in sistemas_ordenados:
            self.host.update_consumption()
            if self.host.consumption > self.host.energy and system.is_on:
                print(f"-> GERENCIADOR: [CORTE] Desligando preventivamente: {system.name}")
                system.turn_off()
                
        self.host.update_consumption()


colonia = Colony()
solar = SolarGenerator()
eólico = WindGenerator()
manager = EnergyManager(colonia)  

colonia.systems = [
    AtmosphereManager(),
    EmergencySystems(),
    RadiationManager(),
    LightingSystem()
]

turno = 1

while True:
    for sistema in colonia.systems:
        sistema.is_on = True
    colonia.update_consumption()

    print("\n" + "="*50)
    print(f"         COLÔNIA INTELIGENTE - TURNO {turno}")
    print("="*50)
    print(f"Clima: {'Ensolarado ☀️' if colonia.weather['sunny'] else 'Nublado ☁️'} | Vento: {colonia.weather['windSpeed']} km/h")
    print(f"Bateria Inicial do Turno: {colonia.energy:.1f}/{colonia.MAXIMUM_CAPACITY} MWh | Reserva: {colonia.energyReserve:.1f} MWh")
    print(f"Demanda de Consumo Inicial: {colonia.consumption} MWh")
    print("-" * 50)

    print("[FASE 1: GERAÇÃO]")
    solar.GenerateEnergy(colonia, colonia.weather["sunny"])
    eólico.GenerateEnergy(colonia, colonia.weather["windSpeed"])
    print(f"Bateria após carga dos geradores: {colonia.energy:.1f} MWh")
    print("-" * 50)

    manager.Run()
    print(f"Consumo ajustado pelo gerenciador: {colonia.consumption} MWh")
    print("-" * 50)

    print("[FASE 3: CONSUMO DOS SUBSISTEMAS]")
    for sistema in colonia.systems:
        sistema.Run(colonia)
    print("="*50)

    opcao = input("\nPressione [ENTER] para o próximo turno ou digite 'sair': ").strip().lower()
    if opcao == 'sair':
        print("Simulação encerrada.")
        break

    turno += 1
    colonia.weather = colonia.define_weather()