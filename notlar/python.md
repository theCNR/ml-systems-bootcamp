# Python notları

- Çok anahtarlı sıralama: `key=lambda x: (-x[1], x[0])`. Negatif alma sadece sayılarda çalışır; metinde stable sort ile iki kez sırala.
- Türkçe karakterler Unicode sırasına göre sıralanır (Ç, Z'den sonra gelir).
- `Counter(...).most_common(n)`: beraberlikte ilk görülen öne geçer.
- Gerçek metinde önce temizle: `re.findall(r"\w+", metin.lower())`.
- Generator bellek kullanımı O(1); sonsuz generator'dan `itertools.islice` ile parça al.
- Süre ölçmek için `time.time()` değil `time.perf_counter()`.
- Decorator'da `@functools.wraps(func)` kullan, yoksa fonksiyon adı kaybolur.
- GPU'da süre ölçerken önce `torch.cuda.synchronize()`.
