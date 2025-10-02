from django.shortcuts import render, get_object_or_404
from .models import Motor, Peminjaman
from django.http import HttpResponseRedirect
from django.urls import reverse
from datetime import datetime
import locale

# Set locale untuk format mata uang Indonesia
locale.setlocale(locale.LC_ALL, 'id_ID.UTF-8')

def home(request):
    nama = request.GET.get('motor')
    if nama:
        motors = Motor.objects.filter(nama__icontains=nama)
    else:
        motors = Motor.objects.all()
    return render(request, 'home.html', {'motors': motors})

from django.shortcuts import render

def about(request):
    return render(request, 'about.html')



def detail(request, motor_id):
    motor = get_object_or_404(Motor, pk=motor_id)
    pesan_berhasil = None
    jumlah_bayar = None

    if request.method == 'POST':
        nik = request.POST.get('nik')
        nama_peminjam = request.POST.get('nama_peminjam')
        tanggal_pinjam = datetime.strptime(request.POST.get('tanggal_pinjam'), "%Y-%m-%d")
        tanggal_kembali = datetime.strptime(request.POST.get('tanggal_kembali'), "%Y-%m-%d")

        durasi_peminjaman = (tanggal_kembali - tanggal_pinjam).days

        if durasi_peminjaman <= 0:
            pesan_berhasil = "Tanggal kembali harus lebih besar dari tanggal pinjam."
            return render(request, 'detail.html', {'motor': motor, 'pesan_berhasil': pesan_berhasil})

        jumlah_bayar = motor.harga_sewa * durasi_peminjaman
        jumlah_bayar_rupiah = locale.currency(jumlah_bayar, grouping=True)

        peminjaman = Peminjaman(
            nik=nik,
            nama_peminjam=nama_peminjam,
            motor=motor,
            tanggal_pinjam=tanggal_pinjam,
            tanggal_kembali=tanggal_kembali,
            jumlah_bayar=jumlah_bayar,
        )
        peminjaman.save()

        if motor.stok > 0:
            motor.stok -= 1
            motor.save()
        else:
            pesan_berhasil = "Stok motor habis."
            return render(request, 'detail.html', {'motor': motor, 'pesan_berhasil': pesan_berhasil})

        pesan_berhasil = f"Terimakasih telah melakukan pemesanan. Total Bayar: {jumlah_bayar_rupiah}"

    return render(request, 'detail.html', {'motor': motor, 'pesan_berhasil': pesan_berhasil})
