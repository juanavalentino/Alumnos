import csv

def promedios (nombre_archivo):
    with open (nombre_archivo) as file:
        csvreaders = csv.reader(file)
        next(csvreaders)
        res:list[tuple[str,int]] = []
        for row in csvreaders:
            alumno = row[0]
            notas = [int(n) for n in row[2].split(';')]
            prom = calcular_promedios(notas)
            res.append((alumno,prom))
    return res

def calcular_promedios(notas:list[int]) -> int:
    sumatoria:int = 0
    res:int = 0
    for n in notas:
        sumatoria = sumatoria + n
    res = sumatoria / len(notas)
    return res

if __name__ == "__main__":
    resultado = promedios('alumnos.csv')
    if len(resultado) == 0:
        print (f'no hay alumnos inscriptos a la materia')
    else:
        print(f'estos son los promedios de los alumnos\n', resultado)
        