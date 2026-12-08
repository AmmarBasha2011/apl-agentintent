# مكتبة agentintent للغة APL

مكتبة agentintent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `agentintent`.

## التثبيت

```
عمار مكتبة تحميل agentintent
```

أو من داخل مشروعك:

```apl
استورد agentintent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `agentintent`، فلازم تكون متسطبة:

```
pip install agentintent
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 79، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اجينتينتينت_اكتيونس_اكتيون` | `agentintent.actions.Action` | دالة |
| `اجينتينتينت_اكتيونس_اكتيون_إلى_قاموس` | `agentintent.actions.Action.to_dict` | دالة |
| `اجينتينتينت_اكتيونس_اكتيون_فروم_قاموس` | `agentintent.actions.Action.from_dict` | دالة |
| `اجينتينتينت_اكتيونس_اكتيون_نتيجة` | `agentintent.actions.ActionResult` | دالة |
| `اجينتينتينت_اكتيونس_اكتيون_نوع` | `agentintent.actions.ActionType` | دالة |
| `اجينتينتينت_رد_نداء_اجينت_ينتينت_رد_نداء` | `agentintent.callback.AgentIntentCallback` | دالة |
| `اجينتينتينت_غلاف_تراك` | `agentintent.wrapper.track` | دالة |
| `اجينتينتينت_غلاف_مونيتور` | `agentintent.wrapper.monitor` | دالة |
| `اجينتينتينت_كلينت_كلاود_إعداد` | `agentintent.client.CloudConfig` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت` | `agentintent.client.CloudClient` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_أغلق` | `agentintent.client.CloudClient.close` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_جلب_تروست_سكور` | `agentintent.client.CloudClient.get_trust_score` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_جلب_ميتريكس` | `agentintent.client.CloudClient.get_metrics` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_ريجيستير_اجينت` | `agentintent.client.CloudClient.register_agent` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_سجل_اكتيون` | `agentintent.client.CloudClient.log_action` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_سجل_باتش` | `agentintent.client.CloudClient.log_batch` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_ضبط_سيسيون` | `agentintent.client.CloudClient.set_session` | دالة |
| `اجينتينتينت_كلينت_كلاود_كلينت_فلوش` | `agentintent.client.CloudClient.flush` | دالة |
| `اجينتينتينت_كلينت_موك_كلاود_كلينت` | `agentintent.client.MockCloudClient` | دالة |
| `اجينتينتينت_كلينت_موك_كلاود_كلينت_أغلق` | `agentintent.client.MockCloudClient.close` | دالة |
| `اجينتينتينت_كلينت_موك_كلاود_كلينت_امسح_لوجس` | `agentintent.client.MockCloudClient.clear_logs` | دالة |
| `اجينتينتينت_كلينت_موك_كلاود_كلينت_جلب_سينت_لوجس` | `agentintent.client.MockCloudClient.get_sent_logs` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت` | `agentintent.core.AgentIntent` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_أغلق` | `agentintent.core.AgentIntent.close` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_تشيك` | `agentintent.core.AgentIntent.check` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_تشيك_ابي` | `agentintent.core.AgentIntent.check_api` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_تشيك_تول` | `agentintent.core.AgentIntent.check_tool` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_جلب_تروست_سكور` | `agentintent.core.AgentIntent.get_trust_score` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_جلب_ميتريكس` | `agentintent.core.AgentIntent.get_metrics` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_ريجيستير_اجينت` | `agentintent.core.AgentIntent.register_agent` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_سجل_اكتيون` | `agentintent.core.AgentIntent.log_action` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_فلوش` | `agentintent.core.AgentIntent.flush` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_كريوي_غلاف` | `agentintent.core.AgentIntent.crewai_wrapper` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_لانجتشين_رد_نداء` | `agentintent.core.AgentIntent.langchain_callback` | دالة |
| `اجينتينتينت_كور_اجينت_ينتينت_مونيتور` | `agentintent.core.AgentIntent.monitor` | دالة |
| `اجينتينتينت_مانيفيست_إنشاء_مانيفيست` | `agentintent.manifest.create_manifest` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست` | `agentintent.manifest.IntentManifest` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_إلى_جسون` | `agentintent.manifest.IntentManifest.to_json` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_إلى_قاموس` | `agentintent.manifest.IntentManifest.to_dict` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_إلى_يامل` | `agentintent.manifest.IntentManifest.to_yaml` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_افتراضي` | `agentintent.manifest.IntentManifest.default` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_تشيك_معدل_حد` | `agentintent.manifest.IntentManifest.check_rate_limit` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_جسون` | `agentintent.manifest.IntentManifest.from_json` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_قاموس` | `agentintent.manifest.IntentManifest.from_dict` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_ملف` | `agentintent.manifest.IntentManifest.from_file` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_فروم_يامل` | `agentintent.manifest.IntentManifest.from_yaml` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_هل_ابي_الويد` | `agentintent.manifest.IntentManifest.is_api_allowed` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_هل_بيانات_ساورك_الويد` | `agentintent.manifest.IntentManifest.is_data_source_allowed` | دالة |
| `اجينتينتينت_مانيفيست_ينتينت_مانيفيست_هل_تول_الويد` | `agentintent.manifest.IntentManifest.is_tool_allowed` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير` | `agentintent.integrations.langchain.AgentIntentCallbackHandler` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_جلب_ميتريكس` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.get_metrics` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_اجينت_اكتيون` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_agent_action` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_اجينت_فينيش` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_agent_finish` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_تول_بدء` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_tool_start` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_تول_خطأ` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_tool_error` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_تول_نهاية` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_tool_end` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_ريتريفير_بدء` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_retriever_start` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_ريتريفير_خطأ` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_retriever_error` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_ريتريفير_نهاية` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_retriever_end` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_سلسلة_بدء` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_chain_start` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_سلسلة_خطأ` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_chain_error` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_سلسلة_نهاية` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_chain_end` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_لم_بدء` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_llm_start` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_لم_خطأ` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_llm_error` | دالة |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_اجينت_ينتينت_رد_نداء_هاندلير_عند_لم_نهاية` | `agentintent.integrations.langchain.AgentIntentCallbackHandler.on_llm_end` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير` | `agentintent.enforcer.LocalEnforcer` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك` | `agentintent.enforcer.LocalEnforcer.check` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_ابي` | `agentintent.enforcer.LocalEnforcer.check_api` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_اكتيون_اسم` | `agentintent.enforcer.LocalEnforcer.check_action_name` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_بيانات_اكسيس` | `agentintent.enforcer.LocalEnforcer.check_data_access` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_تول` | `agentintent.enforcer.LocalEnforcer.check_tool` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_تشيك_لم_استدعاء` | `agentintent.enforcer.LocalEnforcer.check_llm_call` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_جلب_ينفورسيمينت_نمط` | `agentintent.enforcer.LocalEnforcer.get_enforcement_mode` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_شاولد_بلوك` | `agentintent.enforcer.LocalEnforcer.should_block` | دالة |
| `اجينتينتينت_ينفورسير_لوكال_ينفورسير_شاولد_وارن` | `agentintent.enforcer.LocalEnforcer.should_warn` | دالة |
| `اجينتينتينت_ينفورسير_معدل_حد_حالة` | `agentintent.enforcer.RateLimitState` | دالة |
| `اجينتينتينت_ينفورسير_معدل_حد_حالة_جلب_عدد` | `agentintent.enforcer.RateLimitState.get_count` | دالة |
| `اجينتينتينت_ينفورسير_معدل_حد_حالة_ينكريمينت` | `agentintent.enforcer.RateLimitState.increment` | دالة |
| `اجينتينتينت_ينفورسير_ينفورسيمينت_خطأ` | `agentintent.enforcer.EnforcementError` | دالة |
| `اجينتينتينت_كلينت_HAS_ريكويستس` | `agentintent.client.HAS_REQUESTS` | ثابت |
| `اجينتينتينت_ينتيجراتيونس_لانجتشين_لانجتشين_افيلابل` | `agentintent.integrations.langchain.LANGCHAIN_AVAILABLE` | ثابت |
