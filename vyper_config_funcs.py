"""مولّد تلقائياً — مكتبة vyper_config لـ APL.

مكتبة vyper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vyper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VYPER_CONFIG_FUNCS = {
    "فيبير_ريموت_ريموت_بروفيدير": "vyper.remote.RemoteProvider",
    "فيبير_ريموت_ريموت_بروفيدير_أضف_ليستينير": "vyper.remote.RemoteProvider.add_listener",
    "فيبير_ريموت_ريموت_بروفيدير_جلب": "vyper.remote.RemoteProvider.get",
    "فيبير_فيبير_فيبير": "vyper.vyper.Vyper",
    "فيبير_فيبير_فيبير_أضف_إعداد_مسار": "vyper.vyper.Vyper.add_config_path",
    "فيبير_فيبير_فيبير_أضف_ريموت_بروفيدير": "vyper.vyper.Vyper.add_remote_provider",
    "فيبير_فيبير_فيبير_إعداد_ملف_وسيد": "vyper.vyper.Vyper.config_file_used",
    "فيبير_فيبير_فيبير_اقرأ_إعداد": "vyper.vyper.Vyper.read_config",
    "فيبير_فيبير_فيبير_اقرأ_ريموت_إعداد": "vyper.vyper.Vyper.read_remote_config",
    "فيبير_فيبير_فيبير_اقرأ_ين_إعداد": "vyper.vyper.Vyper.read_in_config",
    "فيبير_فيبير_فيبير_اوتوماتيك_ينف": "vyper.vyper.Vyper.automatic_env",
    "فيبير_فيبير_فيبير_بيند_ارج": "vyper.vyper.Vyper.bind_arg",
    "فيبير_فيبير_فيبير_بيند_ارج_قيم": "vyper.vyper.Vyper.bind_arg_values",
    "فيبير_فيبير_فيبير_بيند_ارج_قيمة": "vyper.vyper.Vyper.bind_arg_value",
    "فيبير_فيبير_فيبير_بيند_ارجس": "vyper.vyper.Vyper.bind_args",
    "فيبير_فيبير_فيبير_بيند_ينف": "vyper.vyper.Vyper.bind_env",
    "فيبير_فيبير_فيبير_جلب": "vyper.vyper.Vyper.get",
    "فيبير_فيبير_فيبير_جلب_بايتات": "vyper.vyper.Vyper.get_bytes",
    "فيبير_فيبير_فيبير_جلب_صحيح": "vyper.vyper.Vyper.get_int",
    "فيبير_فيبير_فيبير_جلب_عشري": "vyper.vyper.Vyper.get_float",
    "فيبير_فيبير_فيبير_جلب_منطقي": "vyper.vyper.Vyper.get_bool",
    "فيبير_فيبير_فيبير_جلب_نص": "vyper.vyper.Vyper.get_string",
    "فيبير_فيبير_فيبير_ديبوج": "vyper.vyper.Vyper.debug",
    "فيبير_فيبير_فيبير_ريجيستير_الياس": "vyper.vyper.Vyper.register_alias",
    "فيبير_فيبير_فيبير_سوب": "vyper.vyper.Vyper.sub",
    "فيبير_فيبير_فيبير_ضبط": "vyper.vyper.Vyper.set",
    "فيبير_فيبير_فيبير_ضبط_إعداد_اسم": "vyper.vyper.Vyper.set_config_name",
    "فيبير_فيبير_فيبير_ضبط_إعداد_ملف": "vyper.vyper.Vyper.set_config_file",
    "فيبير_فيبير_فيبير_ضبط_إعداد_نوع": "vyper.vyper.Vyper.set_config_type",
    "فيبير_فيبير_فيبير_ضبط_افتراضي": "vyper.vyper.Vyper.set_default",
    "فيبير_فيبير_فيبير_ضبط_ينف_بريفيكس": "vyper.vyper.Vyper.set_env_prefix",
    "فيبير_فيبير_فيبير_ضبط_ينف_مفتاح_ريبلاسير": "vyper.vyper.Vyper.set_env_key_replacer",
    "فيبير_فيبير_فيبير_عند_إعداد_تشانج": "vyper.vyper.Vyper.on_config_change",
    "فيبير_فيبير_فيبير_عند_ريموت_إعداد_تشانج": "vyper.vyper.Vyper.on_remote_config_change",
    "فيبير_فيبير_فيبير_كل_سيتينجس": "vyper.vyper.Vyper.all_settings",
    "فيبير_فيبير_فيبير_كل_مفاتيح": "vyper.vyper.Vyper.all_keys",
    "فيبير_فيبير_فيبير_ميرج_إعداد": "vyper.vyper.Vyper.merge_config",
    "فيبير_فيبير_فيبير_ميرج_ين_إعداد": "vyper.vyper.Vyper.merge_in_config",
    "فيبير_فيبير_فيبير_هل_ضبط": "vyper.vyper.Vyper.is_set",
    "فيبير_فيبير_فيبير_واتش_إعداد": "vyper.vyper.Vyper.watch_config",
    "فيبير_فيبير_فيبير_واتش_ريموت_إعداد": "vyper.vyper.Vyper.watch_remote_config",
    "فيبير_فيبير_فيبير_ونمارشال": "vyper.vyper.Vyper.unmarshall",
    "فيبير_فيبير_فيبير_ونمارشال_مفتاح": "vyper.vyper.Vyper.unmarshall_key",
    "فيبير_فيبير_فيبير_ين_إعداد": "vyper.vyper.Vyper.in_config",
    "فيبير_واتش_أساس_واتشير": "vyper.watch.BaseWatcher",
    "فيبير_واتش_أساس_واتشير_واتش_مسار": "vyper.watch.BaseWatcher.watch_path",
    "فيبير_واتش_ثريد_واتشير": "vyper.watch.ThreadWatcher",
    "فيبير_واتش_ثريد_واتشير_بدء": "vyper.watch.ThreadWatcher.start",
    "فيبير_واتش_جلب_واتشير": "vyper.watch.get_watcher",
    "فيبير_واتش_كوستوم_هاندلير": "vyper.watch.CustomHandler",
    "فيبير_واتش_كوستوم_هاندلير_بروسيس": "vyper.watch.CustomHandler.process",
    "فيبير_واتش_كوستوم_هاندلير_جلب_يفينت": "vyper.watch.CustomHandler.get_event",
    "فيبير_واتش_كوستوم_هاندلير_عند_كريتيد": "vyper.watch.CustomHandler.on_created",
    "فيبير_واتش_كوستوم_هاندلير_عند_موديفيد": "vyper.watch.CustomHandler.on_modified",
    "فيبير_وتيل_إعداد_بارسير_خطأ": "vyper.util.ConfigParserError",
    "فيبير_وتيل_ابس_باثيفي": "vyper.util.abs_pathify",
    "فيبير_وتيل_ونمارشال_إعداد_ريدير": "vyper.util.unmarshall_config_reader",
    "فيبير_وتيل_يكسيستس": "vyper.util.exists",
    "فيبير_يرورس_إعداد_ملف_نوت_فاوند_خطأ": "vyper.errors.ConfigFileNotFoundError",
    "فيبير_يرورس_ريموت_إعداد_خطأ": "vyper.errors.RemoteConfigError",
    "فيبير_يرورس_ونسوبورتيد_إعداد_خطأ": "vyper.errors.UnsupportedConfigError",
    "فيبير_يرورس_ونسوبورتيد_ريموت_بروفيدير_خطأ": "vyper.errors.UnsupportedRemoteProviderError",
}

VYPER_CONFIG_CONSTS = {
}

IMPORT_MODULES = ['vyper', 'vyper.errors', 'vyper.remote', 'vyper.util', 'vyper.vyper', 'vyper.watch']
IMPORT_CHECK = r"(?<![\w.])(?:vyper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VYPER_CONFIG_HELP = [
    "# vyper_config - مكتبة vyper للغة APL",
]

_VYPER_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vyper_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VYPER_CONFIG_CONSTS:
        return VYPER_CONFIG_CONSTS[word]
    if word in VYPER_CONFIG_FUNCS:
        return VYPER_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VYPER_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VYPER_CONFIG_TOKEN.sub(_vyper_config_replace, text)
