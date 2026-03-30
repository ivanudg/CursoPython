import datetime as dt
from datetime import datetime, date

mi_hora = dt.time(17, 35, 50, 1500)
print(type(mi_hora))
print(mi_hora)
print(mi_hora.minute)

m = datetime.today()
m = m.minute
print(m)

mi_dia = dt.date(2025, 10, 17)
print(mi_dia)
print(mi_dia.ctime())
print(mi_dia)
print(dt.date.today())

mi_fecha2 = datetime(2025, 5, 15, 22, 10, 15, 2500)
print(mi_fecha2)
mi_fecha2 = mi_fecha2.replace(month=11)
print(mi_fecha2)

nacimiento = date(1995, 3, 5)
defuncion = date(2095, 6, 19)
vida = defuncion - nacimiento
print(vida.days)

despierta = datetime(2022, 10, 5, 7, 30)
duerme = datetime(2022, 10, 5, 23, 45)
vigilia = duerme - despierta
print(vigilia)
print(vigilia.seconds)


hoy = date.today()
print(hoy)