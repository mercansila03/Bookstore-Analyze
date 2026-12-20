def analyze_sales(input_file,output_file):
    kitaplar={}
    with open(input_file,"r",encoding="utf-8") as file:
        for line in file:
            kitap,adet,birim_fiyat=line.strip().split(",")
            adet=int(adet)
            birim_fiyat=int(birim_fiyat)

            if kitap not in kitaplar:
                kitaplar[kitap]=[0,0]
            kitaplar[kitap][0]+=adet
            kitaplar[kitap][1]+=adet*birim_fiyat

    en_sevilen_kitap=None
    en_cok_satilan=-1

    with open(output_file,"w",encoding="utf-8") as file:
        for kitap in sorted(kitaplar):
            toplam_adet=kitaplar[kitap][0]
            toplam_gelir=kitaplar[kitap][1]
            file.write(f"{kitap},{toplam_adet},{toplam_gelir}\n")

            if (toplam_gelir > en_cok_satilan):
                en_cok_satilan=toplam_gelir
                en_sevilen_kitap=kitap 

    return en_sevilen_kitap

input_file=input()
output_file=input()
print(analyze_sales(input_file,output_file))
