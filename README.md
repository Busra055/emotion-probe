# Emotion Probe 🎭

Bu Python projesi, **DeepFace** ve **OpenCV** kütüphanelerini kullanarak yüz ifadelerinden duyguları gerçek zamanlı olarak analiz eder.  
Kamera görüntüsünü 1 dakika boyunca izler ve her 10 saniyede bir baskın (dominant) duyguyu tespit eder.

---

## 🚀 Özellikler

- Gerçek zamanlı yüz ifadesi analizi  
- 1 dakika boyunca her 10 saniyede bir ölçüm  
- Duyguların 1–10 arasında puanlanması  
- Canlı kamera önizlemesi (isteğe bağlı kapatılabilir)  
- Sonuçların terminale yazdırılması  

---

##  Kullanılan Teknolojiler

- **Python 3.x**  
- **DeepFace** → Yüz tanıma ve duygu analizi  
- **OpenCV** → Kamera erişimi ve görüntü işleme  

---

## ⚙️ Kurulum

Aşağıdaki adımları izleyerek projeyi çalıştırabilirsiniz:

```bash
git clone https://github.com/<kullanici_adin>/emotion-probe.git
cd emotion-probe
pip install deepface opencv-python
python emotionprobe.py
