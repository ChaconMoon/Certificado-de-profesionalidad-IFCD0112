if __name__ == "__main__":

    personas = [
        {"nombre": "Alex", "edad": 14},
        {"nombre": "Maria", "edad": 16},
        {"nombre": "Valeria", "edad": 18},
    ]
    for persona in personas:
        if persona["edad"] >= 16:
            print(f"{persona["nombre"]} puede pasar a la discoteca")
            if persona["edad"] >= 18:
                print("Y puede beber alcohol")
            else:
                print("pero no puede beber alcohol")
        else:
            print(f"{persona["nombre"]} es muy joven para pasar a una discoteca")
        print("\n")
