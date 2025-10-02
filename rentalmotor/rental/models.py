from django.db import models
from django.utils.timezone import now

class Merek(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    harga_perhari = models.DecimalField(max_digits=10, decimal_places=2)  # Field untuk harga perhari
    stok = models.IntegerField()  # Field untuk stok motor
    foto = models.ImageField(upload_to='merek_images/')  # Field untuk foto 

    def __str__(self):
        return self.name

# Model for Motor (Motorcycle)
class Motor(models.Model):
    name = models.CharField(max_length=100)  # Nama model motor
    merek = models.ForeignKey(Merek, on_delete=models.CASCADE)  # Merek motor
    rental_price = models.DecimalField(max_digits=10, decimal_places=2)  # Harga sewa motor
    available_stock = models.IntegerField()  # Stok motor yang tersedia

    def __str__(self):
        return f'{self.name} ({self.merek.name})'


# Model for Peminjaman (Loan/Rental)
class Peminjaman(models.Model):
    STATUS_CHOICES = [
        ('DIPESAN', 'Dipesan'),
        ('DIPINJAM', 'Dipinjam'),
        ('DIKEMBALIKAN', 'Dikembalikan'),
    ]

    nik = models.CharField(max_length=20)
    nama_peminjam = models.CharField(max_length=100)
    motor = models.ForeignKey(Motor, on_delete=models.CASCADE)
    tanggal_pinjam = models.DateField(default=now)
    tanggal_kembali = models.DateField()
    jumlah_bayar = models.DecimalField(max_digits=10, decimal_places=2)
    sudah_bayar = models.BooleanField(default=False)
    jumlah_denda = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='DIPESAN'
    )

    def __str__(self):
        return f"{self.nama_peminjam} - {self.motor.name} ({self.status})"
