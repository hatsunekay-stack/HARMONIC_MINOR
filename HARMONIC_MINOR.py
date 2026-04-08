import streamlit as st

NOTE_NAMES = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'G♭', 'G', 'A♭', 'A', 'B♭', 'B']
NOTE_TO_INDEX = {n: i for i, n in enumerate(NOTE_NAMES)}

# 6弦→1弦の開放弦
STRING_TUNING = ['E', 'B', 'G', 'D', 'A', 'E']  # ←ここ変更

def render_fretboard(title, scale_notes, root_note, dim_notes=None, start_fret=0, fret_count=13):
    st.markdown(f"### {title}")
    st.write(f"表示フレット: {start_fret} 〜 {start_fret + fret_count - 1}")

    headers = [f"{f}" for f in range(start_fret, start_fret + fret_count)]
    rows = make_fretboard_rows(scale_notes, root_note, dim_notes, start_fret, fret_count)

    markdown_table = "|弦\\\\Fret|" + "|".join(headers) + "|\n"
    markdown_table += "|" + "|".join(["---"] * (len(headers) + 1)) + "|\n"

    # ←ここ変更
    string_labels = ["1弦(E)", "2弦(B)", "3弦(G)", "4弦(D)", "5弦(A)", "6弦(E)"]

    for label, row in zip(string_labels, rows):
        markdown_table += f"|{label}|" + "|".join(row) + "|\n"

    st.markdown(markdown_table)

# Harmonic Minor: 1 2 ♭3 4 5 ♭6 7
HARMONIC_MINOR_INTERVALS = [0, 2, 3, 5, 7, 8, 11]

FRET_COUNT = 16  # 表示するフレット数

def index_to_note(i):
    return NOTE_NAMES[i % 12]

def note_to_index(note):
    return NOTE_TO_INDEX[note]

def build_scale(root):
    root_idx = NOTE_TO_INDEX[root]
    return [index_to_note(root_idx + i) for i in HARMONIC_MINOR_INTERVALS]

def get_phrygian_dominant(scale):
    # ハーモニックマイナーの5番目のモード
    return scale[4:] + scale[:4]

def get_dim_from_dominant_third(dominant_root):
    # 例: E7 -> G♯dim7
    dominant_idx = NOTE_TO_INDEX[dominant_root]
    dim_root = index_to_note(dominant_idx + 4)
    return f"{dim_root}dim7"

def get_dim_notes(dim_root):
    # dim7 = 0, 3, 6, 9
    root_idx = NOTE_TO_INDEX[dim_root]
    return [index_to_note(root_idx + i) for i in [0, 3, 6, 9]]

def get_note_on_string(open_note, fret):
    return index_to_note(note_to_index(open_note) + fret)

def get_root_fret_on_6th_string(root):
    open_idx = note_to_index('E')
    root_idx = note_to_index(root)
    diff = (root_idx - open_idx) % 12
    return diff

def make_fretboard_rows(scale_notes, root_note, dim_notes=None, start_fret=0, fret_count=13):
    rows = []

    for string_name in STRING_TUNING:
        row = []
        for fret in range(start_fret, start_fret + fret_count):
            note = get_note_on_string(string_name, fret)

            if note == root_note:
                cell = f"★{note}"
            elif dim_notes and note in dim_notes:
                cell = f"◎{note}"
            elif note in scale_notes:
                cell = note
            else:
                cell = "—"

            row.append(cell)

        rows.append(row)

    return rows

def render_fretboard(title, scale_notes, root_note, dim_notes=None, start_fret=0, fret_count=13):
    st.markdown(f"### {title}")
    st.write(f"表示フレット: {start_fret} 〜 {start_fret + fret_count - 1}")

    headers = [f"{f}" for f in range(start_fret, start_fret + fret_count)]
    rows = make_fretboard_rows(scale_notes, root_note, dim_notes, start_fret, fret_count)

    # DataFrameなしでシンプル表示
    markdown_table = "|弦\\\\Fret|" + "|".join(headers) + "|\n"
    markdown_table += "|" + "|".join(["---"] * (len(headers) + 1)) + "|\n"

    string_labels = ["1弦(E)", "2弦(B)", "3弦(G)", "4弦(D)", "5弦(A)", "6弦(E)"]

    for label, row in zip(string_labels, rows):
        markdown_table += f"|{label}|" + "|".join(row) + "|\n"

    st.markdown(markdown_table)

def main():
    st.title("🎸 Katie式ネオクラ対応表")
    st.caption("Harmonic Minor → Phrygian Dominant → 3rd上dim → ギターポジション")

    root = st.selectbox("ハーモニックマイナーのルートを選択", NOTE_NAMES)

    if st.button("表示"):
        harmonic_minor = build_scale(root)
        pd_root = harmonic_minor[4]
        pd_scale = get_phrygian_dominant(harmonic_minor)

        dim_chord = get_dim_from_dominant_third(pd_root)
        dim_root = dim_chord.replace("dim7", "")
        dim_notes = get_dim_notes(dim_root)

        st.subheader(f"{root} Harmonic Minor")
        st.write("構成音:", " - ".join(harmonic_minor))
        st.write("コード:", f"{root}m(maj7)")
        st.write("メモ:", "主役スケール。クラシカルで強いマイナー感。")

        st.markdown("---")

        st.subheader(f"{pd_root} Phrygian Dominant")
        st.write("構成音:", " - ".join(pd_scale))
        st.write("コード:", f"{pd_root}7")

        st.markdown("#### Katie式ネオクラ対応")
        st.write(f"**元スケール**: {root} Harmonic Minor")
        st.write(f"**モード**: {pd_root} Phrygian Dominant")
        st.write(f"**コード**: {pd_root}7")
        st.write(f"**使えるdim**: {dim_chord}")
        st.write("**dim構成音**:", " - ".join(dim_notes))
        st.write("**メモ**: ネオクラ定番のドミナント処理。3rd上dimで緊張感アップ。")

        st.success(
            f"{root} Harmonic Minor → {pd_root} Phrygian Dominant → "
            f"{pd_root}7 上で {dim_chord} が使える"
        )

        st.markdown("---")
        st.markdown("## 🎸 ギターポジション対応表")
        st.write("凡例: ★ = ルート音 / ◎ = dim構成音 / — = スケール外")

        # 6弦ルート付近を自動で表示開始位置にする
        root_fret = get_root_fret_on_6th_string(root)
        start_fret = max(0, root_fret - 2)

        render_fretboard(
            title=f"{root} Harmonic Minor ポジション",
            scale_notes=harmonic_minor,
            root_note=root,
            dim_notes=None,
            start_fret=start_fret,
            fret_count=8
        )

        render_fretboard(
            title=f"{pd_root} Phrygian Dominant ポジション",
            scale_notes=pd_scale,
            root_note=pd_root,
            dim_notes=dim_notes,
            start_fret=start_fret,
            fret_count=8
        )

        st.markdown("### 練習の見方")
        st.write(f"1. まず **{root} Harmonic Minor** を上下する")
        st.write(f"2. 次に **{pd_root} Phrygian Dominant** の響きを確認する")
        st.write(f"3. **{pd_root}7** の上で **{dim_chord}** の音（◎）を狙う")
        st.write("4. ルート音（★）に戻って解決感を耳で覚える")

if __name__ == "__main__":
    main()