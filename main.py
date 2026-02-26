import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("\nBelum ada tugas.")
        return
    print("\nDaftar Tugas:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

def add_task(tasks):
    task = input("Masukkan tugas baru: ")
    tasks.append(task)
    save_tasks(tasks)
    print("Tugas berhasil ditambahkan!")

def delete_task(tasks):
    show_tasks(tasks)
    try:
        task_number = int(input("Masukkan nomor tugas yang ingin dihapus: "))
        if 1 <= task_number <= len(tasks):
            removed = tasks.pop(task_number - 1)
            save_tasks(tasks)
            print(f"Tugas '{removed}' berhasil dihapus!")
        else:
            print("Nomor tidak valid.")
    except ValueError:
        print("Masukkan angka yang valid.")

def main():
    tasks = load_tasks()

    while True:
        print("\n=== TO-DO LIST APP ===")
        print("1. Lihat Tugas")
        print("2. Tambah Tugas")
        print("3. Hapus Tugas")
        print("4. Keluar")

        choice = input("Pilih menu (1-4): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
