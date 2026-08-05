class location:
    def __init__(self, pomieszczenie: str, pientro: int, opis: str):
        self.pomieszczenie=pomieszczenie
        self.pientro=pientro
        self.opis=opis

lokalizacja_router=location(
    pomieszczenie="Salon",
    pientro=0,
    opis="Szafka RTV przy telewizorze, główne połączenie internetu"
)

lokalizacja_switch = location(
    pomieszczenie="Szafa sieciowa",
    pientro=0,
    opis="Szafka rack przy wejściu, rozdział kabli Ethernet"
)

lokalizacja_access_point = location(
    pomieszczenie="Korytarz",
    pientro=1,
    opis="Zamontowany na ścianie, centralny punkt Wi-Fi"
)

lokalizacja_laptop = location(
    pomieszczenie="Biuro",
    pientro=1,
    opis="Biurko komputerowe przy monitorze"
)

lokalizacja_telefon = location(
    pomieszczenie="Sypialnia",
    pientro=1,
    opis="Ładowarka przy łóżku"
)

lokalizacja_drukarka = location(
    pomieszczenie="Biuro",
    pientro=1,
    opis="Półka obok biurka komputerowego"
)

lokalizacja_tv = location(
    pomieszczenie="Salon",
    pientro=0,
    opis="Ściana naprzeciwko kanapy"
)