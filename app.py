import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio
import numpy as np
import io
import textwrap

st.set_page_config(
    page_title="ALL PRODUCT VIRAL AI",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 ALL PRODUCT VIRAL AI")
st.subheader("Pembuat Video Promosi Semua Produk")

st.write("Buat video promosi produk untuk TikTok, Reels dan Shorts.")

nama = st.text_input("Nama produk", "Produk Pilihan")
kategori = st.selectbox(
    "Kategori produk",
    ["Kecantikan", "Elektronik", "Fashion",
     "Rumah Tangga", "Makanan", "Olahraga", "Lainnya"]
)
manfaat = st.text_area(
    "Manfaat atau keunggulan produk",
    "Praktis, menarik dan mudah digunakan"
)
harga = st.text_input("Harga produk (opsional)", "")
gambar = st.file_uploader(
    "Upload foto produk",
    type=["jpg", "jpeg", "png"]
)

def buat_naskah(nama, manfaat, harga):
    pembuka = f"Lagi cari produk {nama}?"
    isi = f"Yuk kenali {nama}. {manfaat}."
    penutup = "Cek produk melalui link affiliate saya."
    if harga:
        isi += f" Harga yang dicantumkan: {harga}."
    return f"{pembuka}\n\n{isi}\n\n{penutup}"

def buat_caption(nama, kategori):
    tag = kategori.lower().replace(" ", "")
    return (
        f"Kenalan dengan {nama}! "
        f"Temukan informasi produknya melalui link affiliate saya.\n\n"
        f"#TikTokShop #Affiliate #ReviewProduk "
        f"#{tag} #RekomendasiProduk"
    )

def buat_video(foto, nama, manfaat, harga):
    W, H = 720, 1280
    foto = foto.convert("RGB")
    foto.thumbnail((600, 620), Image.Resampling.LANCZOS)

    frames = []
    # Mengatur ukuran font agar terbaca jelas di layar HP
    font_label = ImageFont.load_default(size=32)
    font_judul = ImageFont.load_default(size=46)
    font_isi = ImageFont.load_default(size=28)

    for i in range(48):
        kanvas = Image.new("RGB", (W, H), "#101827")
        draw = ImageDraw.Draw(kanvas)

        draw.text((40, 55), "PRODUK PILIHAN", fill="#94A3B8", font=font_label)
        draw.text((40, 105), nama[:28], fill="#FFD166", font=font_judul)
        
        if harga:
            draw.text((40, 170), f"Harga: {harga}", fill="#34D399", font=font_label)

        zoom = 1 + (i / 47) * 0.05
        nw = int(foto.width * zoom)
        nh = int(foto.height * zoom)
        produk = foto.resize((nw, nh), Image.Resampling.LANCZOS)

        x = (W - nw) // 2
        y = 260 + (650 - nh) // 2
        kanvas.paste(produk, (x, y))

        draw.rounded_rectangle(
            (35, 950, 685, 1210),
            radius=25,
            fill="#243247"
        )
        draw.text(
            (60, 980), "KENALI PRODUK INI!",
            fill="#FFD166", font=font_label
        )

        baris = textwrap.wrap(manfaat, width=38)
        for j, baris_teks in enumerate(baris[:4]):
            draw.text(
                (60, 1035 + j * 38),
                baris_teks,
                fill="white",
                font=font_isi
            )

        frames.append(np.array(kanvas))

    output = io.BytesIO()
    imageio.mimsave(
        output,
        frames,
        format="mp4",
        fps=12,
        codec="libx264",
        macro_block_size=16
    )
    return output.getvalue()

if st.button("✨ Buat naskah promosi"):
    st.text_area(
        "Naskah promosi",
        buat_naskah(nama, manfaat, harga),
        height=150
    )
    st.text_area(
        "Caption dan hashtag",
        buat_caption(nama, kategori),
        height=100
    )

if gambar:
    st.image(gambar, caption="Foto produk", use_container_width=True)

    if st.button("🎬 BUAT VIDEO MP4"):
        with st.spinner("Sedang membuat video..."):
            foto = Image.open(gambar)
            video = buat_video(foto, nama, manfaat, harga)

        st.success("Video berhasil dibuat!")
        st.video(video)
        st.download_button(
            "⬇️ Download Video MP4",
            data=video,
            file_name="video_produk.mp4",
            mime="video/mp4"
        )

st.divider()
st.caption("ALL PRODUCT VIRAL AI | Versi 1.0")
st.caption("Gunakan foto dan informasi produk yang kamu punya izin untuk pakai.")

