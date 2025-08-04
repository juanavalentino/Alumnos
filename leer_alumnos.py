import csv

def lista_alumnos (nombre_archivo):

    with open (nombre_archivo) as file:
        csvreader = csv.reader(file)
        next(csvreader)
        alumnos: list[str] = []
        for row in csvreader:
            alumno= row[0]
            alumnos.append(alumno)
        return alumnos

if __name__ == "__main__":
    resultado = lista_alumnos('alumnos.csv')
    if len(resultado) == 0:
        print (f'no hay alumnos inscriptos a la materia')
    else:
        print(f'esta es la lista de alumnos\n')
        for persona in resultado:
            print(f'• {persona.strip()}')