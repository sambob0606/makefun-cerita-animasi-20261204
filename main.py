from pathlib import Path

STORY = """Setiap subuh, Nara mendayung sampan kecil melewati pasar yang tenggelam separuh. Di lambungnya, perahu kertas berisi permintaan maaf tetangga: untuk ibu yang tak ditegur, untuk kawan yang ditinggalkan. Nara meletakkan tiap perahu di air, menyalakan lilin kecil di tengahnya, dan mendorongnya ke rumah yang dituju.

Pagi itu, satu perahu tak bergerak. Kertasnya basah, tulisannya luntur: "Maaf, Bu, aku memecahkan..." Nara kenal tulisan tangannya sendiri. Ia menulisnya setahun lalu, lalu menyembunyikannya di bawah tikar.

Air naik menyentuh lututnya. Di seberang, ibunya membuka jendela, mengangkat lentera dan piring retak bergambar ikan mas. Nara melipat ulang perahu itu, menulis sisanya dengan arang: "...piring ikan mas Ibu. Aku akan merekatkannya." Ia mendorong perahu itu. Lilinnya bertahan melawan angin. Ibunya menangkap perahu itu, lalu mengulurkan piring retak itu ke arah Nara sambil tersenyum."""


def main() -> None:
    text = STORY.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"story length out of range: {len(text)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
