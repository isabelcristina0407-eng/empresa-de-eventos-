# ── Constantes ──
PRECIO_CUMPLE = 200000
PRECIO_GRADO = 350000
PRECIO_EMPRESARIAL = 500000

PRECIO_DJ = 150000
PRECIO_FOTO = 120000
PRECIO_DECO = 80000
PRECIO_MESERO = 25000

IVA = 0.19

# ── Variables globales ──
servicios_elegidos = []
tipo_evento = 0
num_invitados = 0
nombre_evento = ""
cliente = ""
fecha = ""
descuento_valor = 0
precio_base = 0


# ── Función 1 ──
def calcular_costo_evento(tipo, invitados):
    if tipo == 1:
        precio = PRECIO_CUMPLE
        nombre = "Cumpleaños"
    elif tipo == 2:
        precio = PRECIO_GRADO
        nombre = "Grado"
    else:
        precio = PRECIO_EMPRESARIAL
        nombre = "Empresarial"

    if invitados >= 100:
        descuento = precio * 0.20
    elif invitados >= 50:
        descuento = precio * 0.10
    else:
        descuento = 0

    return precio, descuento, nombre


# ── Función 2 ──
def calcular_servicios(servicios, invitados):
    total = 0
    for s in servicios:
        if s == "DJ":
            total += PRECIO_DJ
        elif s == "Fotografía":
            total += PRECIO_FOTO
        elif s == "Decoración":
            total += PRECIO_DECO
        elif s == "Meseros":
            total += PRECIO_MESERO * invitados
    return total


# ── Función 3 ──
def generar_cotizacion(cliente, fecha, evento, invitados, precio, descuento, servicios):
    total_servicios = calcular_servicios(servicios, invitados)
    subtotal = (precio - descuento) + total_servicios
    iva = subtotal * IVA
    total = subtotal + iva

    print("\n" + "="*42)
    print("      COTIZACIÓN - FIESTAPYTHON")
    print("="*42)
    print(f"Cliente: {cliente}")
    print(f"Fecha: {fecha}")
    print("-"*42)
    print(f"Evento: {evento} ({invitados} invitados)")
    print(f"Precio base:                     ${precio}")
    print(f"Descuento:                      -${int(descuento)}")
    print("-"*42)

    print("SERVICIOS:")
    for s in servicios:
        if s == "DJ":
            print(f"  DJ:                             ${PRECIO_DJ}")
        elif s == "Fotografía":
            print(f"  Fotografía:                     ${PRECIO_FOTO}")
        elif s == "Decoración":
            print(f"  Decoración:                     ${PRECIO_DECO}")
        elif s == "Meseros":
            print(f"  Meseros:                        ${PRECIO_MESERO} x {invitados}")

    print("-"*42)
    print(f"Subtotal:                         ${int(subtotal)}")
    print(f"IVA 19%:                          ${int(iva)}")
    print("-"*42)
    print(f"TOTAL:                            ${int(total)}")
    print("="*42)


# ── Programa principal ──
print("🎉 BIENVENIDO A FIESTAPYTHON 🎉")

cliente = input("Nombre del cliente: ")
fecha = input("Fecha del evento: ")

opcion = 0

while opcion != 4:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Configurar evento")
    print("2. Agregar servicios")
    print("3. Ver cotización")
    print("4. Salir")

    opcion = int(input("Elige una opción: "))

    # ── Opción 1 ──
    if opcion == 1:
        print("\n--- TIPO DE EVENTO ---")
        print("1. Cumpleaños ($200000)")
        print("2. Grado ($350000)")
        print("3. Empresarial ($500000)")

        tipo_evento = int(input("Elige: "))
        num_invitados = int(input("¿Cuántos invitados? "))

        if num_invitados <= 0:
            print("Error: invitados deben ser mayores a 0")
            continue

        precio_base, descuento_valor, nombre_evento = calcular_costo_evento(
            tipo_evento, num_invitados
        )

        print(f"Evento: {nombre_evento} | {num_invitados} invitados")

    # ── Opción 2 ──
    elif opcion == 2:
        while True:
            print("\n--- SERVICIOS ---")
            print("1. DJ ($150000)")
            print("2. Fotografía ($120000)")
            print("3. Decoración ($80000)")
            print("4. Meseros ($25000 c/u)")
            print("0. Volver")

            op_serv = int(input("Elige: "))

            if op_serv == 0:
                break

            if op_serv == 1 and "DJ" not in servicios_elegidos:
                servicios_elegidos.append("DJ")
                print("DJ agregado.")
            elif op_serv == 2 and "Fotografía" not in servicios_elegidos:
                servicios_elegidos.append("Fotografía")
                print("Fotografía agregada.")
            elif op_serv == 3 and "Decoración" not in servicios_elegidos:
                servicios_elegidos.append("Decoración")
                print("Decoración agregada.")
            elif op_serv == 4 and "Meseros" not in servicios_elegidos:
                servicios_elegidos.append("Meseros")
                print("Meseros agregados.")
            else:
                print("Servicio ya agregado o inválido.")

    # ── Opción 3 ──
    elif opcion == 3:
        if nombre_evento == "":
            print("Primero configura el evento.")
        else:
            generar_cotizacion(
                cliente,
                fecha,
                nombre_evento,
                num_invitados,
                precio_base,
                descuento_valor,
                servicios_elegidos,
            )

    # ── Opción 4 ──
    elif opcion == 4:
        print("Gracias por usar FiestaPython 🎉")

    else:
        print("Opción inválida")
