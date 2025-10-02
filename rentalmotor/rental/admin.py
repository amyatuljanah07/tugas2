from django.contrib import admin
from .models import Merek, Motor, Peminjaman 

@admin.register(Merek)
class MerekAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'foto', 'harga_perhari', 'stok')
    search_fields = ('name',)
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'foto', 'harga_perhari', 'stok')
        }),
    )

# Register Motor model
@admin.register(Motor)
class MotorAdmin(admin.ModelAdmin):
    list_display = ('name', 'merek', 'rental_price', 'available_stock')  # Fields to display in the list view
    search_fields = ('name', 'merek__name')  # Fields to search (merek__name will search by brand name)
    list_filter = ('merek',)  # Filter by brand

# Register Peminjaman model
@admin.register(Peminjaman)
class PeminjamanAdmin(admin.ModelAdmin):
    list_display = ('nik', 'nama_peminjam', 'motor', 'tanggal_pinjam', 'tanggal_kembali', 'status', 'jumlah_bayar')  # Fields to display
    list_filter = ('status',)  # Filter by motor or start date
    search_fields = ('nik', 'nama_peminjam', 'motor_nama')  # Search by customer name or motor name
    ordering = ('-tanggal_pinjam',)

    def save_model(self, request, obj, form, change):
        """Jika status peminjaman berubah menjadi 'DIKEMBALIKAN', kembalikan stok motor."""
        if obj.status == 'DIKEMBALIKAN':
            obj.motor.stok +- 1 #Mengembalikan stok motor
            obj.motor.save() #Simpan perubahan stok motor
        super().save_model(request, obj, form, change)


