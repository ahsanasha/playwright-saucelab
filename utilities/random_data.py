import random
from datetime import datetime

class RandomData:
    def get_first_name_random():
        name = ["Andrew", "Bintang", "Bulan",
                "Caca", "Chandra", "Dea", "Danang", "Erwin", "Ema", "Gilea",
                "Hilman", "Ian", "Jung", "Kilua", "Lula", "Mina", "Nia", "Obiora",
                "Pupilonia", "Qildnoe", "Roadinov", "Sam", "Thusni", "Uzhairov", "Viona", "Wukong", "Xin", "Yordan"]
        return random.choice(name)

    def get_last_name_random():
        name = ["Alcantara", "Burnot", "Chilwel", "Damiand", "Erminold", "Foxi", "Galileo",
                "Hunavaar", "Iguanikov", "Jermain", "Kolarov", "Lola", "Morison", "Nana", "Oxlaiv",
                "Popo", "Qodi", "Retina", "Surya", "Thom", "Uzumaki", "Volia", "Wooowki", "Xuan", "Yaya"]
        return random.choice(name)

    def get_address_random():
        address = [
            "Jl. Sudirman No. 10, Jakarta Pusat",
            "Jl. MH Thamrin No. 8, Jakarta Pusat",
            "Jl. Gatot Subroto No. 15, Jakarta Selatan",
            "Jl. Rasuna Said No. 20, Kuningan, Jakarta Selatan",
            "Jl. Kemang Raya No. 5, Jakarta Selatan",
            "Jl. Pluit Indah No. 12, Jakarta Utara",
            "Jl. Mangga Dua Raya No. 18, Jakarta Barat",
            "Jl. Kalibata Timur No. 7, Jakarta Selatan",
            "Jl. Cempaka Putih No. 3, Jakarta Pusat",
            "Jl. Tebet Raya No. 9, Jakarta Selatan"
        ]
        return random.choice(address)

    def get_post_code_random():
        post = [
            "14009",
            "14001",
            "14002",
            "14003",
            "14004",
            "14005",
            "14006",
            "14007",
            "14008"
        ]
        return random.choice(post)

    def get_current_time(format_string="%H:%M:%S"):
        return datetime.now().strftime(format_string)


    def get_formatted_date(format_string="%Y-%m-%d"):
        return datetime.now().strftime(format_string)
