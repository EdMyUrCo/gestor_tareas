import json
import os

ARCHIVO = "tareas.json"

def cargar_tareas():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as f:
            return json.load(f)
    return []

def guardar_tareas(tareas):
    with open(ARCHIVO, "w") as f:
        json.dump(tareas, f, indent=4)

def mostrar_tareas(tareas):
    if not tareas:
        print("\n📭 No hay tareas pendientes.")
        return
    print("\n📋 Lista de tareas:")
    for i, tarea in enumerate(tareas, start=1):
        estado = "✅" if tarea["completada"] else "❌"
        print(f"{i}. {tarea['titulo']} [{estado}]")

def agregar_tarea(tareas):
    titulo = input("\n🆕 Escribe el título de la tarea: ")
    tareas.append({"titulo": titulo, "completada": False})
    guardar_tareas(tareas)
    print("✅ Tarea agregada correctamente.")

def completar_tarea(tareas):
    mostrar_tareas(tareas)
    try:
        num = int(input("\nNúmero de tarea completada: ")) - 1
        tareas[num]["completada"] = True
        guardar_tareas(tareas)
        print("🎯 Tarea marcada como completada.")
    except (ValueError, IndexError):
        print("⚠️ Número inválido.")

def eliminar_tarea(tareas):
    mostrar_tareas(tareas)
    try:
        num = int(input("\nNúmero de tarea a eliminar: ")) - 1
        tarea_eliminada = tareas.pop(num)
        guardar_tareas(tareas)
        print(f"🗑️ Se eliminó la tarea: {tarea_eliminada['titulo']}")
    except (ValueError, IndexError):
        print("⚠️ Número inválido.")

def menu():
    tareas = cargar_tareas()
    while True:
        print("\n=== 🧠 GESTOR DE TAREAS ===")
        print("1️⃣  Ver tareas")
        print("2️⃣  Agregar tarea")
        print("3️⃣  Completar tarea")
        print("4️⃣  Eliminar tarea")
        print("5️⃣  Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            mostrar_tareas(tareas)
        elif opcion == "2":
            agregar_tarea(tareas)
        elif opcion == "3":
            completar_tarea(tareas)
        elif opcion == "4":
            eliminar_tarea(tareas)
        elif opcion == "5":
            print("👋 Hasta luego, Myle.")
            break
        else:
            print("❌ Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    menu()
