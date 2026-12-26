#!/usr/bin/env python3
"""Send a trade signal to Telegram, and fall back to WhatsApp if Telegram fails.

Settings come from environment variables, never from the code or the chat:

  Telegram (first choice)
    TELEGRAM_BOT_TOKEN   token from @BotFather
    TELEGRAM_CHAT_ID     your chat id (send /start to the bot, then open
                         https://api.telegram.org/bot<TOKEN>/getUpdates and read "chat":{"id":...})

  WhatsApp, option A: CallMeBot (free, for messages to yourself)
    WHATSAPP_PHONE       your number with country code, e.g. +48 000 000 000 (przykład)
    CALLMEBOT_APIKEY     the key CallMeBot sends you after you message it
                         (see https://www.callmebot.com/blog/free-api-whatsapp-messages/)

  WhatsApp, option B: Meta WhatsApp Cloud API (official, needs a Meta business app)
    WHATSAPP_TOKEN, WHATSAPP_PHONE_NUMBER_ID, WHATSAPP_TO

Usage:  python3 notify.py "text"      (or import send() from another script)
Exit 0 when one channel delivered the message.
"""
import html as _html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


def _post(url, data, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.status, r.read().decode("utf-8", "replace")


def telegram(text, html=False, kanal=None, przyciski=None):
    token = (os.environ.get("TELEGRAM_BOT_TOKEN") or "").strip()
    # 6.8: TELEGRAM_CHAT_ID_IKE (optional secret) sends IKE messages to their own group; otherwise the main chat
    chat = ((os.environ.get("TELEGRAM_CHAT_ID_%s" % kanal.upper()) if kanal else "") or
            os.environ.get("TELEGRAM_CHAT_ID") or "").strip()
    if not (token and chat):
        raise RuntimeError("TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set")
    # never put the token itself in an error message
    if not re.fullmatch(r"\d{5,}:[A-Za-z0-9_-]{30,}", token):
        raise RuntimeError("TELEGRAM_BOT_TOKEN has the wrong shape: expected digits, a colon, then ~35 "
                           "letters/digits (it holds %d characters%s)" % (len(token), ", with spaces" if " " in token else ""))
    if not re.fullmatch(r"-?\d+", chat):
        raise RuntimeError("TELEGRAM_CHAT_ID must be only digits (it holds %d characters)" % len(chat))
    fields = {"chat_id": chat, "text": text}
    if html:
        fields["parse_mode"] = "HTML"
    if przyciski:   # 6.1: a keyboard of command buttons under the input field
        fields["reply_markup"] = json.dumps({"keyboard": [[{"text": b} for b in rzad] for rzad in przyciski],
                                             "resize_keyboard": True, "is_persistent": True})
    body = urllib.parse.urlencode(fields).encode()
    try:
        status, resp = _post("https://api.telegram.org/bot%s/sendMessage" % token, body)
    except urllib.error.HTTPError as e:
        hint = {401: "wrong token", 400: "wrong chat id, or /start not sent to the bot", 403: "the bot is blocked"}
        raise RuntimeError("Telegram answered %s (%s)" % (e.code, hint.get(e.code, "error"))) from None
    except Exception as e:
        raise RuntimeError("Telegram unreachable: %s" % type(e).__name__) from None
    if status != 200 or not json.loads(resp).get("ok"):
        raise RuntimeError("Telegram answered %s" % status)


def telegram_file(path, caption="", kind="photo"):
    """Send a picture (kind='photo') or a file (kind='document') with an HTML caption to the Telegram chat."""
    import uuid
    token = (os.environ.get("TELEGRAM_BOT_TOKEN") or "").strip()
    chat = (os.environ.get("TELEGRAM_CHAT_ID") or "").strip()
    if not (token and chat):
        raise RuntimeError("TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set")
    b = uuid.uuid4().hex
    parts = []
    for k, v in (("chat_id", chat), ("caption", caption[:1024]), ("parse_mode", "HTML")):
        parts.append(('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, k, v)).encode())
    name = os.path.basename(path)
    ctype = "image/png" if name.endswith(".png") else "text/csv" if name.endswith(".csv") else \
        "text/calendar" if name.endswith(".ics") else "text/csv" if name.endswith(".csv") else "application/octet-stream"
    parts.append(('--%s\r\nContent-Disposition: form-data; name="%s"; filename="%s"\r\nContent-Type: %s\r\n\r\n'
                  % (b, kind, name, ctype)).encode() + open(path, "rb").read() + b"\r\n")
    parts.append(("--%s--\r\n" % b).encode())
    method = "sendPhoto" if kind == "photo" else "sendDocument"
    try:
        status, resp = _post("https://api.telegram.org/bot%s/%s" % (token, method), b"".join(parts),
                             {"Content-Type": "multipart/form-data; boundary=%s" % b})
    except urllib.error.HTTPError as e:
        raise RuntimeError("Telegram answered %s" % e.code) from None
    except Exception as e:
        raise RuntimeError("Telegram unreachable: %s" % type(e).__name__) from None
    if status != 200 or not json.loads(resp).get("ok"):
        raise RuntimeError("Telegram answered %s" % status)


def find_groups():
    """Groups and channels the bot was added to, from Telegram's recent updates (last 24 h): {chat_id: title}."""
    token = (os.environ.get("TELEGRAM_BOT_TOKEN") or "").strip()
    try:
        with urllib.request.urlopen("https://api.telegram.org/bot%s/getUpdates" % token, timeout=20) as r:
            updates = json.loads(r.read()).get("result", [])
    except Exception as e:
        raise RuntimeError("Telegram unreachable: %s" % type(e).__name__) from None
    found = {}
    for u in updates:
        for key in ("message", "my_chat_member", "channel_post", "chat_member"):
            chat = (u.get(key) or {}).get("chat") or {}
            if chat.get("type") in ("group", "supergroup", "channel"):
                found[str(chat["id"])] = chat.get("title") or "bez nazwy"
    return found


def report_groups():
    """Send the found group numbers to the owner's private chat and a hello to each group.
    Nothing identifying is printed, because the Actions log of a public repository is public."""
    groups = find_groups()
    if not groups:
        telegram("Nie znalazłem żadnej grupy. Dodaj bota do grupy (albo napisz w niej cokolwiek) i uruchom to jeszcze raz w ciągu 24 godzin.")
        print("grup: 0")
        return
    lines = ["Znalazłem grupy z Twoim botem:"]
    for gid, title in groups.items():
        lines.append("„%s”: %s" % (title, gid))
    lines.append("\nSkopiuj numer (razem z minusem) i wpisz go w GitHubie: Settings → Secrets and variables → Actions → "
                 "TELEGRAM_CHAT_ID → Update. Od tej chwili sygnały pójdą do grupy.")
    telegram("\n".join(lines))
    old = os.environ.get("TELEGRAM_CHAT_ID")
    for gid in groups:
        os.environ["TELEGRAM_CHAT_ID"] = gid
        try:
            telegram("👋 Bot sygnałów podłączony do tej grupy. Wiadomości są papierowe (bez prawdziwych pieniędzy) "
                     "i nie są poradą inwestycyjną.")
        except RuntimeError:
            pass
    os.environ["TELEGRAM_CHAT_ID"] = old or ""
    print("grup:", len(groups))


def whatsapp_callmebot(text):
    phone, key = os.environ.get("WHATSAPP_PHONE"), os.environ.get("CALLMEBOT_APIKEY")
    if not (phone and key):
        raise RuntimeError("WHATSAPP_PHONE / CALLMEBOT_APIKEY not set")
    q = urllib.parse.urlencode({"phone": phone, "text": text, "apikey": key})
    with urllib.request.urlopen("https://api.callmebot.com/whatsapp.php?" + q, timeout=20) as r:
        if r.status != 200:
            raise RuntimeError("CallMeBot answered %s" % r.status)


def whatsapp_cloud(text):
    tok = os.environ.get("WHATSAPP_TOKEN")
    pid = os.environ.get("WHATSAPP_PHONE_NUMBER_ID")
    to = os.environ.get("WHATSAPP_TO")
    if not (tok and pid and to):
        raise RuntimeError("WHATSAPP_TOKEN / WHATSAPP_PHONE_NUMBER_ID / WHATSAPP_TO not set")
    body = json.dumps({"messaging_product": "whatsapp", "to": to, "type": "text",
                       "text": {"body": text}}).encode()
    status, _ = _post("https://graph.facebook.com/v21.0/%s/messages" % pid, body,
                      {"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    if status not in (200, 201):
        raise RuntimeError("WhatsApp Cloud API answered %s" % status)


CHANNELS = (("Telegram", telegram), ("WhatsApp (CallMeBot)", whatsapp_callmebot),
            ("WhatsApp (Cloud API)", whatsapp_cloud))


def plain(text):
    """Telegram HTML to plain text, for the WhatsApp fallbacks."""
    return _html.unescape(re.sub(r"</?[a-z]+>", "", text))


def _zapisz_wyslanie():
    """Mark that this workflow sent something today (status/wyslane-<workflow>.txt), for the evening 'quiet day' note."""
    try:
        import datetime as dt
        from zoneinfo import ZoneInfo
        nazwa = re.sub(r"[^a-z0-9-]", "", (os.environ.get("GITHUB_WORKFLOW") or "lokalnie").lower()) or "inne"
        kat = os.path.join(os.path.dirname(os.path.abspath(__file__)), "status")
        os.makedirs(kat, exist_ok=True)
        open(os.path.join(kat, "wyslane-%s.txt" % nazwa), "w").write(dt.datetime.now(ZoneInfo("Europe/Warsaw")).date().isoformat())
    except Exception:
        pass


def send(text, html=False, kanal=None, przyciski=None):
    """Try each channel in order; return the name of the one that worked, or raise.
    html=True: text uses Telegram's HTML tags (<b>, <i>); other channels get it without them."""
    errors = []
    for name, fn in CHANNELS:
        try:
            if fn is telegram:
                fn(text, html=html, kanal=kanal, przyciski=przyciski)
            else:
                fn(plain(text) if html else text)
            _zapisz_wyslanie()
            return name
        except Exception as e:  # missing settings or a refused request: try the next channel
            errors.append("%s: %s" % (name, e))
    raise RuntimeError("no channel delivered the message:\n  " + "\n  ".join(errors))


def _n(x):
    """Polish number format: 155,35"""
    return ("%.2f" % x).replace(".", ",")


def esc(x):
    return _html.escape(str(x), quote=False)


def signal_html(kind, symbol, name, price, stop=None, target=None, details=(), odds=None, extra=()):
    """A KUP / SPRZEDAJ message in Telegram HTML. Telegram has no text colours, so coloured
    emoji stand in for them: 🟢 KUP, 🔴 SPRZEDAJ, 🔵 price, 🛑 stop-loss, 🎯 target,
    🟩 / 🟧 the historical share of winning / losing trades, 🩷 the reason to sell, 🟣 the mood."""
    head = "🟢 <b>KUP</b>" if kind == "KUP" else "🔴 <b>SPRZEDAJ</b>"
    parts = [head + "\n<b>%s</b> (%s)\n🔵 Cena: %s USD" % (esc(name or symbol), esc(symbol), _n(price))]
    levels = []
    if stop is not None:
        levels.append("🛑 Stop-loss: %s" % _n(stop))
    if target is not None:
        levels.append("🎯 Cel: %s" % _n(target))
    def line(d):  # "Powód:" stands out: Telegram has no font sizes, so bold capitals and a pink marker
        if d.startswith("Powód:"):
            return "🩷 <b>POWÓD:</b> <b>%s</b>" % esc(d[len("Powód:"):].strip())
        return esc(d)
    if levels or details:
        parts.append("\n".join(levels + [line(d) for d in details]))
    if odds:
        win, n = odds[0], odds[1]
        src = odds[2] if len(odds) > 2 else "podobnych"
        parts.append("🟩 Zysk w historii: %d%% transakcji %s\n🟧 Strata w historii: %d%% transakcji %s\n"
                     "<i>(backtest na %s transakcjach, nie prognoza)</i>" % (
                         round(100 * win), esc(src), 100 - round(100 * win), esc(src), "{:,}".format(n).replace(",", " ")))
        ev = odds[3] if len(odds) > 3 else None
        if ev and "avg_win_R" in ev:   # expected value: win share × average win − loss share × average loss
            e = ev["avg_R"]
            f = lambda x, d=2: ("%+.*f" % (d, x)).replace(".", ",").replace("-", "−")
            parts[-1] += ("\n📐 Wartość oczekiwana: <b>%sR</b> na transakcję (ok. %s USD przy ryzyku 50 USD)\n"
                          "   zysk średnio %sR, strata średnio %sR" % (f(e), f(50 * e, 0), f(ev["avg_win_R"]), f(ev["avg_loss_R"])))
            if e < 0:
                parts[-1] += "\n   <i>wartość ujemna: w historii ta grupa spółek traciła</i>"
    if extra:
        bold = lambda e: "🟣 <b>Nastroje:</b>" + esc(e[len("Nastroje:"):]) if e.startswith("Nastroje:") else esc(e)
        parts.append("\n".join(bold(e) for e in extra))
    if kind == "KUP":
        parts.append(CZEKAJ_POZYCJA)
    parts.append("<i>To sygnał z reguły ORB, nie porada inwestycyjna. Decyzja należy do Ciebie.</i>")
    return "\n\n".join(parts)


# krach/WYNIKI.md (26.12.2026): the chance of being in profit grows with time; short term is nearly a coin toss.
CZEKAJ_POZYCJA = ("⏳ <b>Nowa pozycja = czekaj.</b> Na krótką metę to prawie rzut monetą (indeks USA: 54% szans na plus po 1 dniu, "
                  "66% po miesiącu, 82% po roku). Zysk, nawet połowiczny, wymaga cierpliwości: nie zamykaj w nerwach, "
                  "trzymaj się stop-lossa i celu.")


if __name__ == "__main__":
    msg = " ".join(sys.argv[1:]) or "Test powiadomień trading-bot"
    try:
        print("sent via", send(msg))
    except RuntimeError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
