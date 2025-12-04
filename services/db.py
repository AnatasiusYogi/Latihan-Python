import mysql.connector

db = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '',
    database = 'warung_mini'
)

def insert_item(kode_barang, nama_barang, harga_barang, stok_barang):
    cursor = db.cursor()
    cursor.execute("INSERT INTO tabel_barang (kode_barang, nama_barang, harga_barang, stok_barang) VALUES(%s, %s, %s, %s)", (kode_barang, nama_barang, harga_barang, stok_barang))
    db.commit()
    cursor.rowcount
    
    if cursor.rowcount > 0:
        print("\nData Berhasil Dimasukan\n")
    else:
        print("\nData Gagal di insert\n")
        
def fetch_item():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tabel_barang")
    return cursor.fetchall()
    