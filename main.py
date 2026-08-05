from core.device import Device, Router, Switch, Computer, Printer, AccessPoint, Phone, TV
from core.location import location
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
router = Router(
    ip="192.168.1.1",
    name="Orange FunBox 10",
    status=True,
    mac="A4:3D:7E:91:12:01",
    producent="Orange",
    lokalizacja=lokalizacja_router,
    system="OpenWrt",
    data_dodania="2026-08-04",
    firmware="1.2.5",
    liczba_portow=4,
    typ_urzadzenia="Router"
)

accesspoint=AccessPoint(
    name="TP-Link TL-WA1201",
    ip="192.168.1.2",
    status=False,
    mac="4C:5E:0C:11:22:33",
    producent="TP-Link",
    lokalizacja=lokalizacja_access_point,
    typ_urzadzenia="Access Point",
    data_dodania="brak",
    system="TP-Link OS",
    ssid="Dom_WiFi",
    pasmo="5 GHz"
)

switch=Switch(
    name="TP-Link TL-SG108",
    ip="192.168.1.3",
    status=False,
    mac="84:16:F9:AA:BB:CC",
    producent="TP-Link",
    lokalizacja=lokalizacja_switch,
    typ_urzadzenia="Switch",
    system="Firmware TP-Link",
    data_dodania="brak",
    liczba_portow=8,
    poe=False
)

computer=Computer(
    name="Laptop MSI",
    ip="192.168.1.10",
    status=True,
    mac="00:1B:44:11:3A:B7",
    producent="MSI",
    lokalizacja=lokalizacja_laptop,
    typ_urzadzenia="Komputer",
    system="Windows 11 Pro",
    data_dodania="2026-08-04",
    urzytkownik="Kotninja",
    ram="32 GB"
)
phone=Phone(
    name="Samsung Galaxy S24",
    ip="192.168.1.20",
    status=True,
    mac="F8:12:FA:33:22:11",
    producent="Samsung",
    lokalizacja=lokalizacja_telefon,
    typ_urzadzenia="Telefon",
    system="Android 16",
    data_dodania="2026-08-04",
    numer_telefonu="500123456",
    poziom_bateri=87
)
printer=Printer(
    name="HP LaserJet M110w",
    ip="192.168.1.30",
    status=False,
    mac="18:65:90:AB:CD:EF",
    producent="HP",
    lokalizacja=lokalizacja_drukarka,
    typ_urzadzenia="Drukarka",
    system="HP Firmware",
    data_dodania="2026-08-04",
    poziom_tuszu="65%",
    liczba_stron="3420"
)
tv=TV(
    name="Samsung Smart TV",
    ip="192.168.1.40",
    status=True,
    mac="A0:B1:C2:D3:E4:F5",
    producent="Samsung",
    lokalizacja=lokalizacja_tv,
    typ_urzadzenia="Telewizor",
    system="Tizen OS",
    data_dodania="2026-08-04",
    glosnosc=18,
    rozdzielczosc="4K"
)

urzadzenia = [
    router,
    switch,
    computer,
    phone,
    printer,
    tv,
    accesspoint
]

def szukaj_nazwy(urzadzenia,nazwa):
    for element in urzadzenia:
        if element.name == nazwa:
            element.show_info()

def szukaj_ip(urzadzenia,ip):
    for element in urzadzenia:
        if element.ip == ip:
            element.show_info()

def szukaj_mac(urzadzenia,mac):
    for element in urzadzenia:
        if element.mac == mac:
            element.show_info()

nazwa=input("nazwa ")

szukaj_nazwy(urzadzenia, nazwa)

ip=input("ip ")

szukaj_ip(urzadzenia, ip)

mac=input("MAC ")

szukaj_mac(urzadzenia, mac)


router.show_info()