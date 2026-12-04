"""Tulis satu cerita pendek ke /output/entry.txt."""

import os

STORY = (
    "Mina membuka lapak servis payung di bawah jembatan layang, di petak yang besok "
    "digusur. Ia ingin hari terakhirnya bersih: tak satu pun payung gagal diperbaiki. "
    "Pukul empat, seorang kakek menyerahkan payung hitam yang bocor ke atas. Hujan "
    "turun di dalam payung, padahal aspal kering dan langit oranye. Mina membalik "
    "kainnya. Di antara jari-jari besi terperangkap awan sebesar kepalan tangan. "
    "Setiap sobekan ia jahit, awan itu menyelinap keluar, mengaburkan daftar harga "
    "kapur di papan triplek. Ia mengejarnya dengan ember seng, terpeleset, lalu duduk "
    "tertawa sambil memeras ujung kerudungnya. Mina berhenti menjahit. Ia menegakkan "
    "payung itu terbuka di atas lapaknya dan menggeser pot cabai layu ke bawah "
    "hujannya. Sore itu orang-orang datang bukan untuk servis, melainkan berteduh dan "
    "menonton hujan yang hanya jatuh di satu tempat. Pagi sebelum penggusuran, Mina "
    "memindahkan payung dan pot itu ke trotoar seberang. Seminggu kemudian, cabai "
    "pertamanya merah di bawah hujan yang tak pernah reda."
)


def main() -> None:
    story = STORY
    assert 1 <= len(story) <= 1000, f"panjang cerita {len(story)} di luar 1-1000"
    assert story.strip(), "cerita tidak boleh hanya spasi"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(story)

    with open(path, encoding="utf-8") as f:
        assert f.read() == story, "isi file tidak sama dengan cerita"


if __name__ == "__main__":
    main()
