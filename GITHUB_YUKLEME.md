# GitHub'a Yükleme - Yapılacaklar

Bu proje (`musteri_churn_projesi`) GitHub'a yüklenecek. Aşağıdaki adımları
sırayla uygula.

## Adım 1 — Git durumunu kontrol et
- `git status` çalıştır.
- Eğer git init hiç yapılmamışsa (hata veriyorsa), `git init` çalıştır.

## Adım 2 — .gitignore kontrolü
- `.gitignore` dosyasının `venv/`, `__pycache__/`, `*.pyc` satırlarını
  içerdiğini doğrula (zaten mevcut olmalı, sadece kontrol et, eksikse ekle).

## Adım 3 — Commit
- `git add .` çalıştır.
- `git commit -m "Müşteri churn tahmini - ilk teslim"` çalıştır.

## Adım 4 — GitHub'a yükleme
- Önce GitHub CLI kurulu mu kontrol et: `gh --version`
- Kuruluysa, giriş durumunu kontrol et: `gh auth status`
- Her ikisi de başarılıysa, aşağıdaki komutla PUBLIC bir repository
  oluştur, bu klasörle ilişkilendir ve otomatik push et:
  ```
  gh repo create musteri-churn-tahmini --public --source=. --remote=origin --push
  ```
- Eğer `gh` CLI kurulu değilse veya giriş yapılmamışsa:
  - Durumu net şekilde bildir.
  - GitHub.com üzerinden manuel repo oluşturulması için talimat ver
    (önerilen repo adı: `musteri-churn-tahmini`, public olmalı).
  - Repo linki verildikten sonra şu komutları çalıştır:
    ```
    git remote add origin <verilen-link>
    git branch -M main
    git push -u origin main
    ```

## Adım 5 — Özet
- İşlem tamamlanınca sadece şunları raporla:
  - Final repository linki
  - Push'un başarılı olduğunun doğrulaması
  - Uzun komut çıktılarını dökme, kısa ve net özet yeterli.
