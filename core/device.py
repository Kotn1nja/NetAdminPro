from core.location import location

class Device:
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: location, typ_urzadzenia: str, system: str, data_dodania: str ):
        self.name = name
        self.ip = ip
        self.status = status
        self.mac=mac
        self.producent=producent
        self.lokalizacja=lokalizacja
        self.typ_urzadzenia=typ_urzadzenia
        self.system=system
        self.data_dodania=data_dodania

    def show_info(self):
        print(f"nazwa: {self.name}")
        print(f"IP: {self.ip}")
        print(f"status: {self.status}")
        print(f"mac: {self.mac}")
        print(f"producent: {self.producent}")
        print(f"pomieszczenie: {self.lokalizacja.pomieszczenie}")
        print(f"piętro: {self.lokalizacja.pientro}")
        print(f"opis: {self.lokalizacja.opis}")
        print(f"typ urządzenia: {self.typ_urzadzenia}")
        print(f"system: {self.system}")
        print(f"data dodania: {self.data_dodania}")
   
    def ustaw_online(self):
        self.status = True
    def ustaw_offline(self):
        self.status = False


class Router(Device):
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, firmware: str, liczba_portow: int ):

        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania)
        
        self.firmware=firmware
        self.liczba_portow=liczba_portow

    def show_info(self):
        super().show_info()
        print(f"Firmware: {self.firmware}")
        print(f"Liczba portów: {self.liczba_portow}")    

class Computer(Device):
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, urzytkownik: str, ram: str):

        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania)

        self.urzytkownik=urzytkownik
        self.ram=ram

    def show_info(self):
        super().show_info()
        print(f"Urzytkownik: {self.urzytkownik}")
        print(f"RAM: {self.ram}")

class Phone(Device):
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, numer_telefonu: str, poziom_bateri: int):
        
        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania)
        self.numer_telefonu=numer_telefonu
        self.poziom_bateri=poziom_bateri

    def show_info(self):
        super().show_info()
        print(f"Numer telefonu: {self.numer_telefonu}")
        print(f"Poziom bateri: {self. poziom_bateri}")

class Printer(Device):
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, poziom_tuszu: str, liczba_stron: str):

        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania)
        self.poziom_tuszu=poziom_tuszu
        self.liczba_stron=liczba_stron

    def show_info(self):
        super().show_info()
        print(f"Poziom tuszu: {self.poziom_tuszu}")
        print(f"Liczba stron: {self.liczba_stron}")

class TV(Device):
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, glosnosc: int, rozdzielczosc: str):

        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania)
        self.glosnosc=glosnosc
        self.rozdzielczosc=rozdzielczosc

    def show_info(self):
        super().show_info()
        print(f"Głośność: {self.glosnosc}")
        print(f"Rozdzielczość: {self.rozdzielczosc}")


class AccessPoint(Device):
    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, ssid: str, pasmo: str):

        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania)
        self.ssid=ssid
        self.pasmo=pasmo

    def show_info(self):
        super().show_info()
        print(f"SSID: {self.ssid}")
        print(f"Pasmo: {self.pasmo}")

class Switch(Device):

    def __init__(self, name: str, ip: str, status: bool, mac: str, producent: str, lokalizacja: str, typ_urzadzenia: str, system: str, data_dodania: str, liczba_portow: int, poe: bool):

        super().__init__(name, ip, status, mac, producent, lokalizacja, typ_urzadzenia, system, data_dodania) 

        self.liczba_portow=liczba_portow
        self.poe=poe

    def show_info(self):
        super().show_info()
        print(f"Liczba portów: {self.liczba_portow}")
        print(f"PoE: {self.poe}")