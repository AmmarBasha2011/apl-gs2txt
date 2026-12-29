Last updated: 2026-12-08

# مكتبة gs2txt للغة APL

مكتبة gs2txt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gs2txt`.

## التثبيت

```
عمار مكتبة تحميل gs2txt
```

أو من داخل مشروعك:

```apl
استورد gs2txt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gs2txt`، فلازم تكون متسطبة:

```
pip install gs2txt
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جس_2_تكست_إعداد_إعداد` | `gs2txt.config.Config` | دالة |
| `جس_2_تكست_إعداد_إعداد_فروم_ينف` | `gs2txt.config.Config.from_env` | دالة |
| `جس_2_تكست_إعداد_إعداد_ميرج_ويث_ارجس` | `gs2txt.config.Config.merge_with_args` | دالة |
| `جس_2_تكست_إعداد_لودير_بيبيلين_إعداد` | `gs2txt.config_loader.PipelineConfig` | دالة |
| `جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_إلى_قاموس` | `gs2txt.config_loader.PipelineConfig.to_dict` | دالة |
| `جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_افتراضي` | `gs2txt.config_loader.PipelineConfig.default` | دالة |
| `جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_ساف_يامل` | `gs2txt.config_loader.PipelineConfig.save_yaml` | دالة |
| `جس_2_تكست_إعداد_لودير_بيبيلين_إعداد_فروم_يامل` | `gs2txt.config_loader.PipelineConfig.from_yaml` | دالة |
| `جس_2_تكست_باتش_باتش_بروسيسور` | `gs2txt.batch.BatchProcessor` | دالة |
| `جس_2_تكست_باتش_باتش_بروسيسور_بروسيس_سينجل_جينيسيت` | `gs2txt.batch.BatchProcessor.process_single_geneset` | دالة |
| `جس_2_تكست_باتش_باتش_بروسيسور_بروسيس_سينجل_ملف` | `gs2txt.batch.BatchProcessor.process_single_file` | دالة |
| `جس_2_تكست_باتش_باتش_بروسيسور_بروسيس_مجمّع_بيانات` | `gs2txt.batch.BatchProcessor.process_grouped_data` | دالة |
| `جس_2_تكست_برومبتس_بويلدير_برومبت_بويلدير` | `gs2txt.prompts.builder.PromptBuilder` | دالة |
| `جس_2_تكست_برومبتس_بويلدير_برومبت_بويلدير_بويلد` | `gs2txt.prompts.builder.PromptBuilder.build` | دالة |
| `جس_2_تكست_برومبتس_بويلدير_كوستوم_برومبت_بويلدير` | `gs2txt.prompts.builder.CustomPromptBuilder` | دالة |
| `جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين` | `gs2txt.pipeline.TwoStagePipeline` | دالة |
| `جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين_انوتات` | `gs2txt.pipeline.TwoStagePipeline.annotate` | دالة |
| `جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين_بريبروسيس` | `gs2txt.pipeline.TwoStagePipeline.preprocess` | دالة |
| `جس_2_تكست_بيبيلين_تو_ستاج_بيبيلين_بريبروسيس_باتش` | `gs2txt.pipeline.TwoStagePipeline.preprocess_batch` | دالة |
| `جس_2_تكست_كلي_إنشاء_بارسير` | `gs2txt.cli.create_parser` | دالة |
| `جس_2_تكست_كلي_مين` | `gs2txt.cli.main` | دالة |
| `جس_2_تكست_كور_انوتات_جين_ضبط_ويث_لم` | `gs2txt.core.annotate_gene_set_with_llm` | دالة |
| `جس_2_تكست_كور_جين_ضبط_انوتاتور` | `gs2txt.core.GeneSetAnnotator` | دالة |
| `جس_2_تكست_كور_جين_ضبط_انوتاتور_انوتات` | `gs2txt.core.GeneSetAnnotator.annotate` | دالة |
| `جس_2_تكست_كور_جين_ضبط_انوتاتور_انوتات_ديتيليد` | `gs2txt.core.GeneSetAnnotator.annotate_detailed` | دالة |
| `جس_2_تكست_لم_أساس_أساس_LLM_بروفيدير` | `gs2txt.llm.base.BaseLLMProvider` | دالة |
| `جس_2_تكست_لم_أساس_أساس_LLM_بروفيدير_جينيرات` | `gs2txt.llm.base.BaseLLMProvider.generate` | دالة |
| `جس_2_تكست_لم_أساس_أساس_LLM_بروفيدير_فاليدات_إعداد` | `gs2txt.llm.base.BaseLLMProvider.validate_config` | دالة |
| `جس_2_تكست_لم_انثروبيك_بروفيدير_انثروبيك_بروفيدير` | `gs2txt.llm.anthropic_provider.AnthropicProvider` | دالة |
| `جس_2_تكست_لم_انثروبيك_بروفيدير_انثروبيك_بروفيدير_جينيرات` | `gs2txt.llm.anthropic_provider.AnthropicProvider.generate` | دالة |
| `جس_2_تكست_لم_انثروبيك_بروفيدير_انثروبيك_بروفيدير_فاليدات_إعداد` | `gs2txt.llm.anthropic_provider.AnthropicProvider.validate_config` | دالة |
| `جس_2_تكست_لم_ليتيلم_بروفيدير_ليت_LLM_بروفيدير` | `gs2txt.llm.litellm_provider.LiteLLMProvider` | دالة |
| `جس_2_تكست_لم_ليتيلم_بروفيدير_ليت_LLM_بروفيدير_جينيرات` | `gs2txt.llm.litellm_provider.LiteLLMProvider.generate` | دالة |
| `جس_2_تكست_لم_ليتيلم_بروفيدير_ليت_LLM_بروفيدير_فاليدات_إعداد` | `gs2txt.llm.litellm_provider.LiteLLMProvider.validate_config` | دالة |
| `جس_2_تكست_لم_وبيني_بروفيدير_افتح_AI_بروفيدير` | `gs2txt.llm.openai_provider.OpenAIProvider` | دالة |
| `جس_2_تكست_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_جينيرات` | `gs2txt.llm.openai_provider.OpenAIProvider.generate` | دالة |
| `جس_2_تكست_لم_وبيني_بروفيدير_افتح_AI_بروفيدير_فاليدات_إعداد` | `gs2txt.llm.openai_provider.OpenAIProvider.validate_config` | دالة |
| `جس_2_تكست_ينريتشمينت_أساس_أساس_ينريتشمينت` | `gs2txt.enrichment.base.BaseEnrichment` | دالة |
| `جس_2_تكست_ينريتشمينت_أساس_أساس_ينريتشمينت_ينريتش` | `gs2txt.enrichment.base.BaseEnrichment.enrich` | دالة |
| `جس_2_تكست_ينريتشمينت_إنشاء_ينريتشمينت` | `gs2txt.enrichment.create_enrichment` | دالة |
| `جس_2_تكست_ينريتشمينت_باثوي_باثوي_ينريتشمينت` | `gs2txt.enrichment.pathway.PathwayEnrichment` | دالة |
| `جس_2_تكست_ينريتشمينت_باثوي_باثوي_ينريتشمينت_ينريتش` | `gs2txt.enrichment.pathway.PathwayEnrichment.enrich` | دالة |
| `جس_2_تكست_ينريتشمينت_بي_PPI_ينريتشمينت` | `gs2txt.enrichment.ppi.PPIEnrichment` | دالة |
| `جس_2_تكست_ينريتشمينت_بي_PPI_ينريتشمينت_ينريتش` | `gs2txt.enrichment.ppi.PPIEnrichment.enrich` | دالة |
| `جس_2_تكست_ينريتشمينت_كوستوم_كوستوم_ينريتشمينت` | `gs2txt.enrichment.custom.CustomEnrichment` | دالة |
| `جس_2_تكست_ينريتشمينت_كوستوم_كوستوم_ينريتشمينت_ينريتش` | `gs2txt.enrichment.custom.CustomEnrichment.enrich` | دالة |
| `جس_2_تكست_يو_CSV_ريدير` | `gs2txt.io.CSVReader` | دالة |
| `جس_2_تكست_يو_CSV_ريدير_اقرأ_جين_ملف` | `gs2txt.io.CSVReader.read_gene_file` | دالة |
| `جس_2_تكست_يو_CSV_وريتير` | `gs2txt.io.CSVWriter` | دالة |
| `جس_2_تكست_يو_CSV_وريتير_اكتب_ريسولتس` | `gs2txt.io.CSVWriter.write_results` | دالة |
