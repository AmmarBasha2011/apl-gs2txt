"""مولّد تلقائياً — مكتبة gs2txt لـ APL.

مكتبة gs2txt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gs2txt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GS2TXT_FUNCS = {
    "جس_2_تكست_إعداد_إعداد": "gs2txt.config.Config",
    "جس_2_تكست_إعداد_إعداد_فروم_ينف": "gs2txt.config.Config.from_env",
    "جس_2_تكست_إعداد_إعداد_ميرج_ويث_ارجس": "gs2txt.config.Config.merge_with_args",
    "جس_2_تكست_إعداد_لودير_بيبيلين_إعداد": "gs2txt.config_loader.PipelineConfig",
    "جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_إلى_قاموس": "gs2txt.config_loader.PipelineConfig.to_dict",
    "جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_افتراضي": "gs2txt.config_loader.PipelineConfig.default",
    "جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_ساف_يامل": "gs2txt.config_loader.PipelineConfig.save_yaml",
    "جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_فروم_يامل": "gs2txt.config_loader.PipelineConfig.from_yaml",
    "جس_2_تكست_باتش_باتش_بروسيسور": "gs2txt.batch.BatchProcessor",
    "جس_2_تكست_باتش_باتش_بروسيسور_بروسيس_سينجل_جينيسيت": "gs2txt.batch.BatchProcessor.process_single_geneset",
    "جس_2_تكست_باتش_باتش_بروسيسور_بروسيس_سينجل_ملف": "gs2txt.batch.BatchProcessor.process_single_file",
    "جس_2_تكست_باتش_باتش_بروسيسور_بروسيس_مجمّع_بيانات": "gs2txt.batch.BatchProcessor.process_grouped_data",
    "جس_2_تكست_برومبتس_بويلدير_برومبت_بويلدير": "gs2txt.prompts.builder.PromptBuilder",
    "جس_2_تكست_برومبتس_بويلدير_برومبت_بويلدير_بويلد": "gs2txt.prompts.builder.PromptBuilder.build",
    "جس_2_تكست_برومبتس_بويلدير_كوستوم_برومبت_بويلدير": "gs2txt.prompts.builder.CustomPromptBuilder",
    "جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين": "gs2txt.pipeline.TwoStagePipeline",
    "جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين_انوتات": "gs2txt.pipeline.TwoStagePipeline.annotate",
    "جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين_بريبروسيس": "gs2txt.pipeline.TwoStagePipeline.preprocess",
    "جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين_بريبروسيس_باتش": "gs2txt.pipeline.TwoStagePipeline.preprocess_batch",
    "جس_2_تكست_كلي_إنشاء_بارسير": "gs2txt.cli.create_parser",
    "جس_2_تكست_كلي_مين": "gs2txt.cli.main",
    "جس_2_تكست_كور_انوتات_جين_ضبط_ويث_لم": "gs2txt.core.annotate_gene_set_with_llm",
    "جس_2_تكست_كور_جين_ضبط_انوتاتور": "gs2txt.core.GeneSetAnnotator",
    "جس_2_تكست_كور_جين_ضبط_انوتاتور_انوتات": "gs2txt.core.GeneSetAnnotator.annotate",
    "جس_2_تكست_كور_جين_ضبط_انوتاتور_انوتات_ديتيليد": "gs2txt.core.GeneSetAnnotator.annotate_detailed",
    "جس_2_تكست_لم_أساس_أساس_LLM_بروفيدير": "gs2txt.llm.base.BaseLLMProvider",
    "جس_2_تكست_لم_أساس_أساس_LLM_بروفيدير_جينيرات": "gs2txt.llm.base.BaseLLMProvider.generate",
    "جس_2_تكست_لم_أساس_أساس_LLM_بروفيدير_فاليدات_إعداد": "gs2txt.llm.base.BaseLLMProvider.validate_config",
    "جس_2_تكست_لم_انثروبيك_بروفيدير_انثروبيك_بروفيدير": "gs2txt.llm.anthropic_provider.AnthropicProvider",
    "جس_2_تكست_لم_انثروبيك_بروفيدير_انثروبيك_بروفيدير_جينيرات": "gs2txt.llm.anthropic_provider.AnthropicProvider.generate",
    "جس_2_تكست_لم_انثروبيك_بروفيدير_انثروبيك_بروفيدير_فاليدات_إعداد": "gs2txt.llm.anthropic_provider.AnthropicProvider.validate_config",
    "جس_2_تكست_لم_ليتيلم_بروفيدير_ليت_LLM_بروفيدير": "gs2txt.llm.litellm_provider.LiteLLMProvider",
    "جس_2_تكست_لم_ليتيلم_بروفيدير_ليت_LLM_بروفيدير_جينيرات": "gs2txt.llm.litellm_provider.LiteLLMProvider.generate",
    "جس_2_تكست_لم_ليتيلم_بروفيدير_ليت_LLM_بروفيدير_فاليدات_إعداد": "gs2txt.llm.litellm_provider.LiteLLMProvider.validate_config",
    "جس_2_تكست_لم_وبيني_بروفيدير_افتح_AI_بروفيدير": "gs2txt.llm.openai_provider.OpenAIProvider",
    "جس_2_تكست_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_جينيرات": "gs2txt.llm.openai_provider.OpenAIProvider.generate",
    "جس_2_تكست_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_فاليدات_إعداد": "gs2txt.llm.openai_provider.OpenAIProvider.validate_config",
    "جس_2_تكست_ينريتشمينت_أساس_أساس_ينريتشمينت": "gs2txt.enrichment.base.BaseEnrichment",
    "جس_2_تكست_ينريتشمينت_أساس_أساس_ينريتشمينت_ينريتش": "gs2txt.enrichment.base.BaseEnrichment.enrich",
    "جس_2_تكست_ينريتشمينت_إنشاء_ينريتشمينت": "gs2txt.enrichment.create_enrichment",
    "جس_2_تكست_ينريتشمينت_باثوي_باثوي_ينريتشمينت": "gs2txt.enrichment.pathway.PathwayEnrichment",
    "جس_2_تكست_ينريتشمينت_باثوي_باثوي_ينريتشمينت_ينريتش": "gs2txt.enrichment.pathway.PathwayEnrichment.enrich",
    "جس_2_تكست_ينريتشمينت_بي_PPI_ينريتشمينت": "gs2txt.enrichment.ppi.PPIEnrichment",
    "جس_2_تكست_ينريتشمينت_بي_PPI_ينريتشمينت_ينريتش": "gs2txt.enrichment.ppi.PPIEnrichment.enrich",
    "جس_2_تكست_ينريتشمينت_كوستوم_كوستوم_ينريتشمينت": "gs2txt.enrichment.custom.CustomEnrichment",
    "جس_2_تكست_ينريتشمينت_كوستوم_كوستوم_ينريتشمينت_ينريتش": "gs2txt.enrichment.custom.CustomEnrichment.enrich",
    "جس_2_تكست_يو_CSV_ريدير": "gs2txt.io.CSVReader",
    "جس_2_تكست_يو_CSV_ريدير_اقرأ_جين_ملف": "gs2txt.io.CSVReader.read_gene_file",
    "جس_2_تكست_يو_CSV_وريتير": "gs2txt.io.CSVWriter",
    "جس_2_تكست_يو_CSV_وريتير_اكتب_ريسولتس": "gs2txt.io.CSVWriter.write_results",
}

GS2TXT_CONSTS = {
}

IMPORT_MODULES = ['gs2txt', 'gs2txt.batch', 'gs2txt.cli', 'gs2txt.config', 'gs2txt.config_loader', 'gs2txt.core', 'gs2txt.enrichment', 'gs2txt.enrichment.base', 'gs2txt.enrichment.custom', 'gs2txt.enrichment.pathway', 'gs2txt.enrichment.ppi', 'gs2txt.io', 'gs2txt.llm.anthropic_provider', 'gs2txt.llm.base', 'gs2txt.llm.litellm_provider', 'gs2txt.llm.openai_provider', 'gs2txt.pipeline', 'gs2txt.prompts.builder']
IMPORT_CHECK = r"(?<![\w.])(?:gs2txt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GS2TXT_HELP = [
    "# gs2txt - مكتبة gs2txt للغة APL",
]

_GS2TXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gs2txt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GS2TXT_CONSTS:
        return GS2TXT_CONSTS[word]
    if word in GS2TXT_FUNCS:
        return GS2TXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GS2TXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GS2TXT_TOKEN.sub(_gs2txt_replace, text)
