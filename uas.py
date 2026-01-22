

import tkinter as tk
from tkinter import messagebox, ttk
from abc import ABC, abstractmethod

# ================= CUSTOM EXCEPTION =================
class DataKosongError(Exception):
    pass

class InputTidakValidError(Exception):
    pass


# ================= ABSTRACT CLASS =================
class Person(ABC):
    def __init__(self, id_person, nama):
        self._id = id_person
        self.__nama = nama

    @abstractmethod
    def get_info(self):
        pass

    # Getter & Setter
    def get_id(self):
        return self._id
    
    def get_nama(self):
        return self.__nama

    def set_nama(self, nama):
        if not nama.strip():
            raise InputTidakValidError("Nama tidak boleh kosong")
        self.__nama = nama

    def __str__(self):
        return f"{self.__nama} ({self._id})"

    def __repr__(self):
        return f"{self.__class__.__name__}(id={self._id})"


# ================= INHERITANCE - CHILD 1 =================
class Mahasiswa(Person):
    def __init__(self, nim, nama, prodi):
        super().__init__(nim, nama)
        self.prodi = prodi 

    def get_info(self):  
        return f"Mahasiswa: {self.get_nama()}, NIM: {self._id}, Prodi: {self.prodi}"

    def __str__(self):
        return f"NIM: {self._id}, Nama: {self.get_nama()}, Prodi: {self.prodi}"

    def __repr__(self):
        return f"Mahasiswa({self._id}, {self.get_nama()})"


# ================= INHERITANCE - CHILD 2 =================
class Dosen(Person):
    def __init__(self, nidn, nama, matkul):
        super().__init__(nidn, nama)
        self.matkul = matkul

    def get_info(self): 
        return f"Dosen: {self.get_nama()}, NIDN: {self._id}, Mengajar: {self.matkul}"

    def __str__(self):
        return f"NIDN: {self._id}, Nama: {self.get_nama()}, Matkul: {self.matkul}"

    def __repr__(self):
        return f"Dosen({self._id}, {self.get_nama()})"


# ================= ASSOCIATION CLASS =================
class Prodi:
    def __init__(self, nama_prodi):
        self.__nama_prodi = nama_prodi

    def get_nama(self):
        return self.__nama_prodi

    def __str__(self):
        return self.__nama_prodi

    def __repr__(self):
        return f"Prodi({self.__nama_prodi})"


# ================= AGGREGATION =================
class DataManager:
    """Aggregation: DataManager mengagregasi Person objects"""
    def __init__(self):
        self.__data_mahasiswa = []
        self.__data_dosen = []

    def tambah_mahasiswa(self, mhs):
        self.__data_mahasiswa.append(mhs)

    def tambah_dosen(self, dosen):
        self.__data_dosen.append(dosen)

    def get_semua_mahasiswa(self):
        if not self.__data_mahasiswa:
            raise DataKosongError("Data mahasiswa kosong!")
        return self.__data_mahasiswa

    def get_semua_dosen(self):
        if not self.__data_dosen:
            raise DataKosongError("Data dosen kosong!")
        return self.__data_dosen

    def __repr__(self):
        return f"DataManager(mhs={len(self.__data_mahasiswa)}, dosen={len(self.__data_dosen)})"


# ================= DEMONSTRASI POLYMORPHISM =================
def tampilkan_info_person(person):
    """
    Polymorphism: Fungsi ini bisa terima Mahasiswa ATAU Dosen
    dan get_info() akan memberikan output yang BERBEDA
    """
    return person.get_info()


# ================= GUI (COMPOSITION) =================
class AplikasiGUI:
    """Composition: AplikasiGUI owns DataManager"""
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Data Kampus")
        self.root.geometry("600x500")

        self.manager = DataManager()
        
        self._load_sample()
        self._buat_gui()

    def _load_sample(self):
        """Load data contoh"""
        p1 = Prodi("Teknik Informatika")
        p2 = Prodi("Sistem Informasi")
        self.manager.tambah_mahasiswa(Mahasiswa("2101", "Budi", p1))
        self.manager.tambah_mahasiswa(Mahasiswa("2102", "Ani", p2))

        self.manager.tambah_dosen(Dosen("1001", "Dr. Ahmad", "PBO"))
        self.manager.tambah_dosen(Dosen("1002", "Prof. Siti", "Basis Data"))

    def _buat_gui(self):
        tabs = ttk.Notebook(self.root)
        tabs.pack(fill='both', expand=True, padx=5, pady=5)

        # Tab 1: Mahasiswa
        tab_mhs = ttk.Frame(tabs)
        tabs.add(tab_mhs, text="Mahasiswa")
        self._tab_mahasiswa(tab_mhs)

        # Tab 2: Dosen
        tab_dsn = ttk.Frame(tabs)
        tabs.add(tab_dsn, text="Dosen")
        self._tab_dosen(tab_dsn)

        # Tab 3: Polymorphism Demo
        tab_poly = ttk.Frame(tabs)
        tabs.add(tab_poly, text="Demo Polymorphism")
        self._tab_polymorphism(tab_poly)

    # ========== TAB MAHASISWA ==========
    def _tab_mahasiswa(self, parent):
        frame_input = ttk.LabelFrame(parent, text="Input Mahasiswa", padding=10)
        frame_input.pack(fill='x', padx=10, pady=5)

        ttk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky='w')
        self.nim = ttk.Entry(frame_input, width=25)
        self.nim.grid(row=0, column=1, pady=2)

        ttk.Label(frame_input, text="Nama:").grid(row=1, column=0, sticky='w')
        self.nama_mhs = ttk.Entry(frame_input, width=25)
        self.nama_mhs.grid(row=1, column=1, pady=2)

        ttk.Label(frame_input, text="Prodi:").grid(row=2, column=0, sticky='w')
        self.prodi = ttk.Entry(frame_input, width=25)
        self.prodi.grid(row=2, column=1, pady=2)

        ttk.Button(frame_input, text="Tambah", command=self.tambah_mhs).grid(row=3, column=1, pady=5)

        frame_output = ttk.LabelFrame(parent, text="Daftar Mahasiswa", padding=10)
        frame_output.pack(fill='both', expand=True, padx=10, pady=5)

        self.text_mhs = tk.Text(frame_output, height=10)
        self.text_mhs.pack(fill='both', expand=True)

        ttk.Button(frame_output, text="Refresh", command=self.tampil_mhs).pack(pady=5)

    def tambah_mhs(self):
        try:
            nim = self.nim.get()
            nama = self.nama_mhs.get()
            prodi = self.prodi.get()

            if not nim or not nama or not prodi:
                raise InputTidakValidError("Semua field harus diisi!")

            p = Prodi(prodi)
            mhs = Mahasiswa(nim, nama, p) 
            self.manager.tambah_mahasiswa(mhs)

        except InputTidakValidError as e:
            messagebox.showerror("Error", str(e))
        else:
            messagebox.showinfo("Sukses", "Mahasiswa berhasil ditambahkan")
            self.tampil_mhs()
        finally:
            self.nim.delete(0, tk.END)
            self.nama_mhs.delete(0, tk.END)
            self.prodi.delete(0, tk.END)

    def tampil_mhs(self):
        self.text_mhs.delete("1.0", tk.END)
        try:
            data = self.manager.get_semua_mahasiswa()
            for mhs in data:
                self.text_mhs.insert(tk.END, str(mhs) + "\n")
        except DataKosongError as e:
            messagebox.showwarning("Peringatan", str(e))

    # ========== TAB DOSEN ==========
    def _tab_dosen(self, parent):
        frame_input = ttk.LabelFrame(parent, text="Input Dosen", padding=10)
        frame_input.pack(fill='x', padx=10, pady=5)

        ttk.Label(frame_input, text="NIDN:").grid(row=0, column=0, sticky='w')
        self.nidn = ttk.Entry(frame_input, width=25)
        self.nidn.grid(row=0, column=1, pady=2)

        ttk.Label(frame_input, text="Nama:").grid(row=1, column=0, sticky='w')
        self.nama_dsn = ttk.Entry(frame_input, width=25)
        self.nama_dsn.grid(row=1, column=1, pady=2)

        ttk.Label(frame_input, text="Mata Kuliah:").grid(row=2, column=0, sticky='w')
        self.matkul = ttk.Entry(frame_input, width=25)
        self.matkul.grid(row=2, column=1, pady=2)

        ttk.Button(frame_input, text="Tambah", command=self.tambah_dsn).grid(row=3, column=1, pady=5)

        frame_output = ttk.LabelFrame(parent, text="Daftar Dosen", padding=10)
        frame_output.pack(fill='both', expand=True, padx=10, pady=5)

        self.text_dsn = tk.Text(frame_output, height=10)
        self.text_dsn.pack(fill='both', expand=True)

        ttk.Button(frame_output, text="Refresh", command=self.tampil_dsn).pack(pady=5)

    def tambah_dsn(self):
        try:
            nidn = self.nidn.get()
            nama = self.nama_dsn.get()
            matkul = self.matkul.get()

            if not nidn or not nama or not matkul:
                raise InputTidakValidError("Semua field harus diisi!")

            dsn = Dosen(nidn, nama, matkul)
            self.manager.tambah_dosen(dsn)

        except InputTidakValidError as e:
            messagebox.showerror("Error", str(e))
        else:
            messagebox.showinfo("Sukses", "Dosen berhasil ditambahkan")
            self.tampil_dsn()
        finally:
            self.nidn.delete(0, tk.END)
            self.nama_dsn.delete(0, tk.END)
            self.matkul.delete(0, tk.END)

    def tampil_dsn(self):
        self.text_dsn.delete("1.0", tk.END)
        try:
            data = self.manager.get_semua_dosen()
            for dsn in data:
                self.text_dsn.insert(tk.END, str(dsn) + "\n")
        except DataKosongError as e:
            messagebox.showwarning("Peringatan", str(e))

    # ========== TAB POLYMORPHISM DEMO ==========
    def _tab_polymorphism(self, parent):
        frame = ttk.LabelFrame(parent, text="Demonstrasi Polymorphism", padding=10)
        frame.pack(fill='both', expand=True, padx=10, pady=5)

        ttk.Label(frame, text="Klik tombol untuk melihat polymorphism:", 
                 font=('Arial', 10, 'bold')).pack(pady=10)

        ttk.Button(frame, text="Tampilkan Info SEMUA Person (Polymorphic)", 
                  command=self.demo_polymorphism).pack(pady=5)

        self.text_poly = tk.Text(frame, height=15)
        self.text_poly.pack(fill='both', expand=True, pady=10)

        ttk.Label(frame, text='penjelasan', justify='left', 
                 background='lightyellow').pack(fill='x', pady=5)

    def demo_polymorphism(self):
        """Demonstrasi polymorphism dengan memanggil get_info()"""
        self.text_poly.delete("1.0", tk.END)
        
        try:
            all_persons = []
            
            try:
                all_persons.extend(self.manager.get_semua_mahasiswa())
            except DataKosongError:
                pass
            
            try:
                all_persons.extend(self.manager.get_semua_dosen())
            except DataKosongError:
                pass
            
            if not all_persons:
                raise DataKosongError("Tidak ada data untuk ditampilkan")
            
            self.text_poly.insert(tk.END, "=== DEMONSTRASI POLYMORPHISM ===\n\n")

            for person in all_persons:
                info = tampilkan_info_person(person)  
                self.text_poly.insert(tk.END, f"{info}\n")
                self.text_poly.insert(tk.END, f"  → Tipe: {type(person).__name__}\n\n")
            
        except DataKosongError as e:
            messagebox.showwarning("Peringatan", str(e))
        else:
            self.text_poly.insert(tk.END, "\n✓ Polymorphism berhasil didemonstrasikan!")


# ================= MAIN =================
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = AplikasiGUI(root)
        root.mainloop()
    except Exception as e:
        print(f"Error: {e}")
    else:
        print("Aplikasi ditutup dengan normal")
    finally:
        print("Program selesai")