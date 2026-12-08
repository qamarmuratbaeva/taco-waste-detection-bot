# ♻️ Tabiiy ortalıqtaǵı súwretlerde shıǵındılardı anıqlaw hám Telegram Bot

Bul joybar jasalma intellekt (**YOLOv8n** obyekt anıqlaw modeli) járdeminde tabiiy ortalıqtaǵı shıǵındılardı súwretler arqalı anıqlaw hám nátiyjedi **Telegram Bot** (`@Tabiyortaliqti_bot`) arqalı paydalanıwshıǵa qaytarıw ushın islep shıǵılǵan.

---

## 📊 Dataset hám Klasslar

* **Atı:** **TACO** (*Trash Annotations in Context*) — tabiiy ortalıqtaǵı shıǵındılar súwretleri toplamı.
* **Kólemi hám bóliw:** Jámi **1 500 súwret** — **80% (1 200)** oqıtıw (`train`) hám **20% (300)** tekseriw (`val`) ushın.
* **Klasslar:** Tiykarǵı shıǵındı túrleri (`supercategory`) boyınsha **28 klass**.
* **Tayarlaw:** COCO annotaciyaları YOLO formatına ózgertilip, `data.yaml` faylı jaratıldı.

---

## 🧠 Model Arxitekturası hám Qatlamları

* **Model:** **YOLOv8n** (*YOLOv8 Nano*) — tez hám jeńil obyekt anıqlaw modeli.
* **Kórsetkishler:** **129 qatlam**, **3 016 308 parametr**, **8.2 GFLOPs**.
* **Arxitektura blokları:**
  * **Backbone** (`Conv`, `C2f`, `SPPF`) — súwretten tiykarǵı belgilerdi aladı.
  * **Neck** (`Upsample`, `Concat`, `C2f`) — hár túrli ólshemdegi belgilerdi biriktiredi.
  * **Head** (`Detect`) — shıǵındınıń ornın hám 28 klasstıń birewin anıqlaydı.

---

## 📈 Modeldi Oqıtıwda Erisilgen Anıqlıq

* **Oqıtıw sazlamaları:** **30 epoxa**, **640×640** ólshem, eń jaqsı salmaq `best.pt` saqlandı.
* **Ulıwma validaciya kórsetkishleri (`best.pt`, 300 súwret):**
  * **Precision (anıqlıq):** **36.9%** (`0.369`)
  * **mAP50 (28 klass boyınsha ortasha):** **15.6%** (`0.156`)
  * **mAP50-95:** **12.4%** (`0.124`)
  * **Recall:** **18.6%** (`0.186`)
* **Ayırım shıǵındılar boyınsha (`mAP50`):**
  * **Bottle:** **49.2%**
  * **Cup:** **48.2%**
  * **Plastic bag & wrapper:** **36.9%**

---

## 🤖 Islengen Telegram Bot (`Tabiyortaliqti_bot`)

* **Qurallar:** `Python`, `pyTelegramBotAPI`, `ultralytics` (`YOLOv8`), `OpenCV`.
* **Islew principi:** Súwret jiberiledi → `best.pt` (`conf=0.25`) shıǵındılardı tabadı → ramka sızılıp, isenimlilik kórsetkishi (`confidence`) hám hár bir túrdiń sanı qaytarıladı.
* **Nátiyje:** Tabiiy ortalıqtaǵı shıǵındılar súwretinde **6 obyekt** anıqlanıp, sanlı esabı kórsetildi.

---

## 📁 Joybar Faylları

* `SUNIY_INTELLEKT.ipynb` — datasetti tayarlaw, YOLOv8n modelin oqıtıw (`best.pt`) hám Telegram botqa jalǵaw bloknotı.
