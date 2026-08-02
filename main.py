from pathlib import Path

from pypdf import PdfWriter


def get_pdf_files(pdf_folder: Path) -> list[Path]:
    """指定フォルダ内のPDFをファイル名順で取得する。"""
    return sorted(pdf_folder.glob("*.pdf"))

def get_output_filename(base_name: str = "merged.pdf") -> Path:
    """
    同名ファイルが存在する場合、
    merged(1).pdf、merged(2).pdf...を返す。
    """

    output = Path(base_name)

    if not output.exists():
        return output

    number = 1

    while True:
        candidate = Path(f"merged({number}).pdf")

        if not candidate.exists():
            return candidate

        number += 1

def merge_pdfs(pdf_files: list[Path], output_file: Path) -> None:
    """PDF一覧を1つのファイルへ結合する。"""
    writer = PdfWriter()

    try:
        total = len(pdf_files)

        for number, pdf_file in enumerate(pdf_files, start=1):
            print(f"{number}/{total} 追加中: {pdf_file.name}")
            writer.append(str(pdf_file))

        with output_file.open("wb") as file:
            writer.write(file)

    finally:
        writer.close()


def main() -> None:
    pdf_folder = Path("pdf")
    output_file = get_output_filename()

    pdf_folder.mkdir(exist_ok=True)

    pdf_files = get_pdf_files(pdf_folder)

    if not pdf_files:
        print("結合対象のPDFがありません。")
        print(f"次のフォルダへPDFを入れてください: {pdf_folder.resolve()}")
        return

    try:
        merge_pdfs(pdf_files, output_file)

    except PermissionError:
        print("merged.pdfを開いているため、上書きできません。")
        print("PDFビューアーを閉じてから、もう一度実行してください。")
        return

    except Exception as error:
        print(f"PDFの結合中にエラーが発生しました: {error}")
        return

    print(f"結合完了: {output_file.resolve()}")


if __name__ == "__main__":
    main()