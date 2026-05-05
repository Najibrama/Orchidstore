import streamlit as st
import pandas as pd
import os

# Konfigurasi Halaman
st.set_page_config(page_title=&quot;Katalog Anggrek&quot;, layout=&quot;wide&quot;)

# 1. Tampilkan Banner Canva
if os.path.exists(&quot;anggrekku.png&quot;):
st.image(&quot;anggrekku.png&quot;, use_container_width=True)

st.title(&quot;�� Koleksi Anggrek Berdasarkan Kategori&quot;)
st.divider()

try:
if os.path.exists(&quot;data_anggrek1.csv&quot;):
df = pd.read_csv(&quot;data_anggrek1.csv&quot;)
df = df.dropna(subset=[&#39;foto&#39;])

daftar_kategori = df[&#39;kategori&#39;].unique()

for kat in daftar_kategori:
st.header(f&quot;�� Anggrek Jenis {kat.capitalize()}&quot;)
data_per_kat = df[df[&#39;kategori&#39;] == kat]

cols = st.columns(4)

for index, row in data_per_kat.reset_index().iterrows():
nama_foto = str(row[&#39;foto&#39;]).strip()

with cols[index % 4]:
if os.path.exists(nama_foto):
st.image(nama_foto, use_container_width=True)
st.subheader(row[&#39;nama&#39;])

# --- HARGA &amp; STATUS DENGAN FONT LEBIH BESAR ---
st.markdown(f&quot;### **Rp {row[&#39;harga&#39;]:,}**&quot;)
st.markdown(f&quot;**Status:** {row[&#39;status&#39;]}&quot;)
else:
st.warning(f&quot;Foto {nama_foto} tidak ditemukan&quot;)
st.divider()

else:
st.error(&quot;File &#39;data_anggrek1.csv&#39; tidak ditemukan!&quot;)

except Exception as e:
st.error(f&quot;Terjadi kesalahan: {e}&quot;)

# --- BAGIAN KONTAK &amp; ALAMAT (FOOTER) ---
st.write(&quot;&quot;) # Memberi ruang kosong
st.write(&quot;&quot;)
st.divider()

st.subheader(&quot;�� Hubungi Kami&quot;)
col_info1, col_info2 = st.columns(2)

with col_info1:
st.markdown(&quot;&quot;&quot;
**Alamat Galeri:** Jl. Anggrek Indah No. 123,
Kecamatan Bunga, Kota Flora,
Jawa Barat.
&quot;&quot;&quot;)

with col_info2:
# Ganti nomor HP di bawah ini dengan nomor Anda (gunakan format 62)
no_hp = &quot;6281511117341&quot;
pesan_wa = &quot;Halo, saya tertarik memesan anggrek di katalog Anda.&quot;
link_wa = f&quot;https://wa.me/{no_hp}?text={pesan_wa.replace(&#39; &#39;, &#39;%20&#39;)}&quot;

st.markdown(f&quot;**WhatsApp:**&quot;)
st.link_button(&quot;�� Pesan Sekarang via WhatsApp&quot;, link_wa)
st.caption(&quot;© 2026 Toko Anggrek Digital - Semua Hak Dilindungi&quot;)