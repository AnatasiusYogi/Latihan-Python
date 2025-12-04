import random
from libs import welcome_message

cuypy_position = random.randint(1, 4)

welcome_message("SELAMAT DATANG DI CUYPY V1")

nama_user = input("Masukan nama kamu: ")

while nama_user == "":
    nama_user = input("Isi dulu nama anda: ")


while True: # Membuat loop agar user bisa input ulang.
    #Jadi variabel yang ada diluar while true harus dimasukan lagi kedalam while true kalau tidak, khususnya buat cuy position hanya ke random satu
        bentuk_goa = "|_|"
        goa_kosong = [bentuk_goa] * 4 #goa yang tetep kosong
        goa = goa_kosong.copy() #goa untuk cuypy berada #syntax copy untuk memutus hubungan dengan goa_kosong dan menjadikannya variabel yang orpginal
        goa[cuypy_position - 1] = "|0_0|"

        goa_kosong = ' '.join(goa_kosong)
        goa = ' '.join(goa)


        print(f'''
        Halo Selamat Datang {nama_user}! Coba Perhatikan Nama GOA di bawah ini
        {goa_kosong}
        ''')
            
        pilihan_user = int(input("Menurut kamu di goa nomor berapa CUYPY berada? [1 / 2 / 3 / 4]: "))
        
        if pilihan_user > 4 or pilihan_user < 1:
            pilihan_user = int(input("Hey Pilihannya hanya 1 sampai 4: "))
        
        konfirmasi = input(f"Apakah kamu yakin dengan pilihanmu {pilihan_user}? [y/n]: ").lower()
        
        if konfirmasi == "y":
                    if pilihan_user == cuypy_position:
                        print(f"\n{goa}\n\nSelamat {nama_user} kamu menang!.")
                    else:
                        print(f"{goa}, Kamu kalah cuypy bukan berada di posisi itu.")
        else:
            if konfirmasi == "n":
                print("Program Di hentikan")
                exit()
                
        play_again = input("\n\nAPAKAH INGIN MELANJUTKAN GAMENYA LAGI? [y/n]")
        if play_again == "n":
            break

print("program selesai")
            