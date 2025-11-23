class Node:
    def __init__(self, data, nxt=None):
        self.data = data
        self.next = nxt

# Libro
class Libro:
    def __init__(self, codigo, titulo, autor, anio, estado="Disponible"):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.estado = estado

    def __str__(self):
        return f"{self.codigo} | {self.titulo} | {self.autor} | {self.anio} | {self.estado}"

# Lista enlazada CRUD

class ListaLibros:
    def __init__(self):
        self.head = None

    # CREAR
    def agregar(self, libro):
        self.head = Node(libro, self.head)
        print(" Libro agregado.")

    # LEER / BUSCAR
    def buscar(self, codigo):
        aux = self.head
        while aux:
            if aux.data.codigo == codigo:
                return aux.data
            aux = aux.next
        return None

    # MOSTRAR TODOS
    def listar(self):
        aux = self.head
        if not aux:
            print(" No hay libros.")
            return
        print("\n LISTA DE LIBROS")
        while aux:
            print(aux.data)
            aux = aux.next

    # ACTUALIZAR
    def actualizar(self, codigo):
        libro = self.buscar(codigo)
        if not libro:
            print(" Libro no encontrado.")
            return

        nuevo_titulo = input("Nuevo título: ")
        nuevo_autor = input("Nuevo autor: ")
        nuevo_anio = input("Nuevo año: ")

        libro.titulo = nuevo_titulo
        libro.autor = nuevo_autor
        libro.anio = nuevo_anio
        print(" Libro actualizado.")

    # ELIMINAR
    def eliminar(self, codigo):
        if not self.head:
            print(" Lista vacía.")
            return

        # eliminar primero
        if self.head.data.codigo == codigo:
            self.head = self.head.next
            print(" Libro eliminado.")
            return

        # eliminar intermedio
        aux = self.head
        while aux.next:
            if aux.next.data.codigo == codigo:
                aux.next = aux.next.next
                print(" Libro eliminado.")
                return
            aux = aux.next
        print(" Libro no encontrado.")

# MENÚ PRINCIPAL

lista = ListaLibros()

while True:
    print("\n=== MENÚ BIBLIOTECA ===")
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Actualizar libro")
    print("4. Eliminar libro")
    print("5. Listar libros")
    print("0. Salir")

    op = input("Opción: ")

    if op == "1":
        c = input("Código: ")
        t = input("Título: ")
        a = input("Autor: ")
        an = input("Año: ")
        lista.agregar(Libro(c, t, a, an))

    elif op == "2":
        c = input("Código a buscar: ")
        libro = lista.buscar(c)
        print(libro if libro else " Libro no encontrado")

    elif op == "3":
        c = input("Código a actualizar: ")
        lista.actualizar(c)

    elif op == "4":
        c = input("Código a eliminar: ")
        lista.eliminar(c)

    elif op == "5":
        lista.listar()

    elif op == "0":
        print(" Saliendo del sistema...")
        break

    else:
        print(" Opción inválida.")