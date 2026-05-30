import csv
import os

# ========================================
# CLIENT & PAYMENTS MANAGER
# ========================================

folder = os.path.dirname(__file__)

clients_file = os.path.join(folder, "clients.csv")
payments_file = os.path.join(folder, "payments.csv")


# ========================================
# INIT FILES
# ========================================

def initialize_files():

    if not os.path.exists(clients_file):
        with open(clients_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Nombre", "Email", "Estado"])

    if not os.path.exists(payments_file):
        with open(payments_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID_Cliente", "Monto", "Fecha"])


# ========================================
# CLIENT FUNCTIONS
# ========================================

def add_client():

    clients = get_clients()

    client_id = str(len(clients) + 1)

    name = input("Nombre del cliente: ")
    email = input("Email: ")
    status = input("Estado (Active/Inactive): ")

    with open(clients_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([client_id, name, email, status])

    print("\n✅ Cliente registrado correctamente.\n")


def get_clients():

    clients = []

    try:
        with open(clients_file, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                clients.append(row)

    except FileNotFoundError:
        pass

    return clients


def view_clients():

    clients = get_clients()

    if not clients:
        print("\n⚠️ No hay clientes registrados.\n")
        return

    print("\n👤 LISTA DE CLIENTES\n")

    for client in clients:
        print(
            f"ID: {client['ID']} | "
            f"{client['Nombre']} | "
            f"{client['Email']} | "
            f"{client['Estado']}"
        )


def search_client():

    clients = get_clients()

    search = input(
        "Nombre o email a buscar: "
    ).lower()

    found = False

    for client in clients:

        if (
            search in client["Nombre"].lower()
            or search in client["Email"].lower()
        ):

            print(
                f"\nID: {client['ID']} | "
                f"{client['Nombre']} | "
                f"{client['Email']} | "
                f"{client['Estado']}"
            )

            found = True

    if not found:
        print("\n❌ Cliente no encontrado.\n")


def edit_client():

    clients = get_clients()

    client_id = input(
        "ID del cliente a editar: "
    )

    found = False

    for client in clients:

        if client["ID"] == client_id:

            print(
                "\nDeja vacío para mantener el valor actual.\n"
            )

            name = input(
                f"Nombre ({client['Nombre']}): "
            )

            email = input(
                f"Email ({client['Email']}): "
            )

            status = input(
                f"Estado ({client['Estado']}): "
            )

            if name:
                client["Nombre"] = name

            if email:
                client["Email"] = email

            if status:
                client["Estado"] = status

            found = True
            break

    if found:

        with open(
            clients_file,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "ID",
                    "Nombre",
                    "Email",
                    "Estado"
                ]
            )

            writer.writeheader()
            writer.writerows(clients)

        print("\n✅ Cliente actualizado.\n")

    else:
        print("\n❌ Cliente no encontrado.\n")


def filter_clients_by_status():

    clients = get_clients()

    status = input(
        "Estado a filtrar (Active/Inactive): "
    ).lower()

    found = False

    print("\n🔎 RESULTADOS\n")

    for client in clients:

        if client["Estado"].lower() == status:

            print(
                f"{client['ID']} | "
                f"{client['Nombre']} | "
                f"{client['Estado']}"
            )

            found = True

    if not found:
        print("\n⚠️ No se encontraron clientes.\n")


# ========================================
# PAYMENT FUNCTIONS
# ========================================

def add_payment():

    client_id = input("ID del cliente: ")

    try:
        amount = float(
            input("Monto del pago: ")
        )

    except ValueError:
        print(
            "\n❌ Debes ingresar un número válido.\n"
        )
        return

    date = input("Fecha (dd/mm/aaaa): ")

    with open(
        payments_file,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow([
            client_id,
            amount,
            date
        ])

    print(
        "\n💰 Pago registrado correctamente.\n"
    )


def view_payments():

    try:

        with open(
            payments_file,
            "r",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            print("\n💰 LISTA DE PAGOS\n")

            for payment in reader:

                print(
                    f"Cliente {payment['ID_Cliente']} | "
                    f"${payment['Monto']} | "
                    f"{payment['Fecha']}"
                )

    except FileNotFoundError:

        print(
            "\n⚠️ No hay pagos registrados.\n"
        )


def calculate_income():

    total = 0

    try:

        with open(
            payments_file,
            "r",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for payment in reader:
                total += float(
                    payment["Monto"]
                )

        print(
            f"\n📊 Ingresos totales: "
            f"${total:,.2f}\n"
        )

    except FileNotFoundError:

        print(
            "\n⚠️ No hay pagos registrados.\n"
        )


# ========================================
# MENU
# ========================================

def menu():

    initialize_files()

    while True:

        print("\n========== CPM SYSTEM ==========")
        print("1. Registrar cliente")
        print("2. Ver clientes")
        print("3. Buscar cliente")
        print("4. Editar cliente")
        print("5. Filtrar clientes por estado")
        print("6. Registrar pago")
        print("7. Ver pagos")
        print("8. Calcular ingresos")
        print("9. Salir")

        option = input(
            "\nSelecciona una opción: "
        )

        if option == "1":
            add_client()

        elif option == "2":
            view_clients()

        elif option == "3":
            search_client()

        elif option == "4":
            edit_client()

        elif option == "5":
            filter_clients_by_status()

        elif option == "6":
            add_payment()

        elif option == "7":
            view_payments()

        elif option == "8":
            calculate_income()

        elif option == "9":
            print(
                "\n👋 Programa finalizado."
            )
            break

        else:
            print(
                "\n❌ Opción inválida.\n"
            )


if __name__ == "__main__":
    menu()