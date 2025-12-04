import random
import main

def start():
    while True: # Membuat loop agar user bisa input ulang.
            bentuk_goa = "|_|"
            goa_kosong = [bentuk_goa] * 4 #goa yang tetep kosong
            
            cuypy_position = random.randint(1, 4)
            
            goa = goa_kosong.copy() #goa untuk cuypy berada #syntax copy untuk memutus hubungan dengan goa_kosong dan menjadikannya variabel yang orpginal
            goa[cuypy_position - 1] = "|0_0|"

            goa_kosong = ' '.join(goa_kosong)
            goa = ' '.join(goa)


            print(f"Coba Perhatikan Nama GOA di bawah ini!!!!!\n\n{goa_kosong}\n\n")
                
            pilihan_user = int(input("Menurut kamu di goa nomor berapa CUYPY berada? [1 / 2 / 3 / 4]: "))
            
            if pilihan_user == cuypy_position:
                print(f"\n{goa}\n\nSelamat kamu menang!.")
            else:
                print(f"{goa}, Kamu kalah cuypy bukan berada di posisi itu.")
            
            play_again = input("\n\nAPAKAH INGIN MELANJUTKAN GAMENYA LAGI? [y/n]: ")
            if play_again == "n":
                main.menu()

if __name__ == '__main__':
    start()