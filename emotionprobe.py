# filename: emotionprobe.py
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # sadece kritik hataları göster
import warnings
warnings.filterwarnings("ignore")

import time
import cv2
from deepface import DeepFace

def analyze_emotion(frame):
    """
    DeepFace.analyze döndürülen yapıyı kullanarak dominant emotion ve
    tüm skorları döndür.
    """
    try:
        results = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        # deepface sürümüne göre results ya dict ya liste dönebilir
        if isinstance(results, list) and len(results) > 0:
            results = results[0]
        dominant = results.get('dominant_emotion', None)
        scores = results.get('emotion', None)
        return dominant, scores
    except Exception as e:
        # yüz algılanamazsa veya hata olursa None döndür
        return None, {"error": str(e)}

def main(duration_seconds=60, sample_interval=10, camera_index=0, show_window=True):
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        print("Kamera açılamadı. Kamera indexinizi kontrol edin (varsayılan 0).")
        return

    start = time.time()
    next_sample_time = start  # hemen ilk anında da analiz istersek start ile eşitle
    sample_count = 0

    print(f"Başlıyor — toplam {duration_seconds} saniye, her {sample_interval}s'de bir analiz.")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Kare alınamadı — kamerayı kontrol edin.")
                break

            now = time.time()

            # Görüntüyü kullanıcıya göstermek isterseniz boyutlandırabiliriz
            if show_window:
                display = cv2.resize(frame, (640, 480))
                cv2.imshow("Webcam (q ile çıkış)", display)

            # Zamanı geldiğinde analiz et
            if now >= next_sample_time and (now - start) <= duration_seconds:
                sample_count += 1
                print(f"\n[{sample_count}] Analiz zamanı: {time.strftime('%H:%M:%S', time.localtime(now))}")
                dominant, scores = analyze_emotion(frame)
                if dominant is None:
                    # hata ya da yüz algılanamama
                    print("Duygu tespit edilemedi. Sebep / hata:", scores)
                else:
                    # skorları yazdır (örnek: {'angry':0.1, 'happy':91.2, ...})
                    print("Dominant duygu:", dominant)
                    print("Duygu skorları (1–10 arası ölçek):")
                    for k, v in scores.items():
                        scaled = round((v / 100) * 10, 1)
                        print(f"  {k}: {scaled}/10")

                    # isteğe bağlı: kare üzerine yazıp göster
                    if show_window:
                        text = f"{dominant} ({max(scores, key=scores.get)})"
                        cv2.putText(display, f"{dominant}", (10,30),
                                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
                        cv2.imshow("Webcam (q ile çıkış)", display)

                next_sample_time += sample_interval
                # eğer next_sample_time artık duration'u aşıyorsa döngü bitmeden son bir check yapılacak

            # çıkış için 'q' tuşu
            if show_window and cv2.waitKey(1) & 0xFF == ord('q'):
                print("Kullanıcı tarafından durduruldu.")
                break

            # süre dolduysa bitir
            if now - start > duration_seconds:
                print("\nSüre doldu — analiz tamamlandı.")
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    # Varsayılan: 60 saniye boyunca, her 10 saniyede bir, kamera 0
    main(duration_seconds=60, sample_interval=10, camera_index=0, show_window=False)

