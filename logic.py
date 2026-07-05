from datetime import datetime

def sahkan_input(nama, nokp):
    # 1. Semak nama kosong
    if nama.strip() == "":
        return False, "Nama tidak boleh kosong."

    # 2. Semak No KP 12 digit dan nombor sahaja
    if len(nokp) != 12 or not nokp.isdigit():
        return False, "Nombor kad pengenalan mestilah 12 digit angka."

    # 3. Semak 6 digit pertama adalah tarikh sah
    tarikh_str = nokp[0:6]

    try:
        datetime.strptime(tarikh_str, "%y%m%d")
    except ValueError:
        return False, "6 digit pertama No. KP mestilah tarikh yang sah (YYMMDD)."

    # 4. Semua input sah
    return True, ""


def dapatkan_nama_berformat(nama, nokp):
    digit_akhir = int(nokp[-1])

    if digit_akhir % 2 == 1:
        gelaran = "Encik"
    else:
        gelaran = "Cik"

    return gelaran + " " + nama


def kira_umur(nokp):
    tahun = int(nokp[0:2])
    bulan = int(nokp[2:4])

    hari_ini = datetime.now()

    tahun_semasa = hari_ini.year
    bulan_semasa = hari_ini.month

    dua_digit_tahun_semasa = int(str(tahun_semasa)[2:])

    if tahun <= dua_digit_tahun_semasa:
        tahun_lahir = 2000 + tahun
    else:
        tahun_lahir = 1900 + tahun

    jumlah_bulan = (tahun_semasa * 12 + bulan_semasa) - (tahun_lahir * 12 + bulan)

    umur_tahun = jumlah_bulan // 12
    umur_bulan = jumlah_bulan % 12

    return f"Anda berumur {umur_tahun} tahun {umur_bulan} bulan"