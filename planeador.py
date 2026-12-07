import csv
from datetime import date, timedelta

hoje = date.today ()

with open ("dados/calendario.csv", encoding="utf-8") as ficheiro :
    leitor = csv.DictReader(ficheiro)
    aulas = list(leitor)

print("Total de sessões no calendário:", len(aulas))

##for aula in aulas:
 ##   data_aula = date.fromisoformat(aula["data"])
  ##  if data_aula >=  hoje :
   ##     print("Próxima sessão:", aula["data"], "(" + aula["dia_semana"] + ")")
    ##    print(aula["uc"], "-", aula["nome_uc"])
     ##   print(aula["sessao"])
       ## break
print()
print("Próximas sessões: ")

contador = 0

for aula in aulas:
    data_aula = date.fromisoformat(aula["data"])
    if data_aula >= hoje:
        print(aula["data"], "(" + aula["dia_semana"] + ")", "-", aula["uc"], aula["nome_uc"], "-", aula["sessao"])
        contador = contador + 1
        if contador ==5:
            break        