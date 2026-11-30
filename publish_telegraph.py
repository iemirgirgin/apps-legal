import json
import sys
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

API = "https://api.telegra.ph/"


def post(method, **params):
    data = urllib.parse.urlencode(params).encode("utf-8")
    req = urllib.request.Request(API + method, data=data)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def p(text):
    return {"tag": "p", "children": [text]}


def h(text):
    return {"tag": "h4", "children": [text]}


content = [
    p("Uygulama: Kağıt & Kalem: Cep Defteri (com.emirgirgin.kagitkalem)"),
    p("Son güncelleme: 30 Kasım 2026 · İletişim: dev.emirgirgin@gmail.com"),
    h("1. Temel ilke"),
    p(
        "Kağıt & Kalem: Cep Defteri, çevrimdışı öncelikli (offline-first) bir kareli "
        "cep defteri oyunları koleksiyonudur. Uygulamayı oynamak için hesap açmanız "
        "veya kişisel bilgilerinizi paylaşmanız gerekmez. Uygulama bir sunucuya "
        "kullanıcı verisi göndermez."
    ),
    h("2. Cihazda saklanan veriler"),
    p(
        "Oyun bazlı skor çetelesi, günlük oyun serisi, dil ve ses tercihleri yalnızca "
        "cihazınızda (SharedPreferences) saklanır. Bu veriler hiçbir üçüncü tarafa "
        "aktarılmaz, satılmaz veya sunucuya yüklenmez."
    ),
    h("3. Veri silme"),
    p(
        "Uygulama içindeki Skor Çetelesi > Çeteleyi Sıfırla düğmesiyle tüm yerel "
        "istatistiklerinizi anında silebilirsiniz. Uygulamayı kaldırdığınızda "
        "cihazdaki tüm veriler kalıcı olarak silinir."
    ),
    h("4. Reklamlar ve uygulama içi satın alma"),
    p(
        "Ücretsiz sürümde Google AdMob reklamları gösterilebilir. Tek seferlik Ömür "
        "Boyu Pro Cep Defteri (com.emirgirgin.kagitkalem.pro_all) satın alındığında "
        "geçiş reklamları kalıcı olarak kapatılır. Ödeme işlemleri doğrudan Google "
        "Play veya Apple App Store tarafından yürütülür; kart bilgileriniz geliştirici "
        "tarafından görülmez ve saklanmaz. Satın alımlar uygulama içinden geri "
        "yüklenebilir."
    ),
    h("5. Reklam hizmetinin işlediği veriler"),
    p(
        "AdMob; reklam göstermek, performansı ölçmek ve dolandırıcılığı önlemek için "
        "cihazın reklam kimliğini, IP adresini (ve buradan tahmin edilen yaklaşık "
        "konumu), reklam etkileşimlerini ve teşhis bilgilerini işler. Bu veriler "
        "Google LLC ile paylaşılır ve aktarım sırasında şifrelenir. Avrupa Ekonomik "
        "Alanı, Birleşik Krallık ve İsviçre'deki kullanıcılara ilk açılışta Google'ın "
        "onay formu gösterilir. Reklam kimliğinizi Android ayarlarından "
        "sıfırlayabilir veya kişiselleştirilmiş reklamları kapatabilirsiniz."
    ),
    h("6. Çocuklar"),
    p(
        "Uygulama genel izleyici kitlesine yöneliktir, çocuklara özel olarak "
        "tasarlanmamıştır. Bilerek 13 yaşın altındaki kullanıcılardan kişisel veri "
        "toplanmaz."
    ),
    h("7. English summary"),
    p(
        "Paper &amp; Pen: Pocket Notebook is an offline-first collection of grid "
        "notebook games. No account is required. Score ledger, daily streak, language "
        "and sound settings are stored only on your device (SharedPreferences) and are "
        "never uploaded. The free version may show Google AdMob ads, which process the "
        "advertising ID, IP address, ad interactions and diagnostics; this data is "
        "shared with Google LLC and encrypted in transit. A one-time Lifetime Pro "
        "purchase removes interstitial ads. Billing is handled by Google Play or the "
        "App Store. You can reset all local data from the Score Ledger tab or by "
        "uninstalling the app."
    ),
    h("8. İletişim"),
    p("Soru ve talepleriniz için: dev.emirgirgin@gmail.com"),
]

acc = post("createAccount", short_name="kagitkalem", author_name="Kağıt & Kalem")
token = acc["result"]["access_token"]

page = post(
    "createPage",
    access_token=token,
    title="Kağıt & Kalem: Cep Defteri — Gizlilik Politikası",
    author_name="Kağıt & Kalem",
    content=json.dumps(content, ensure_ascii=False),
    return_content="false",
)
print(page["result"]["url"])
with open(r"C:\projects\legal_hub\telegraph.txt", "w", encoding="utf-8") as f:
    f.write(page["result"]["url"] + "\n")
