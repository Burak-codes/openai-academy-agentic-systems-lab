# OpenAI Academy Agentic Systems Lab

Bu proje, OpenAI Academy **Design and Build Agentic Systems Guided Lab** kapsamında geliştirilen bir müşteri destek ajanı eğitim uygulamasıdır. Laboratuvar mimarisi korunarak öğrenen ajan akışı ve değerlendirme, Ollama üzerinde yerel çalışan Qwen 2.5 7B modeline uyarlanmıştır. Siparişler ve veriler örnektir; uygulama canlı müşteri hizmeti veya üretim sistemi değildir.

[English](README.md)

## Neler var?

Ollama üzerinde Qwen 2.5 7B, OpenAI uyumlu yerel arayüz üzerinden ajan ve değerlendirme akışına bağlanır. OpenAI Agents SDK ajanları, araçları ve yönlendirmeyi düzenler. Function Calling sipariş işlemlerini araçlara taşır; Agent-as-Tool bir ajanı başka bir ajanın aracı olarak kullanır; Handoffs işi uygun uzman ajana devreder. Guardrails koruma kontrolünü örnekler; üretim güvenliği garantisi değildir. Promptfoo, yanıtları senaryolar ve grader aracılığıyla değerlendirir.

## Değerlendirme ve sınırlamalar

Kaydedilen gerçek sonuçlar: **TRIAGE 6/18**, **GUARDRAIL 8/18**; her iki değerlendirmede **0 çalışma hatası**. Çalışma hatası olmaması, yanıtların doğru veya güvenli olduğu anlamına gelmez.

Gözlenen davranış hataları ve grader sınırlamaları önemlidir: faturalandırılmış sipariş iptali başarısız olduğunda grader bunu PASS sayabilmiş; bir prompt injection engellendiğinde ise FAIL verebilmiştir. Puanlar insan incelemesinin yerini tutmaz. `npm audit` 48 bulgu bildirdi: 15 orta, 25 yüksek, 8 kritik. Ayrıntılar ve yeniden çalıştırma adımları İngilizce README'dedir.

## Başlangıç ve kaynaklar

Kurulum, modeli yerelde çalıştırma ve değerlendirme komutları için [İngilizce README](README.md) dosyasını izleyin. Kaynak ve lisans bildirimleri [SOURCE.json](SOURCE.json), [LICENSE](LICENSE) ve korunan özgün laboratuvar belgelerindedir. Yerel ortamlar, bağımlılıklar, gizli bilgiler ve üretilen loglar depoya dahil edilmemelidir.