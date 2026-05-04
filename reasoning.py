import pandas as pd

# FUZZIFICATION 
def servis_kurang(x):
    if x <= 40: return 1
    elif 40 < x < 60: return (60 - x) / (60 - 40)
    else: return 0

def servis_cukup(x): 
    if 40 < x <= 60: return (x - 40) / (60 - 40)
    elif 60 < x <= 80: return 1
    elif 80 < x < 90: return (90 - x) / (90 - 80)
    else: return 0

def servis_bagus(x): 
    if x <= 80: return 0
    elif 80 < x < 95: return (x - 80) / (95 - 80)
    else: return 1

def harga_murah(x):
    if x <= 30000: return 1
    elif 30000 < x < 40000: return (40000 - x) / (40000 - 30000)
    else: return 0

def harga_menengah(x):
    if 35000 < x <= 45000: return (x - 35000) / (45000 - 35000)
    elif 45000 < x < 50000: return (50000 - x) / (50000 - 45000)
    else: return 0

def harga_mahal(x):
    if x <= 45000: return 0
    elif 45000 < x < 55000: return (x - 45000) / (55000 - 45000)
    else: return 1

# INFERENCE (Aturan Fuzzy)
def inference(servis_kurang, servis_cukup, servis_bagus, harga_murah, harga_menengah, harga_mahal):
    tinggi = []
    rendah = []
    
    tinggi.append(min(servis_bagus, harga_murah))  
    tinggi.append(min(servis_bagus, harga_menengah))  
    tinggi.append(min(servis_cukup, harga_murah))   
    
    rendah.append(min(servis_kurang, harga_mahal))
    rendah.append(min(servis_kurang, harga_menengah))
    rendah.append(min(servis_cukup, harga_mahal))
    rendah.append(min(servis_kurang, harga_murah))
    
    skor_tinggi = max(tinggi) if tinggi else 0
    skor_rendah = max(rendah) if rendah else 0
    
    return skor_rendah, skor_tinggi

# DEFUZZIFICATION 
def defuzzification(rendah, tinggi):
    return ((rendah * 40) + (tinggi * 90)) / (rendah + tinggi + 1e-10)

# MAIN
def main():
    try:
        data = pd.read_excel('restoran.xlsx')
        results = []
        for index, row in data.iterrows():
            id_restoran = row['id Pelanggan'] 
            servis = row['Pelayanan'] 
            harga = row['harga']  
            
            # Fuzzifikasi 
            s1 = servis_kurang(servis)
            s2 = servis_cukup(servis)
            s3 = servis_bagus(servis)
            
            h1 = harga_murah(harga)
            h2 = harga_menengah(harga)
            h3 = harga_mahal(harga)
            
            # Inferensi
            n_rendah, n_tinggi = inference(s1, s2, s3, h1, h2, h3)
            
            # Defuzzifikasi
            skor = defuzzification(n_rendah, n_tinggi)
            
            results.append({
                'id Pelanggan': id_restoran,
                'Pelayanan': servis,
                'harga': harga,
                'skor': skor
            })
            
        results.sort(key=lambda x: x['skor'], reverse=True)
        top5 = results[:5]
        tabel_top5 = pd.DataFrame(top5)
        
        print("5 RESTORAN TERBAIK BANDUNG :")
        print(tabel_top5.to_string(index=False))
        
        tabel_top5.to_excel('peringkat.xlsx', index=False)
        print("\nBerhasil membuat & menyimpan file 'peringkat.xlsx' !")

    except Exception as e:
        print(f"ERROR! : {e}")

if __name__ == "__main__":
    main()