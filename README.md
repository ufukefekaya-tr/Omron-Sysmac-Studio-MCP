# Omron PLC · Sysmac Studio MCP

**Türkçe topluluk sürümü** · [Ufuk Efe Kaya](https://github.com/ufukefekaya-tr) · [Özgün proje](https://github.com/Wayan123/multi-plc-agent) · [English documentation](README.upstream.md)

Bir motorun çalışmadan üç saniye önce korna çalmasını isteyen beş ağlık bir ladder örneğini inceleyin. Önce değişkenleri ve kontakları kontrol edin. Ardından isterseniz yeni bir Sysmac Studio projesinde programın kaydedildiğini, doğru göreve bağlandığını ve yeniden açıldığında aynı kaldığını doğrulayın.

[Kurulum](#kurulum) · [Örnek uygulama](turkce/ORNEK.md) · [MCP istemci ayarı](turkce/istemci.json) · [Geliştiricinin test kaydı](examples/sysmac/01-digital-interlock/native-evidence.json)

| Konu | Kapsam |
|---|---|
| Yazılım | Omron Sysmac Studio, NX/NJ. Belgelenmiş örnek İngilizce 1.47.0.64008 ve NX1P2-1040DT kullanır. |
| İlk açılış | Yalnızca `sysmac_list_devices` ve `sysmac_validate` ile çevrimdışı inceleme |
| Dosya | IEC 61131-10 XML içe aktarma verisidir. Proje oluşturma ve görev ataması için Sysmac Studio gerekir. |
| Sınır | Masaüstü işlemleri yeni bir eğitim projesinde yapılır. PLC'ye aktarım yapılmaz. |

## Kurulum

Windows'ta Git ve Python 3.10 veya üzeri gerekir. PowerShell'de çalıştırın. ZIP indirdiyseniz klasörü açıp üçüncü satırdan başlayın.

```powershell
git clone https://github.com/ufukefekaya-tr/Omron-Sysmac-Studio-MCP.git C:\MCP\Omron
cd C:\MCP\Omron
py -3 -m venv .venv
.\.venv\Scripts\python.exe .\turkce\baslat.py --kontrol
```

Sonuçta `status` alanı `running`, `tools_exposed` değeri `2` olmalı. Bu kontrol yalnızca MCP bağlantısını sınar. Başlatıcı kaynak klasöründen çalışır ve diğer PLC yazılımlarını başlatmaz.

## MCP istemcisine bağlama

[Örnek JSON](turkce/istemci.json) içindeki `omron-sysmac` kaydını istemcinizin mevcut `mcpServers` alanına ekleyin. Klasörü değiştirdiyseniz iki mutlak yolu da düzeltin. İstemciniz başka biçim kullanıyorsa taşıma türü olarak **stdio**, komut olarak sanal ortamdaki Python'u, ilk argüman olarak başlatıcının tam yolunu seçin. İstemciyi yeniden başlatın.

İlk isteğiniz şöyle olabilir.

> Yalnızca sysmac_list_devices çağır. NX1P2-1040DT listede mi? Ardından örnek request.json içindeki program, variables ve rungs alanlarını sysmac_validate ile kontrol et. Dosyaya yazma.

İstemci klasörünüzü okuyamıyorsa [örnek dosyayı](examples/sysmac/01-digital-interlock/request.json) kendiniz ekleyin. `device` yalnızca yazma adımında kullanılır.

## İsteğe bağlı proje yazımı

Lisanslı Sysmac Studio bulunan Windows bilgisayarda aşağıdaki paketleri aynı sanal ortama kurun.

```powershell
.\.venv\Scripts\python.exe -m pip install pywinauto pywin32
```

1. Çalışmanızı kaydedip Sysmac Studio'yu kapatın. Başlatıcıyı normal kullanıcıyla çalıştırın.
2. İstemci ayarındaki `args` dizisine son öğe olarak `"--yaz"` ekleyin ve istemciyi yeniden başlatın. Bu seçenek masaüstünde proje oluşturma izni verir.
3. [Uygulama adımlarını](turkce/ORNEK.md) aynı MCP oturumunda izleyin. Otomasyon sırasında klavye ve fareyi kullanmayın. İlk denemede var olan bir projeyi veya `overwrite` seçeneğini kullanmayın.
4. Deneme sonunda `--yaz` seçeneğini kaldırın ve istemciyi yeniden başlatın.

## Kanıt ve sınırlar

[13 Aralık 2026 tarihli geliştirici kaydında](examples/sysmac/01-digital-interlock/native-evidence.json) beş ağ kaydedilip yeniden açıldı. Program0, PrimaryTask içinde ilk sırada ve başlangıç durumu Run olarak doğrulandı. İlk ve ikinci derlemede sıfır hata ve sıfır uyarı kaydedildi. Bu sonuç özgün geliştiricinin örneğine aittir. Simülasyon ve fiziksel PLC davranışı ölçülmedi.

Bu örnek eğitim içindir. Giriş ve çıkışlar yerel değişkenlerdir. Gerçek I/O eşlemesi, makine emniyeti ve devreye alma ayrı mühendislik çalışması gerektirir. Acil durdurma ve koruyucu kapı işlevlerini bu örnekle uygulamayın.

## Kaynak ve değişiklikler

Ufuk Efe Kaya, 23 Aralık 2026. [Wayan123/multi-plc-agent · 995a314e](https://github.com/Wayan123/multi-plc-agent/tree/995a314e99c9aa6c115d3cd7aa36e86edd5df2be) temel alındı. Bu README Türkçe Sysmac rehberi olarak yeniden düzenlendi. Beş Sysmac aracının açıklamaları ve kullanım talimatları çevrildi. Yalnızca Sysmac'ı başlatan Türkçe yardımcı, istemci ayarı ve uygulama kılavuzu eklendi. Özgün program mantığı, örnekler, test kayıtları ve diğer üreticilerin modülleri korundu.

[Apache-2.0](LICENSE) · [Telif ve atıflar](NOTICE) · [Özgün README](README.upstream.md). Bu bağımsız topluluk çalışması Omron tarafından yayımlanmamıştır. Sysmac Studio yazılımı ve lisansı pakete dahil değildir.
