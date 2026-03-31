#!/usr/bin/env python3
"""
EMAIL SENDER - MULTILINGUA v3
Supporta: Italiano, Inglese, Russo, Cinese, Hindi

DISCLAIMER:
Use only for sending to people you know (colleagues, friends)
With their PERMISSION for LEGITIMATE purposes
NOT for spam, phishing or unauthorized activities

Author: 0day Insane
License: Educational - Personal Use Only
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import sys
import os
from pathlib import Path
import json
from datetime import datetime
import getpass
from typing import List, Dict, Tuple

# ANSI Colors
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# TRANSLATIONS
TRANSLATIONS = {
    'it': {
        'language': 'Italiano',
        'select_language': 'Seleziona lingua',
        'main_menu': 'MENU PRINCIPALE',
        'disclaimer': 'DISCLAIMER IMPORTANTE',
        'disclaimer_text': 'Questo tool serve SOLO per mandare email a colleghi/amici che ti hanno PERMESSO di contattare per scopi LEGITTIMI.\nNon è legale usarlo per spam, phishing o attività non autorizzate.',
        'options': 'OPZIONI',
        'select_provider': 'Seleziona provider SMTP',
        'insert_credentials': 'Inserisci credenziali email',
        'load_recipients': 'Carica lista destinatari (TXT)',
        'write_message': 'Scrivi messaggio',
        'show_summary': 'Visualizza riepilogo',
        'send_email': 'INVIA EMAIL',
        'show_custom_guide': 'Mostra come aggiungere provider custom',
        'exit': 'Esci',
        'choose_option': 'Scegli opzione: ',
        'available_providers': 'Provider disponibili: ',
        'select_provider_num': 'Scegli provider: ',
        'provider_selected': 'Provider selezionato: ',
        'invalid_choice': 'Scelta non valida',
        'press_enter': 'Premi ENTER per continuare...',
        'select_provider_first': 'Devi selezionare un provider prima!',
        'provider': 'Provider: ',
        'info': 'Info: ',
        'email': 'Email: ',
        'password': 'Password (non verrà mostrata): ',
        'credentials_saved': 'Credenziali inserite per ',
        'file_not_found': 'File non trovato: ',
        'insert_file_path': 'Inserisci percorso file TXT (es: colleagues.txt): ',
        'loaded_recipients': 'Caricati ',
        'recipients_count': ' destinatari:',
        'file_empty': 'File vuoto!',
        'and_others': ' ... e altri ',
        'error_loading': 'Errore caricamento file: ',
        'subject': 'Oggetto: ',
        'message_text': 'Messaggio (scrivi END su riga nuova per terminare):',
        'message_saved': 'Messaggio salvato',
        'summary': 'RIEPILOGO',
        'summary_provider': 'Provider:',
        'summary_email': 'Email:',
        'summary_recipients': 'Destinatari:',
        'not_selected': 'Non selezionato',
        'not_inserted': 'Non inserita',
        'email_loaded': ' email caricate',
        'subject_label': 'Oggetto:',
        'not_set': 'Non impostato',
        'message_preview': 'Messaggio preview:',
        'send_emails_header': 'INVIO EMAIL',
        'validation': 'Validazione indirizzi...',
        'invalid_emails': ' email non valide (scartate):',
        'no_valid': 'Nessun indirizzo valido!',
        'valid_ready': ' email valide pronti per l\'invio',
        'confirm_send': 'Sei sicuro? Digita \'SI\' per confermare: ',
        'cancelled': 'Invio annullato',
        'connecting': 'Connessione a ',
        'connected': 'Connesso a ',
        'authenticating': 'Autenticazione...',
        'authenticated': 'Autenticazione riuscita',
        'sending': 'Invio in corso...',
        'sent': 'Inviati: ',
        'failed': 'Falliti: ',
        'errors': 'Errori:',
        'report_saved': 'Report salvato: ',
        'auth_error': 'Errore autenticazione - controlla email/password!',
        'smtp_error': 'Errore SMTP: ',
        'need_credentials': 'Devi inserire credenziali!',
        'need_recipients': 'Devi caricare una lista destinatari!',
        'need_message': 'Devi impostare oggetto e messaggio!',
        'thank_you': 'Grazie! Arrivederci! 👋',
        'interrupted': 'Programma interrotto da utente',
        'custom_guide': 'AGGIUNGERE PROVIDER CUSTOM',
        'custom_guide_text': 'Come aggiungere provider personalizzati da altri paesi...',
    },
    'en': {
        'language': 'English',
        'select_language': 'Select language',
        'main_menu': 'MAIN MENU',
        'disclaimer': 'IMPORTANT DISCLAIMER',
        'disclaimer_text': 'This tool is ONLY for sending emails to people you know (colleagues, friends) who have PERMITTED you to contact for LEGITIMATE purposes.\nIt is NOT legal to use it for spam, phishing or unauthorized activities.',
        'options': 'OPTIONS',
        'select_provider': 'Select SMTP provider',
        'insert_credentials': 'Insert email credentials',
        'load_recipients': 'Load recipients list (TXT)',
        'write_message': 'Write message',
        'show_summary': 'Show summary',
        'send_email': 'SEND EMAIL',
        'show_custom_guide': 'Show how to add custom providers',
        'exit': 'Exit',
        'choose_option': 'Choose option: ',
        'available_providers': 'Available providers: ',
        'select_provider_num': 'Choose provider: ',
        'provider_selected': 'Provider selected: ',
        'invalid_choice': 'Invalid choice',
        'press_enter': 'Press ENTER to continue...',
        'select_provider_first': 'You must select a provider first!',
        'provider': 'Provider: ',
        'info': 'Info: ',
        'email': 'Email: ',
        'password': 'Password (will not be shown): ',
        'credentials_saved': 'Credentials saved for ',
        'file_not_found': 'File not found: ',
        'insert_file_path': 'Insert TXT file path (e.g: colleagues.txt): ',
        'loaded_recipients': 'Loaded ',
        'recipients_count': ' recipients:',
        'file_empty': 'File is empty!',
        'and_others': ' ... and ',
        'error_loading': 'Error loading file: ',
        'subject': 'Subject: ',
        'message_text': 'Message (type END on new line to finish):',
        'message_saved': 'Message saved',
        'summary': 'SUMMARY',
        'summary_provider': 'Provider:',
        'summary_email': 'Email:',
        'summary_recipients': 'Recipients:',
        'not_selected': 'Not selected',
        'not_inserted': 'Not inserted',
        'email_loaded': ' emails loaded',
        'subject_label': 'Subject:',
        'not_set': 'Not set',
        'message_preview': 'Message preview:',
        'send_emails_header': 'SENDING EMAILS',
        'validation': 'Validating addresses...',
        'invalid_emails': ' invalid emails (skipped):',
        'no_valid': 'No valid addresses!',
        'valid_ready': ' valid emails ready to send',
        'confirm_send': 'Are you sure? Type \'YES\' to confirm: ',
        'cancelled': 'Send cancelled',
        'connecting': 'Connecting to ',
        'connected': 'Connected to ',
        'authenticating': 'Authenticating...',
        'authenticated': 'Authentication successful',
        'sending': 'Sending in progress...',
        'sent': 'Sent: ',
        'failed': 'Failed: ',
        'errors': 'Errors:',
        'report_saved': 'Report saved: ',
        'auth_error': 'Authentication error - check email/password!',
        'smtp_error': 'SMTP error: ',
        'need_credentials': 'You must insert credentials!',
        'need_recipients': 'You must load a recipients list!',
        'need_message': 'You must set subject and message!',
        'thank_you': 'Thank you! Goodbye! 👋',
        'interrupted': 'Program interrupted by user',
        'custom_guide': 'ADD CUSTOM PROVIDERS',
        'custom_guide_text': 'How to add custom providers from other countries...',
    },
    'ru': {
        'language': 'Русский',
        'select_language': 'Выберите язык',
        'main_menu': 'ГЛАВНОЕ МЕНЮ',
        'disclaimer': 'ВАЖНОЕ УВЕДОМЛЕНИЕ',
        'disclaimer_text': 'Этот инструмент предназначен ТОЛЬКО для отправки электронных писем людям, которых вы знаете (коллегам, друзьям), которые РАЗРЕШИЛИ вам связываться в ЗАКОННЫХ целях.\nНЕ допускается использовать его для спама, фишинга или несанкционированной деятельности.',
        'options': 'ОПЦИИ',
        'select_provider': 'Выберите поставщика SMTP',
        'insert_credentials': 'Введите учетные данные электронной почты',
        'load_recipients': 'Загрузить список получателей (TXT)',
        'write_message': 'Написать сообщение',
        'show_summary': 'Показать резюме',
        'send_email': 'ОТПРАВИТЬ ПИСЬМО',
        'show_custom_guide': 'Показать, как добавить пользовательские провайдеры',
        'exit': 'Выход',
        'choose_option': 'Выберите опцию: ',
        'available_providers': 'Доступные провайдеры: ',
        'select_provider_num': 'Выберите провайдера: ',
        'provider_selected': 'Провайдер выбран: ',
        'invalid_choice': 'Неверный выбор',
        'press_enter': 'Нажмите ENTER для продолжения...',
        'select_provider_first': 'Вы должны сначала выбрать провайдера!',
        'provider': 'Провайдер: ',
        'info': 'Информация: ',
        'email': 'Электронная почта: ',
        'password': 'Пароль (не будет показан): ',
        'credentials_saved': 'Учетные данные сохранены для ',
        'file_not_found': 'Файл не найден: ',
        'insert_file_path': 'Введите путь к файлу TXT (например: colleagues.txt): ',
        'loaded_recipients': 'Загружено ',
        'recipients_count': ' получателей:',
        'file_empty': 'Файл пуст!',
        'and_others': ' ... и еще ',
        'error_loading': 'Ошибка при загрузке файла: ',
        'subject': 'Тема: ',
        'message_text': 'Сообщение (введите END на новой строке для завершения):',
        'message_saved': 'Сообщение сохранено',
        'summary': 'РЕЗЮМЕ',
        'summary_provider': 'Провайдер:',
        'summary_email': 'Электронная почта:',
        'summary_recipients': 'Получатели:',
        'not_selected': 'Не выбран',
        'not_inserted': 'Не введен',
        'email_loaded': ' писем загружено',
        'subject_label': 'Тема:',
        'not_set': 'Не установлено',
        'message_preview': 'Предпросмотр сообщения:',
        'send_emails_header': 'ОТПРАВКА ПИСЕМ',
        'validation': 'Проверка адресов...',
        'invalid_emails': ' неверные адреса электронной почты (пропущены):',
        'no_valid': 'Нет действительных адресов!',
        'valid_ready': ' действительных писем готовы к отправке',
        'confirm_send': 'Вы уверены? Введите \'ДА\' для подтверждения: ',
        'cancelled': 'Отправка отменена',
        'connecting': 'Подключение к ',
        'connected': 'Подключено к ',
        'authenticating': 'Аутентификация...',
        'authenticated': 'Аутентификация успешна',
        'sending': 'Отправка в процессе...',
        'sent': 'Отправлено: ',
        'failed': 'Ошибок: ',
        'errors': 'Ошибки:',
        'report_saved': 'Отчет сохранен: ',
        'auth_error': 'Ошибка аутентификации - проверьте электронную почту/пароль!',
        'smtp_error': 'Ошибка SMTP: ',
        'need_credentials': 'Вы должны ввести учетные данные!',
        'need_recipients': 'Вы должны загрузить список получателей!',
        'need_message': 'Вы должны установить тему и сообщение!',
        'thank_you': 'Спасибо! До свидания! 👋',
        'interrupted': 'Программа прервана пользователем',
        'custom_guide': 'ДОБАВИТЬ ПОЛЬЗОВАТЕЛЬСКИЕ ПРОВАЙДЕРЫ',
        'custom_guide_text': 'Как добавить пользовательские провайдеры из других стран...',
    },
    'zh': {
        'language': '中文',
        'select_language': '选择语言',
        'main_menu': '主菜单',
        'disclaimer': '重要免责声明',
        'disclaimer_text': '该工具仅用于向您认识的人（同事、朋友）发送电子邮件，他们已PERMITTED您为合法目的联系。\n禁止用于垃圾邮件、网络钓鱼或未经授权的活动。',
        'options': '选项',
        'select_provider': '选择SMTP提供商',
        'insert_credentials': '插入电子邮件凭据',
        'load_recipients': '加载收件人列表 (TXT)',
        'write_message': '写消息',
        'show_summary': '显示摘要',
        'send_email': '发送电子邮件',
        'show_custom_guide': '显示如何添加自定义提供商',
        'exit': '退出',
        'choose_option': '选择选项: ',
        'available_providers': '可用提供商: ',
        'select_provider_num': '选择提供商: ',
        'provider_selected': '选定的提供商: ',
        'invalid_choice': '选择无效',
        'press_enter': '按ENTER继续...',
        'select_provider_first': '您必须先选择提供商！',
        'provider': '提供商: ',
        'info': '信息: ',
        'email': '电子邮件: ',
        'password': '密码（不会显示）: ',
        'credentials_saved': '凭据已保存为 ',
        'file_not_found': '找不到文件: ',
        'insert_file_path': '输入TXT文件路径（例如：colleagues.txt）: ',
        'loaded_recipients': '已加载 ',
        'recipients_count': ' 收件人:',
        'file_empty': '文件为空！',
        'and_others': ' ... 和另外 ',
        'error_loading': '加载文件时出错: ',
        'subject': '主题: ',
        'message_text': '消息（在新行中输入END以完成）:',
        'message_saved': '消息已保存',
        'summary': '摘要',
        'summary_provider': '提供商:',
        'summary_email': '电子邮件:',
        'summary_recipients': '收件人:',
        'not_selected': '未选择',
        'not_inserted': '未输入',
        'email_loaded': ' 封电子邮件已加载',
        'subject_label': '主题:',
        'not_set': '未设置',
        'message_preview': '消息预览:',
        'send_emails_header': '发送电子邮件',
        'validation': '验证地址...',
        'invalid_emails': ' 无效的电子邮件地址（已跳过）:',
        'no_valid': '没有有效的地址！',
        'valid_ready': ' 有效的电子邮件准备发送',
        'confirm_send': '您确定吗？输入"是"以确认: ',
        'cancelled': '发送已取消',
        'connecting': '连接到 ',
        'connected': '已连接到 ',
        'authenticating': '正在验证...',
        'authenticated': '验证成功',
        'sending': '发送中...',
        'sent': '已发送: ',
        'failed': '失败: ',
        'errors': '错误:',
        'report_saved': '报告已保存: ',
        'auth_error': '身份验证错误 - 检查电子邮件/密码！',
        'smtp_error': 'SMTP错误: ',
        'need_credentials': '您必须输入凭据！',
        'need_recipients': '您必须加载收件人列表！',
        'need_message': '您必须设置主题和消息！',
        'thank_you': '谢谢！再见！ 👋',
        'interrupted': '程序被用户中断',
        'custom_guide': '添加自定义提供商',
        'custom_guide_text': '如何从其他国家添加自定义提供商...',
    },
    'hi': {
        'language': 'हिंदी',
        'select_language': 'भाषा चुनें',
        'main_menu': 'मुख्य मेनू',
        'disclaimer': 'महत्वपूर्ण अस्वीकरण',
        'disclaimer_text': 'यह उपकरण केवल उन लोगों को ईमेल भेजने के लिए है जिन्हें आप जानते हैं (सहकर्मी, मित्र) जिन्होंने वैध उद्देश्यों के लिए आपको संपर्क करने की अनुमति दी है।\nस्पैम, फिशिंग या अनाधिकृत गतिविधियों के लिए इसका उपयोग करना ILLEGAL है।',
        'options': 'विकल्प',
        'select_provider': 'SMTP प्रदाता चुनें',
        'insert_credentials': 'ईमेल क्रेडेंशियल डालें',
        'load_recipients': 'प्राप्तकर्ता सूची लोड करें (TXT)',
        'write_message': 'संदेश लिखें',
        'show_summary': 'सारांश दिखाएं',
        'send_email': 'ईमेल भेजें',
        'show_custom_guide': 'कस्टम प्रदाता जोड़ने का तरीका दिखाएं',
        'exit': 'बाहर निकलें',
        'choose_option': 'विकल्प चुनें: ',
        'available_providers': 'उपलब्ध प्रदाता: ',
        'select_provider_num': 'प्रदाता चुनें: ',
        'provider_selected': 'चयनित प्रदाता: ',
        'invalid_choice': 'अमान्य विकल्प',
        'press_enter': 'जारी रखने के लिए ENTER दबाएं...',
        'select_provider_first': 'आपको पहले एक प्रदाता चुनना होगा!',
        'provider': 'प्रदाता: ',
        'info': 'जानकारी: ',
        'email': 'ईमेल: ',
        'password': 'पासवर्ड (दिखाया नहीं जाएगा): ',
        'credentials_saved': 'क्रेडेंशियल सहेजे गए ',
        'file_not_found': 'फ़ाइल नहीं मिली: ',
        'insert_file_path': 'TXT फ़ाइल पथ दर्ज करें (उदा: colleagues.txt): ',
        'loaded_recipients': 'लोड किए गए ',
        'recipients_count': ' प्राप्तकर्ता:',
        'file_empty': 'फ़ाइल खाली है!',
        'and_others': ' ... और ',
        'error_loading': 'फ़ाइल लोड करने में त्रुटि: ',
        'subject': 'विषय: ',
        'message_text': 'संदेश (समाप्त करने के लिए नई पंक्ति में END टाइप करें):',
        'message_saved': 'संदेश सहेजा गया',
        'summary': 'सारांश',
        'summary_provider': 'प्रदाता:',
        'summary_email': 'ईमेल:',
        'summary_recipients': 'प्राप्तकर्ता:',
        'not_selected': 'चयनित नहीं',
        'not_inserted': 'डाला नहीं गया',
        'email_loaded': ' ईमेल लोड किए गए',
        'subject_label': 'विषय:',
        'not_set': 'सेट नहीं किया गया',
        'message_preview': 'संदेश पूर्वावलोकन:',
        'send_emails_header': 'ईमेल भेजना',
        'validation': 'पते सत्यापित कर रहे हैं...',
        'invalid_emails': ' अमान्य ईमेल पते (छोड़े गए):',
        'no_valid': 'कोई वैध पता नहीं!',
        'valid_ready': ' वैध ईमेल भेजने के लिए तैयार',
        'confirm_send': 'क्या आप सुनिश्चित हैं? पुष्टि करने के लिए \'हां\' टाइप करें: ',
        'cancelled': 'भेजना रद्द किया गया',
        'connecting': 'से कनेक्ट कर रहे हैं ',
        'connected': 'से कनेक्ट किया गया ',
        'authenticating': 'प्रमाणीकरण...',
        'authenticated': 'प्रमाणीकरण सफल',
        'sending': 'भेजना प्रगति में है...',
        'sent': 'भेजे गए: ',
        'failed': 'विफल: ',
        'errors': 'त्रुटियां:',
        'report_saved': 'रिपोर्ट सहेजी गई: ',
        'auth_error': 'प्रमाणीकरण त्रुटि - ईमेल/पासवर्ड जांचें!',
        'smtp_error': 'SMTP त्रुटि: ',
        'need_credentials': 'आपको क्रेडेंशियल दर्ज करने होंगे!',
        'need_recipients': 'आपको प्राप्तकर्ता सूची लोड करनी होगी!',
        'need_message': 'आपको विषय और संदेश सेट करने होंगे!',
        'thank_you': 'धन्यवाद! अलविदा! 👋',
        'interrupted': 'प्रोग्राम उपयोगकर्ता द्वारा बाधित',
        'custom_guide': 'कस्टम प्रदाता जोड़ें',
        'custom_guide_text': 'अन्य देशों से कस्टम प्रदाता कैसे जोड़ें...',
    }
}

class EmailSenderMultilingua:
    """Email Sender with Multilingual Support"""
    
    DEFAULT_PROVIDERS = {
        '1': {'name': 'Gmail', 'host': 'smtp.gmail.com', 'port': 587, 'info': 'App Password required if 2FA enabled'},
        '2': {'name': 'Outlook', 'host': 'smtp-mail.outlook.com', 'port': 587, 'info': 'Standard email + password'},
        '3': {'name': 'Yahoo', 'host': 'smtp.mail.yahoo.com', 'port': 587, 'info': 'App Password required'},
        '4': {'name': 'Aruba', 'host': 'smtp.aruba.it', 'port': 587, 'info': 'Italian provider'},
        '5': {'name': 'Infomaniak', 'host': 'mail.infomaniak.com', 'port': 587, 'info': 'Privacy-focused'},
        '6': {'name': 'ProtonMail', 'host': 'smtp.protonmail.com', 'port': 587, 'info': 'Encrypted email'},
    }
    
    def __init__(self):
        self.lang = None
        self.current_provider = None
        self.email = None
        self.password = None
        self.recipients = []
        self.subject = None
        self.message = None
        self.providers = self.DEFAULT_PROVIDERS.copy()
        self.load_custom_providers()
    
    def select_language(self):
        """Select language at startup"""
        os.system('clear' if os.name == 'posix' else 'cls')
        print(f"\n{Colors.BOLD}{Colors.OKBLUE}")
        print("="*60)
        print(" SELECT LANGUAGE / ВЫБЕРИТЕ ЯЗЫК / 选择语言")
        print("="*60)
        print(f"{Colors.ENDC}\n")
        
        print("1. 🇮🇹 Italiano")
        print("2. 🇬🇧 English")
        print("3. 🇷🇺 Русский")
        print("4. 🇨🇳 中文")
        print("5. 🇮🇳 हिंदी")
        
        choice = input(f"\n{Colors.BOLD}Choose (1-5): {Colors.ENDC}").strip()
        
        lang_map = {'1': 'it', '2': 'en', '3': 'ru', '4': 'zh', '5': 'hi'}
        
        if choice in lang_map:
            self.lang = lang_map[choice]
            print(f"\n{Colors.OKGREEN}✅ {TRANSLATIONS[self.lang]['language']}{Colors.ENDC}\n")
            input(self.t('press_enter'))
            return True
        
        print(f"{Colors.FAIL}❌ Invalid choice{Colors.ENDC}")
        return False
    
    def t(self, key):
        """Translate key to selected language"""
        if not self.lang:
            return key
        return TRANSLATIONS.get(self.lang, TRANSLATIONS['en']).get(key, key)
    
    def load_custom_providers(self):
        """Load custom providers from config"""
        if os.path.exists('smtp_providers_config.json'):
            try:
                with open('smtp_providers_config.json', 'r') as f:
                    custom = json.load(f)
                    next_key = max([int(k) for k in self.providers.keys()]) + 1
                    for provider in custom.get('providers', []):
                        self.providers[str(next_key)] = provider
                        next_key += 1
            except:
                pass
    
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def print_header(self, title):
        print(f"\n{Colors.BOLD}{Colors.OKBLUE}")
        print("="*60)
        print(f" {title}")
        print("="*60)
        print(f"{Colors.ENDC}")
    
    def print_success(self, msg):
        print(f"{Colors.OKGREEN}✅ {msg}{Colors.ENDC}")
    
    def print_error(self, msg):
        print(f"{Colors.FAIL}❌ {msg}{Colors.ENDC}")
    
    def print_warning(self, msg):
        print(f"{Colors.WARNING}⚠️  {msg}{Colors.ENDC}")
    
    def print_info(self, msg):
        print(f"{Colors.OKCYAN}ℹ️  {msg}{Colors.ENDC}")
    
    def show_main_menu(self):
        self.clear_screen()
        self.print_header(self.t('main_menu'))
        
        print(f"{Colors.WARNING}{self.t('disclaimer')}:{Colors.ENDC}")
        print(self.t('disclaimer_text'))
        
        print(f"\n{Colors.BOLD}{self.t('options')}:{Colors.ENDC}")
        print(f"1. ➤ {self.t('select_provider')}")
        print(f"2. ➤ {self.t('insert_credentials')}")
        print(f"3. ➤ {self.t('load_recipients')}")
        print(f"4. ➤ {self.t('write_message')}")
        print(f"5. ➤ {self.t('show_summary')}")
        print(f"6. ➤ {self.t('send_email')}")
        print(f"7. ➤ {self.t('show_custom_guide')}")
        print(f"0. ➤ {self.t('exit')}")
        
        return input(f"\n{Colors.BOLD}{self.t('choose_option')}{Colors.ENDC}").strip()
    
    def select_provider(self):
        self.print_header(self.t('select_provider'))
        print(f"{Colors.OKGREEN}{self.t('available_providers')}{len(self.providers)}{Colors.ENDC}\n")
        
        for key in sorted(self.providers.keys(), key=lambda x: int(x)):
            p = self.providers[key]
            print(f"{key}. {p['name']:<20} - {p['info']}")
        
        choice = input(f"\n{Colors.BOLD}{self.t('select_provider_num')}{Colors.ENDC}").strip()
        
        if choice in self.providers:
            self.current_provider = self.providers[choice]
            self.print_success(f"{self.t('provider_selected')}{self.current_provider['name']}")
            input(self.t('press_enter'))
        else:
            self.print_error(self.t('invalid_choice'))
            input(self.t('press_enter'))
    
    def insert_credentials(self):
        if not self.current_provider:
            self.print_error(self.t('select_provider_first'))
            input(self.t('press_enter'))
            return
        
        self.print_header(self.t('insert_credentials'))
        self.print_info(f"{self.t('provider')}{self.current_provider['name']}")
        self.print_warning(self.current_provider['info'])
        
        self.email = input(f"\n{Colors.BOLD}{self.t('email')}{Colors.ENDC}").strip()
        self.password = getpass.getpass(f"{Colors.BOLD}{self.t('password')}{Colors.ENDC}")
        
        self.print_success(f"{self.t('credentials_saved')}{self.email}")
        input(self.t('press_enter'))
    
    def load_recipients(self):
        self.print_header(self.t('load_recipients'))
        filepath = input(f"{Colors.BOLD}{self.t('insert_file_path')}{Colors.ENDC}").strip()
        
        if not os.path.exists(filepath):
            self.print_error(f"{self.t('file_not_found')}{filepath}")
            input(self.t('press_enter'))
            return
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.recipients = [line.strip() for line in f if line.strip()]
            
            if not self.recipients:
                self.print_error(self.t('file_empty'))
                input(self.t('press_enter'))
                return
            
            self.print_success(f"{self.t('loaded_recipients')}{len(self.recipients)}{self.t('recipients_count')}")
            for r in self.recipients[:5]:
                print(f"   - {r}")
            
            if len(self.recipients) > 5:
                print(f"   {self.t('and_others')}{len(self.recipients) - 5}")
            
            input(self.t('press_enter'))
        
        except Exception as e:
            self.print_error(f"{self.t('error_loading')}{str(e)}")
            input(self.t('press_enter'))
    
    def write_message(self):
        self.print_header(self.t('write_message'))
        self.subject = input(f"{Colors.BOLD}{self.t('subject')}{Colors.ENDC}").strip()
        print(f"{Colors.BOLD}{self.t('message_text')}{Colors.ENDC}")
        
        lines = []
        while True:
            line = input()
            if line.upper() in ['END', 'КОНЕЦ', '结束', 'अंत']:
                break
            lines.append(line)
        
        self.message = "\n".join(lines)
        self.print_success(self.t('message_saved'))
        input(self.t('press_enter'))
    
    def show_summary(self):
        self.print_header(self.t('summary'))
        print(f"{Colors.BOLD}{self.t('summary_provider')}:{Colors.ENDC}")
        print(f"  {self.current_provider['name'] if self.current_provider else self.t('not_selected')}")
        print(f"\n{Colors.BOLD}{self.t('summary_email')}:{Colors.ENDC}")
        print(f"  {self.email if self.email else self.t('not_inserted')}")
        print(f"\n{Colors.BOLD}{self.t('summary_recipients')}:{Colors.ENDC}")
        print(f"  {len(self.recipients)}{self.t('email_loaded')}")
        print(f"\n{Colors.BOLD}{self.t('subject_label')}:{Colors.ENDC}")
        print(f"  {self.subject if self.subject else self.t('not_set')}")
        print(f"\n{Colors.BOLD}{self.t('message_preview')}:{Colors.ENDC}")
        if self.message:
            preview = self.message[:100] + "..." if len(self.message) > 100 else self.message
            print(f"  {preview}")
        else:
            print(f"  {self.t('not_set')}")
        
        input(self.t('press_enter'))
    
    def validate_email(self, email):
        import re
        return re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email) is not None
    
    def send_emails(self):
        if not self.current_provider or not self.email or not self.password or not self.recipients or not self.subject or not self.message:
            self.print_error(self.t('need_credentials') if not self.email else self.t('need_recipients') if not self.recipients else self.t('need_message'))
            input(self.t('press_enter'))
            return
        
        self.print_header(self.t('send_emails_header'))
        
        valid = [r for r in self.recipients if self.validate_email(r)]
        invalid = [r for r in self.recipients if not self.validate_email(r)]
        
        if invalid:
            self.print_warning(f"{len(invalid)}{self.t('invalid_emails')}")
            for e in invalid[:5]:
                print(f"   - {e}")
        
        if not valid:
            self.print_error(self.t('no_valid'))
            input(self.t('press_enter'))
            return
        
        self.print_success(f"{len(valid)}{self.t('valid_ready')}")
        
        confirm = input(f"\n{Colors.WARNING}{self.t('confirm_send')}{Colors.ENDC}").strip().upper()
        if confirm not in ['SI', 'YES', 'ДА', '是', 'हां']:
            self.print_warning(self.t('cancelled'))
            input(self.t('press_enter'))
            return
        
        self.print_header(self.t('send_emails_header'))
        print(f"\n{Colors.BOLD}{self.t('connecting')}{self.current_provider['name']}...{Colors.ENDC}")
        
        sent = failed = 0
        failed_list = []
        
        try:
            server = smtplib.SMTP(self.current_provider['host'], self.current_provider['port'], timeout=10)
            server.starttls()
            self.print_success(f"{self.t('connected')}{self.current_provider['name']}")
            
            print(f"{Colors.BOLD}{self.t('authenticating')}...{Colors.ENDC}")
            server.login(self.email, self.password)
            self.print_success(self.t('authenticated'))
            
            print(f"\n{Colors.BOLD}{self.t('sending')}{Colors.ENDC}\n")
            
            for idx, recipient in enumerate(valid, 1):
                try:
                    msg = MIMEMultipart()
                    msg['From'] = self.email
                    msg['To'] = recipient
                    msg['Subject'] = self.subject
                    msg.attach(MIMEText(self.message, 'plain'))
                    server.sendmail(self.email, recipient, msg.as_string())
                    sent += 1
                    print(f"{Colors.OKGREEN}[{idx}/{len(valid)}] ✅ {recipient}{Colors.ENDC}")
                except Exception as e:
                    failed += 1
                    failed_list.append((recipient, str(e)))
                    print(f"{Colors.FAIL}[{idx}/{len(valid)}] ❌ {recipient}{Colors.ENDC}")
            
            server.quit()
        
        except smtplib.SMTPAuthenticationError:
            self.print_error(self.t('auth_error'))
            input(self.t('press_enter'))
            return
        except Exception as e:
            self.print_error(f"{self.t('smtp_error')}{str(e)}")
            input(self.t('press_enter'))
            return
        
        self.print_header(self.t('summary'))
        print(f"{Colors.OKGREEN}{self.t('sent')}{sent}/{len(valid)}{Colors.ENDC}")
        print(f"{Colors.FAIL}{self.t('failed')}{failed}/{len(valid)}{Colors.ENDC}")
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'provider': self.current_provider['name'],
            'sender': self.email,
            'total': len(valid),
            'sent': sent,
            'failed': failed
        }
        
        report_file = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        self.print_success(f"{self.t('report_saved')}{report_file}")
        input(self.t('press_enter'))
    
    def run(self):
        while True:
            choice = self.show_main_menu()
            
            if choice == '1':
                self.select_provider()
            elif choice == '2':
                self.insert_credentials()
            elif choice == '3':
                self.load_recipients()
            elif choice == '4':
                self.write_message()
            elif choice == '5':
                self.show_summary()
            elif choice == '6':
                self.send_emails()
            elif choice == '7':
                self.print_header(self.t('custom_guide'))
                print(self.t('custom_guide_text'))
                input(self.t('press_enter'))
            elif choice == '0':
                self.clear_screen()
                print(f"{Colors.OKGREEN}{self.t('thank_you')}{Colors.ENDC}\n")
                sys.exit(0)
            else:
                self.print_error(self.t('invalid_choice'))
                input(self.t('press_enter'))


def main():
    app = EmailSenderMultilingua()
    
    while not app.select_language():
        pass
    
    try:
        app.run()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.WARNING}{app.t('interrupted')}{Colors.ENDC}\n")
        sys.exit(0)


if __name__ == '__main__':
    main()
