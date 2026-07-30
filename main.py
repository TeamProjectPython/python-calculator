import customtkinter as ctk
from calculator_ui import AdvancedCalculatorUI


def main():
    # CustomTkinter ana penceresini oluştur
    root = ctk.CTk()

    # Uygulama modülünü çalıştır
    app = AdvancedCalculatorUI(root)

    # Arayüz döngüsünü başlat
    root.mainloop()


if __name__ == "__main__":
    main()