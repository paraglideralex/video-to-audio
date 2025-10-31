import os
import ffmpeg

INPUT_DIR = "inputs"
OUTPUT_DIR = "outputs"

def mp4_to_mp3_ffmpeg(input_path, output_path):
    (
        ffmpeg
        .input(input_path)
        .output(output_path, format='mp3', acodec='libmp3lame')
        .run(overwrite_output=True, quiet=True)
    )
    print(f"✅ Конвертировано: {input_path} → {output_path}")

def main():
    # Проверяем, существует ли папка inputs
    if not os.path.exists(INPUT_DIR):
        print(f"❌ Папка '{INPUT_DIR}' не найдена. Создай её и положи туда .mp4 файлы.")
        return

    # Создаём папку outputs, если её нет
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Собираем все mp4 файлы
    mp4_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(".mp4")]
    print(f"Найдены следующие файлы для обработки: {mp4_files}")

    if not mp4_files:
        print(f"⚠️ В папке '{INPUT_DIR}' нет .mp4 файлов.")
        return

    # Конвертируем каждый файл
    for file_name in mp4_files:
        print(f"⏳Обрабатываю файл {file_name}...")
        input_path = os.path.join(INPUT_DIR, file_name)
        output_name = os.path.splitext(file_name)[0] + ".mp3"
        output_path = os.path.join(OUTPUT_DIR, output_name)
        mp4_to_mp3_ffmpeg(input_path, output_path)

    print("\n🎉 Конвертация завершена!")

if __name__ == "__main__":
    main()
