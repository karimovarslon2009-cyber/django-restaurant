"""Oilaviy restoran: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'restaurant',
 'title': 'Oilaviy restoran',
 'category': 'Milliy taomlar va oilaviy dasturxon',
 'color': '#1d3fa6',
 'hero': 'Dasturxonga issiq non, lagan to‘la palov',
 'description': 'Choyxona ruhidagi oilaviy restoran: tandirda non va somsa, qozonda palov, kechki payt kabob. Stol band qilish, olib ketish va '
                'yetkazish.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 10:00–23:00',
 'fonts': 'family=Prata&family=Commissioner:wght@400;500;600',
 'payments': True,
 'has_script': False,
 'labels': {'catalog': 'Menyu',
            'cta': 'Stol band qilish',
            'item': 'Buyurtma',
            'contact': 'Stol band qilish yoki buyurtma',
            'contact_text': 'Taom, kishilar soni va vaqtni yozing. Administrator 15 daqiqada tasdiqlaydi.',
            'catalog_text': 'Narxlar bir porsiya uchun. Banket menyusi alohida kelishiladi.',
            'details': 'Buyurtma tafsilotlari',
            'submit': 'Yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Bizni topish oson',
            'visit_text': 'Mashina qo‘yish joyi bor. Juma kuni palov tushgacha tayyor bo‘ladi.',
            'search': 'Taom nomi...',
            'note': ''},
 'items': [('To‘y oshi', 'Devzira guruch, qazi va bedana tuxumi bilan.', '55 000 so‘m', 'Asosiy taomlar', '1 porsiya'),
           ('Manti', 'Qo‘y go‘shti va dumba, 5 dona.', '40 000 so‘m', 'Asosiy taomlar', 'bug‘da'),
           ('Lag‘mon', 'Qo‘lda cho‘zilgan xamir, qovurma.', '42 000 so‘m', 'Asosiy taomlar', '1 porsiya'),
           ('Tandir somsa', 'Go‘shtli, issiq holda.', '12 000 so‘m', 'Tandirdan', '1 dona'),
           ('Tandir non', 'Kunjut sepilgan, ertalabdan.', '6 000 so‘m', 'Tandirdan', '1 dona'),
           ('Achchiq-chuchuk', 'Pomidor, piyoz va rayhon.', '18 000 so‘m', 'Salatlar', '1 porsiya'),
           ('Ko‘k choy', 'Choynakda, limon bilan.', '10 000 so‘m', 'Ichimliklar', '1 choynak')],
 'faq': [('Stolni qancha oldin band qilish kerak?', 'Dam olish kunlari bir kun oldin, oddiy kunlari 2 soat oldin yetarli.'),
         ('Banket va to‘y oldi marosimlari bo‘ladimi?', 'Ha, 80 kishigacha zal bor. Menyu va narx alohida kelishiladi.'),
         ('Yetkazib berish qayergacha?', 'Shahar bo‘ylab 5 km gacha, 150 000 so‘mdan yuqori buyurtmada bepul.')]}
