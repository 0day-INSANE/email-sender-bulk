# EMAIL SENDER - MULTILINGUA & MULTI-PROVIDER

**Professional Email Sending Tool | Terminale Interattivo | 5 Lingue | Provider Internazionali**

---

## 📦 Contenuto Cartella

```
EMAIL_SENDER_COMPLETE/
├── email_sender_multilingua.py           ← PROGRAMMA PRINCIPALE
├── smtp_providers_config_EXAMPLE.json    ← Esempio configurazione provider
├── colleagues_example.txt                ← Esempio lista destinatari
├── EMAIL_SENDER_MANUALE_IT.pdf          ← Manuale Italiano
├── EMAIL_SENDER_MANUALE_EN.pdf          ← Manuale English
├── EMAIL_SENDER_MANUALE_RU.pdf          ← Manuale Русский
├── EMAIL_SENDER_MANUALE_ZH.pdf          ← Manuale 中文
├── EMAIL_SENDER_MANUALE_HI.pdf          ← Manuale हिंदी
└── README.md                            ← Questo file
```

---

## 🚀 QUICK START

### 1️⃣ Esegui il Programma
```bash
python3 email_sender_multilingua.py
```

### 2️⃣ Scegli Lingua (1-5)
- 🇮🇹 Italiano
- 🇬🇧 English
- 🇷🇺 Русский
- 🇨🇳 中文
- 🇮🇳 हिंदी

### 3️⃣ Segui il Menu Interattivo
- Seleziona provider SMTP
- Inserisci credenziali email
- Carica file TXT con destinatari
- Scrivi messaggio
- Invia!

---

## 📧 Provider SMTP Supportati

**6 Provider di Default + ILLIMITATI Provider Custom**

1. Gmail - smtp.gmail.com:587
2. Outlook - smtp-mail.outlook.com:587
3. Yahoo - smtp.mail.yahoo.com:587
4. Aruba - smtp.aruba.it:587 (Italia)
5. Infomaniak - mail.infomaniak.com:587
6. ProtonMail - smtp.protonmail.com:587

**Aggiungi Provider Custom:**
Modifica `smtp_providers_config.json` con provider da qualsiasi nazione!

---

## 🔧 Configurazione

### Per Aggiungere Provider Custom:

1. Copia il file di esempio:
```bash
cp smtp_providers_config_EXAMPLE.json smtp_providers_config.json
```

2. Modifica con i tuoi provider:
```json
{
  "providers": [
    {
      "name": "Mail.ru (Russia)",
      "host": "smtp.mail.ru",
      "port": 587,
      "info": "Russian email"
    }
  ]
}
```

3. Riavvia il programma - Appariranno nel menu!

---

## 📄 File Destinatari (TXT)

Crea un file con una email per riga:

```
amico1@gmail.com
amico2@example.com
collega@company.it
```

---

## ⚠️ DISCLAIMER

✅ USA LEGALMENTE per colleghi/amici con permesso
❌ VIETATO: spam, phishing, attività non autorizzate

---

## 📖 Documentazione Completa

Leggi i PDF manuali nella tua lingua per:
- Guida passo-passo
- Troubleshooting
- Esempi di utilizzo
- Come ottenere App Password

---

## ✨ Caratteristiche

✅ Menu interattivo multilingue (5 lingue)
✅ 6+ provider SMTP built-in
✅ Provider custom internazionali
✅ Validazione email automatica
✅ Report JSON dettagliato
✅ Zero dipendenze esterne
✅ Password sicure (non mostrate)
✅ Terminale colorato

---

## 📋 Requisiti

- Python 3.6+
- Account email con SMTP
- App Password (se usi 2FA)

---

## 👨‍💻 Autore

**0day Insane** - Network Security & Automation

---

**Versione 1.0 - Production Ready ✅**
