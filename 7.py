class Material:
    def __init__(self, ID, titulo, autor, anioPublicacion):
        self.ID = ID
        self.titulo = titulo
        self.autor = autor
        self.anioPublicacion = anioPublicacion

    def visualizar(self):
        print(f"[Material]")
        print(f"ID: {self.ID}")
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Año de Publicación: {self.anioPublicacion}")

class Revista(Material):
    def __init__(self, ID, titulo, autor, anioPublicacion, periodicidad, ISSN):
        super().__init__(ID, titulo, autor, anioPublicacion)
        self.periodicidad = periodicidad
        self.ISSN = ISSN

    def visualizar(self):
        print(f"[Revista]")
        print(f"Título: {self.titulo} ({self.anioPublicacion})")
        print(f"Autor: {self.autor}")
        print(f"Periodicidad: {self.periodicidad}")
        print(f"ISSN: {self.ISSN}")

# Ejemplo de polimorfismo
material1 = Material(1, "Enciclopedia", "Varios", 2010)
revista1 = Revista(2, "National Geographic", "Varios", 2023, "Mensual", "1234-5678")

# Lista de objetos de tipo Material y Revista
coleccion = [material1, revista1]

for item in coleccion:
    item.visualizar()  # Se llama la versión correcta según el tipo de objeto
    print("-" * 40)