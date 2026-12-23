# Motor çalışmadan önce üç saniye uyarı

[Kuruluma dön](../README.md) · [Örnek girdi](../examples/sysmac/01-digital-interlock/request.json) · [Geliştiricinin kaydı](../examples/sysmac/01-digital-interlock/native-evidence.json)

## Beş ağ ne yapıyor?

Motor komutunun doğrudan başlatma düğmesine bağlanmadığı bir eğitim örneğidir. Amaç, izinlerden biri kesilince isteği düşürmek ve yeni bir başlatma komutu beklemektir.

| Ağ | Değişken | Tasarlanan davranış |
|---|---|---|
| 1 | `Armed` | Üç izin sağlandığında düğmenin bırakılmasıyla yeni bir başlatmaya hazır olur. |
| 2 | `RunRequest` | Başlatma isteğini tutar. İzinlerden biri kesilince istek düşer. |
| 3 | `StartDelay` | İstek sürerken üç saniyelik TON zamanlayıcısını sayar. |
| 4 | `Horn` | İstek etkin ve süre dolmamışken uyarı komutunu verir. |
| 5 | `Motor` | İstek sürüyor ve süre dolmuşsa motor komutunu verir. |

`StopHealthy`, `EStopHealthy` ve `GuardHealthy` örnek değişkenlerdir. Bu tablo tasarımın tarifidir. Süreler fiziksel makinede ölçülmedi.

## 1. Dosya oluşturmadan doğrulayın

[request.json](../examples/sysmac/01-digital-interlock/request.json) dosyasından yalnızca `program`, `variables` ve `rungs` alanlarını `sysmac_validate` aracına gönderin. `ok` doğru olmalı. `findings` doluysa önce o maddeleri inceleyin. `iec_xml` içe aktarma verisini, `expected_logic` beklenen mantığı gösterir.

## 2. Yeni bir örneği kaydedin

[Yazma seçeneğini](../README.md#isteğe-bağlı-proje-yazımı) açtıysanız, kapalı Sysmac Studio ile başlayın. Aynı dosyanın tamamını `sysmac_write_program` aracına verin. Modelin `NX1P2-1040DT` olduğunu kontrol edin. Benzersiz proje adı için `project_name` alanını boş bir dize olarak göndermek yerine tamamen atlayın.

## 3. Sonucu üç ayrı yerde kontrol edin

- **Kayıt** — `ok`, `saved_closed_reopened`, `logic_matches` ve `task_bound` değerlerinin dördü de doğru olmalı.
- **Program** — `sysmac_read_program` aracına `{"program":"Program0"}` verin. Beş ağı ve görev atamasını karşılaştırın. Sysmac Studio içinde **Configurations and Setup → Task Settings → Program Assignment Settings** yolunda Program0, PrimaryTask altında ilk sırada olmalı. Buradaki Run, görevin başlangıç ayarıdır.
- **Derleme** — Aynı oturumda `sysmac_build` aracına `{}` verin. `errors`, `warnings` ve `messages` alanlarını ayrı ayrı inceleyin. Derleme başarılı olsa bile görev ataması eksikse çalışmayı doğrulanmış saymayın.

Araçlar görünmüyorsa önce başlatıcıyı `--kontrol` ile çalıştırın. Sadece iki aracın görünmesi varsayılan ayardır. Oturum kapanmışsa eski bir projeye kendiliğinden bağlanılacağını varsaymayın.
