from MyLinkedList import LinkedList

lista = LinkedList()
lista.append("A")
lista.append("B")
lista.prepend("Inicio")

print(lista)
print("¿Existe B?", lista.search("B"))
lista.delete("A")
print(lista)
print("Tamaño:", len(lista))
