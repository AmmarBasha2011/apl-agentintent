"""مولّد تلقائياً — مكتبة agentintent لـ APL.

مكتبة agentintent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agentintent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AGENTINTENT_FUNCS = {
    "اجينتينتينت_اكتيونس_اكتيون": "agentintent.actions.Action",
    "اجينتينتينت_اكتيونس_اكتيون_إلى_قاموس": "agentintent.actions.Action.to_dict",
    "اجينتينتينت_اكتيونس_اكتيون_فروم_قاموس": "agentintent.actions.Action.from_dict",
    "اجينتينتينت_اكتيونس_اكتيون_نتيجة": "agentintent.actions.ActionResult",
    "اجينتينتينت_اكتيونس_اكتيون_نوع": "agentintent.actions.ActionType",
    "اجينتينتينت_رد_نداء_اجينت_ينتينت_رد_نداء": "agentintent.callback.AgentIntentCallback",
    "اجينتينتينت_غلاف_تراك": "agentintent.wrapper.track",
    "اجينتينتينت_غلاف_مونيتور": "agentintent.wrapper.monitor",
    "اجينتينتينت_كلينت_كلاود_إعداد": "agentintent.client.CloudConfig",
    "اجينتينتينت_كلينت_كلاود_كلينت": "agentintent.client.CloudClient",
    "اجينتينتينت_كلينت_كلاود_كلينت_أغلق": "agentintent.client.CloudClient.close",
    "اجينتينتينت_كلينت_كلاود_كلينت_جلب_تروست_سكور": "agentintent.client.CloudClient.get_trust_score",
    "اجينتينتينت_كلينت_كلاود_كلينت_جلب_ميتريكس": "agentintent.client.CloudClient.get_metrics",
    "اجينتينتينت_كلينت_كلاود_كلينت_ريجيستير_اجينت": "agentintent.client.CloudClient.register_agent",
    "اجينتينتينت_كلينت_كلاود_كلينت_سجل_اكتيون": "agentintent.client.CloudClient.log_action",
    "اجينتينتينت_كلينت_كلاود_كلينت_سجل_باتش": "agentintent.client.CloudClient.log_batch",
    "اجينتينتينت_كلينت_كلاود_كلينت_ضبط_سيسيون": "agentintent.client.CloudClient.set_session",
    "اجينتينتينت_كلينت_كلاود_كلينت_فلوش": "agentintent.client.CloudClient.flush",
    "اجينتينتينت_كلينت_موك_كلاود_كلينت": "agentintent.client.MockCloudClient",
    "اجينتينتينت_كلينت_موك_كلاود_كلينت_أغلق": "agentintent.client.MockCloudClient.close",
    "اجينتينتينت_كلينت_موك_كلاود_كلينت_امسح_لوجس": "agentintent.client.MockCloudClient.clear_logs",
    "اجينتينتينت_كلينت_موك_كلاود_كلينت_جلب_سينت_لوجس": "agentintent.client.MockCloudClient.get_sent_logs",
    "اجينتينتينت_كور_اجينت_ينتينت": "agentintent.core.AgentIntent",
    "اجينتينتينت_كور_اجينت_ينتينت_أغلق": "agentintent.core.AgentIntent.close",
    "اجينتينتينت_كور_اجينت_ينتينت_تشيك": "agentintent.core.AgentIntent.check",
    "اجينتينتينت_كور_اجينت_ينتينت_تشيك_ابي": "agentintent.core.AgentIntent.check_api",
    "اجينتينتينت_كور_اجينت_ينتينت_تشيك_تول": "agentintent.core.AgentIntent.check_tool",
    "اجينتينتينت_كور_اجينت_ينتينت_جلب_تروست_سكور": "agentintent.core.AgentIntent.get_trust_score",
    "اجينتينتينت_كور_اجينت_ينتينت_جلب_ميتريكس": "agentintent.core.AgentIntent.get_metrics",
    "اجينتينتينت_كور_اجينت_ينتينت_ريجيستير_اجينت": "agentintent.core.AgentIntent.register_agent",
    "اجينتينتينت_كور_اجينت_ينتينت_سجل_اكتيون": "agentintent.core.AgentIntent.log_action",
    "اجينتينتينت_كور_اجينت_ينتينت_فلوش": "agentintent.core.AgentIntent.flush",
    "اجينتينتينت_كور_اجينت_ينتينت_كريوي_غلاف": "agentintent.core.AgentIntent.crewai_wrapper",
    "اجينتينتينت_كور_اجينت_ينتينت_لانجتشين_رد_نداء": "agentintent.core.AgentIntent.langchain_callback",
    "اجينتينتينت_كور_اجينت_ينتينت_مونيتور": "agentintent.core.AgentIntent.monitor",
    "اجينتينتينت_مانيفيست_إنشاء_مانيفيست": "agentintent.manifest.create_manifest",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست": "agentintent.manifest.IntentManifest",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_إلى_جسون": "agentintent.manifest.IntentManifest.to_json",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_إلى_قاموس": "agentintent.manifest.IntentManifest.to_dict",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_إلى_يامل": "agentintent.manifest.IntentManifest.to_yaml",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_افتراضي": "agentintent.manifest.IntentManifest.default",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_تشيك_معدل_حد": "agentintent.manifest.IntentManifest.check_rate_limit",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_جسون": "agentintent.manifest.IntentManifest.from_json",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_قاموس": "agentintent.manifest.IntentManifest.from_dict",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_ملف": "agentintent.manifest.IntentManifest.from_file",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_يامل": "agentintent.manifest.IntentManifest.from_yaml",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_هل_ابي_الويد": "agentintent.manifest.IntentManifest.is_api_allowed",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_هل_بيانات_ساورك_الويد": "agentintent.manifest.IntentManifest.is_data_source_allowed",
    "اجينتينتينت_مانيفيست_ينتينت_مانيفيست_هل_تول_الويد": "agentintent.manifest.IntentManifest.is_tool_allowed",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير": "agentintent.integrations.langchain.AgentIntentCallbackHandler",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_جلب_ميتريكس": "agentintent.integrations.langchain.AgentIntentCallbackHandler.get_metrics",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_اجينت_اكتيون": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_agent_action",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_اجينت_فينيش": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_agent_finish",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_تول_بدء": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_tool_start",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_تول_خطأ": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_tool_error",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_تول_نهاية": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_tool_end",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_ريتريفير_بدء": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_retriever_start",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_ريتريفير_خطأ": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_retriever_error",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_ريتريفير_نهاية": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_retriever_end",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_سلسلة_بدء": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_chain_start",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_سلسلة_خطأ": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_chain_error",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_سلسلة_نهاية": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_chain_end",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_لم_بدء": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_llm_start",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_لم_خطأ": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_llm_error",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_لم_نهاية": "agentintent.integrations.langchain.AgentIntentCallbackHandler.on_llm_end",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير": "agentintent.enforcer.LocalEnforcer",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك": "agentintent.enforcer.LocalEnforcer.check",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_ابي": "agentintent.enforcer.LocalEnforcer.check_api",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_اكتيون_اسم": "agentintent.enforcer.LocalEnforcer.check_action_name",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_بيانات_اكسيس": "agentintent.enforcer.LocalEnforcer.check_data_access",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_تول": "agentintent.enforcer.LocalEnforcer.check_tool",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_لم_استدعاء": "agentintent.enforcer.LocalEnforcer.check_llm_call",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_جلب_ينفورسيمينت_نمط": "agentintent.enforcer.LocalEnforcer.get_enforcement_mode",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_شاولد_بلوك": "agentintent.enforcer.LocalEnforcer.should_block",
    "اجينتينتينت_ينفورسير_لوكال_ينفورسير_شاولد_وارن": "agentintent.enforcer.LocalEnforcer.should_warn",
    "اجينتينتينت_ينفورسير_معدل_حد_حالة": "agentintent.enforcer.RateLimitState",
    "اجينتينتينت_ينفورسير_معدل_حد_حالة_جلب_عدد": "agentintent.enforcer.RateLimitState.get_count",
    "اجينتينتينت_ينفورسير_معدل_حد_حالة_ينكريمينت": "agentintent.enforcer.RateLimitState.increment",
    "اجينتينتينت_ينفورسير_ينفورسيمينت_خطأ": "agentintent.enforcer.EnforcementError",
}

AGENTINTENT_CONSTS = {
    "اجينتينتينت_كلينت_HAS_ريكويستس": "agentintent.client.HAS_REQUESTS",
    "اجينتينتينت_ينتيجراتيونس_لانجتشين_لانجتشين_افيلابل": "agentintent.integrations.langchain.LANGCHAIN_AVAILABLE",
}

IMPORT_MODULES = ['agentintent', 'agentintent.actions', 'agentintent.callback', 'agentintent.client', 'agentintent.core', 'agentintent.enforcer', 'agentintent.integrations.langchain', 'agentintent.manifest', 'agentintent.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:agentintent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AGENTINTENT_HELP = [
    "# agentintent - مكتبة agentintent للغة APL",
]

_AGENTINTENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _agentintent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AGENTINTENT_CONSTS:
        return AGENTINTENT_CONSTS[word]
    if word in AGENTINTENT_FUNCS:
        return AGENTINTENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AGENTINTENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AGENTINTENT_TOKEN.sub(_agentintent_replace, text)
