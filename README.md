<p align="center">
  <a href="https://iranrouter.github.io/awesome-ai-iran/"><img src="./assets/icon.svg" alt="Awesome AI Iran" width="68" height="68"></a>
</p>

<h1 align="center">Awesome AI Iran | منابع منتخب هوش مصنوعی در ایران</h1>

<p align="center">
  <a href="https://iranrouter.github.io/awesome-ai-iran/"><img alt="Interactive Directory" src="https://img.shields.io/badge/Interactive%20Directory-iranrouter.github.io-c7682b?style=flat-square"></a>
  <img alt="Verified Resources" src="https://img.shields.io/badge/Resources-31%20verified-27457f?style=flat-square">
  <a href="https://github.com/IranRouter/awesome-ai-iran/issues/new?template=add-resource.yml"><img alt="Suggest a Resource" src="https://img.shields.io/badge/PRs-welcome-176b43?style=flat-square"></a>
</p>

<div dir="rtl">

فهرست جامع، ساختاریافته و راستی‌آزمایی‌شده از **کتابخانه‌ها، مدل‌های زبانی فارسی، دیتاست‌ها، ابزارهای گفتار، فونت و منابع یادگیری هوش مصنوعی در ایران**.

- **جست‌وجو و مرور آنلاین:** [iranrouter.github.io/awesome-ai-iran](https://iranrouter.github.io/awesome-ai-iran/) (با فونت وزیرمتن و فیلتر دسته‌ای)
- **منبع واحد داده:** [`data/resources.json`](data/resources.json) (31 منبع بررسی‌شده — آخرین به‌روزرسانی: `2026-12-20`)
- **پیشنهاد منبع جدید:** یک [Issue با فرم آماده](https://github.com/IranRouter/awesome-ai-iran/issues/new?template=add-resource.yml) باز کنید یا مستقیم Pull Request بفرستید.
- این فهرست با همکاری جامعه متن‌باز و توسط [ایران روتر](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=readme-intro-fa) (`iranrouter.com`) نگهداری می‌شود.

## فهرست دسته‌ها

- [پردازش متن فارسی (NLP) — Persian NLP Toolkits](#nlp) (5)
- [مدل‌های زبانی و آزمایشگاه‌ها — Persian Models & Labs](#models) (7)
- [دیتاست‌ها و بنچمارک‌ها — Datasets & Benchmarks](#datasets) (4)
- [گفتار و صوت فارسی — Speech & Audio](#speech) (2)
- [ابزارهای توسعه‌دهندگان، فونت و زیرساخت — Developer Tools, Fonts & Infra](#infra) (8)
- [فهرست‌ها، آموزش و منابع یادگیری — Curated Lists & Learning](#learn) (5)

<a id="nlp"></a>
## پردازش متن فارسی (NLP)

کتابخانه‌های متن‌باز پایتون برای نرمال‌سازی، توکن‌سازی، ریشه‌یابی و تحلیل متن فارسی.

| منبع | توضیح | برچسب‌ها |
|---|---|---|
| [Hazm](https://github.com/roshan-research/hazm) | محبوب‌ترین کتابخانه پایتون برای پردازش متن فارسی: نرمال‌سازی، توکن‌سازی، ریشه‌یابی و برچسب‌گذاری. | `python` · `nlp` · `roshan` |
| [Hezar](https://github.com/hezarai/hezar) | کتابخانه همه‌کاره هوش مصنوعی فارسی (NLP، بینایی ماشین، OCR و گفتار) یکپارچه با Hugging Face. | `python` · `pytorch` · `ocr` · `nlp` |
| [DadmaTools](https://github.com/Dadmatech/DadmaTools) | جعبه ابزار عصبی پردازش زبان فارسی توسعه داده شده توسط دادماتک (بر پایه مدل‌های ParsBERT و spaCy). | `python` · `nlp` · `spacy` |
| [Parsivar](https://github.com/ICTRC/Parsivar) | مجموعه ابزار پردازش زبان فارسی برای پیش‌پردازش، توکن‌سازی و تحلیل صرفی. | `python` · `nlp` · `morphology` |
| [Shekar](https://github.com/amirivojdan/shekar) | کتابخانه مدرن و ماژولار پایتون برای ساده‌سازی پردازش متن فارسی در اپلیکیشن‌های جدید. | `python` · `nlp` · `modern` |

<a id="models"></a>
## مدل‌های زبانی و آزمایشگاه‌ها

مدل‌های متن‌باز فارسی (BERT، LLaMA، Mistral) و سازمان‌های فعال روی Hugging Face.

| منبع | توضیح | برچسب‌ها |
|---|---|---|
| [ParsBERT](https://github.com/hooshvare/parsbert) | مدل تک‌زبانه BERT پیش‌آموزش‌دیده روی حجم گسترده‌ای از متون فارسی برای طبقه‌بندی، احساسات و NER. | `bert` · `transformers` · `huggingface` |
| [Dorna-Llama3-8B-Instruct](https://huggingface.co/PartAI/Dorna-Llama3-8B-Instruct) | مدل زبانی بزرگ فارسی پارت (بر پایه Llama 3) بهینه‌سازی‌شده برای دستورپذیری فارسی. | `llm` · `llama` · `partai` |
| [Dorna2-Llama3.1-8B-Instruct](https://huggingface.co/PartAI/Dorna2-Llama3.1-8B-Instruct) | نسل دوم مدل فارسی درنا بر پایه Llama 3.1 8B با عملکرد بهتر در درک و تولید متن فارسی. | `llm` · `llama3.1` · `partai` |
| [Maral-7B-alpha-1](https://huggingface.co/MaralGPT/Maral-7B-alpha-1) | مدل زبانی متن‌باز فارسی بر پایه Mistral 7B همراه با مخزن پروژه maralgpt. | `llm` · `mistral` · `open-weights` |
| [HooshvareLab (Hugging Face)](https://huggingface.co/HooshvareLab) | مجموعه مدل‌ها و چک‌پوینت‌های فارسی آزمایشگاه هوشواره شامل ParsBERT و نسخه‌های سبک‌تر. | `huggingface` · `organization` · `bert` |
| [PartAI (Hugging Face)](https://huggingface.co/PartAI) | پروفایل مرکز هوش مصنوعی پارت روی Hugging Face؛ منتشرکننده مدل‌های درنا و ابزارهای ارزیابی. | `huggingface` · `organization` · `llm` |
| [ViraIntelligentDataMining](https://huggingface.co/ViraIntelligentDataMining) | سازمان تحقیقاتی منتشرکننده مدل‌های فارسی مانند PersianLLaMA و AriaBERT روی Hugging Face. | `huggingface` · `organization` · `llm` |

<a id="datasets"></a>
## دیتاست‌ها و بنچمارک‌ها

مجموعه‌داده‌های استاندارد پرسش‌وپاسخ، استنتاج متنی و ارزیابی درک زبان فارسی.

| منبع | توضیح | برچسب‌ها |
|---|---|---|
| [ParsiNLU](https://github.com/persiannlp/parsinlu) | مجموعه جامع وظایف و بنچمارک‌های سطح بالای درک زبان فارسی (خواندن، ترجمه، تحلیل احساسات و استنتاج). | `benchmark` · `dataset` · `nlu` |
| [PersianQA](https://github.com/sajjjadayobi/PersianQA) | دیتاست پرسش‌وپاسخ و درک مطلب فارسی بر پایه ویکی‌پدیای فارسی همراه با مدل‌های مرجع. | `dataset` · `qa` · `wikipedia` |
| [FarsTail](https://github.com/dml-qom/FarsTail) | دیتاست بزرگ‌مقیاس فارسی برای استنتاج زبان طبیعی (NLI) و تشخیص رابطه‌های متنی. | `dataset` · `nli` · `inference` |
| [persiannlp (Hugging Face)](https://huggingface.co/persiannlp) | مخزن مدل‌ها و مجموعه‌داده‌های مرتبط با بنچمارک ParsiNLU روی Hugging Face. | `huggingface` · `dataset` · `benchmark` |

<a id="speech"></a>
## گفتار و صوت فارسی

ابزارها و ربات‌های متن‌باز تبدیل گفتار به متن (ASR) و متن به گفتار (TTS) برای فارسی.

| منبع | توضیح | برچسب‌ها |
|---|---|---|
| [persian-tts-bot](https://github.com/Soebb/persian-tts-bot) | ربات تلگرام متن‌باز برای تبدیل گفتار فارسی به متن (ASR) و متن به گفتار (TTS). | `tts` · `asr` · `telegram` · `speech` |
| [Hezar (Hugging Face Hub)](https://huggingface.co/hezarai) | مدل‌های آماده فارسی برای OCR، تشخیص گفتار و پردازش متن در پلتفرم Hugging Face. | `ocr` · `speech` · `huggingface` |

<a id="infra"></a>
## ابزارهای توسعه‌دهندگان، فونت و زیرساخت

درگاه API، تنظیم ابزارهای کدنویسی، قالب ربات، فونت استاندارد و ابزارهای تاریخ شمسی.

| منبع | توضیح | برچسب‌ها |
|---|---|---|
| [ایران روتر (IranRouter)](https://iranrouter.com/fa?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=resource-site) | درگاه رسمی API هوش مصنوعی در ایران: دسترسی به بیش از ۵۷۰ مدل (GPT، Claude، Gemini، DeepSeek) با یک کلید ir- و پرداخت ریالی. | `api` · `gateway` · `iranrouter` · `openai-compatible` |
| [IranRouter/ai-coding-setup](https://github.com/IranRouter/ai-coding-setup) | فایل‌های تنظیم آماده، ابزار بررسی آفلاین و تولیدکننده مرورگری کانفیگ برای Claude Code، opencode، Codex، Continue، Cursor و Cline. | `cursor` · `claude-code` · `opencode` · `codex` |
| [IranRouter/telegram-ai-bot-template](https://github.com/IranRouter/telegram-ai-bot-template) | قالب ربات دستیار اتوماتیک تلگرام بدون وابستگی خارجی با حافظه SQLite، سوییچ مدل، شخصیت‌ها و Docker امن. | `telegram` · `bot` · `python` · `docker` |
| [IranRouter/examples](https://github.com/IranRouter/examples) | نمونه‌کدهای رسمی اتصال به API ایران روتر در Python، Node.js و Go همراه با استریم SSE و Function Calling. | `python` · `node` · `go` · `api` |
| [IranRouter/models.dev](https://github.com/IranRouter/models.dev) | پایگاه داده متن‌باز و ساختاریافته مشخصات مدل‌های هوش مصنوعی. | `models` · `catalog` · `open-source` |
| [Vazirmatn (وزیرمتن)](https://github.com/rastikerdar/vazirmatn) | فونت متن‌باز و استاندارد فارسی/عربی (Variable و Webfont) مناسب رابط کاربری محصولات و ابزارهای هوش مصنوعی. | `font` · `rtl` · `persian` · `ui` |
| [persiantools](https://github.com/majiidd/persiantools) | ابزار پایتون برای تبدیل تاریخ شمسی (جلالی)، ارقام فارسی و کاراکترهای فارسی در پایپلاین‌های هوش مصنوعی. | `python` · `jalali` · `digits` |
| [jdatetime](https://github.com/slashmili/jdatetime) | ماژول تقویم شمسی برای پایتون با API هم‌ساختار ماژول استاندارد datetime. | `python` · `calendar` · `jalali` |

<a id="learn"></a>
## فهرست‌ها، آموزش و منابع یادگیری

مجموعه‌فهرست‌های مرجع و مقاله‌های آموزشی فارسی برای ساخت محصول با هوش مصنوعی.

| منبع | توضیح | برچسب‌ها |
|---|---|---|
| [awesome-persian-nlp-ir](https://github.com/mhbashari/awesome-persian-nlp-ir) | فهرست مرجع و پرستاره ابزارها، مقاله‌ها و منابع پردازش زبان طبیعی و بازیابی اطلاعات فارسی. | `awesome` · `nlp` · `research` |
| [Awesome-Persian-LLM](https://github.com/MohammadHeydari/Awesome-Persian-LLM) | فهرست تخصصی مدل‌های زبانی بزرگ (LLM)، دیتاست‌ها و پژوهش‌های مرتبط با زبان فارسی. | `awesome` · `llm` · `research` |
| [مقالات آموزشی ایران روتر](https://iranrouter.com/fa/learn?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=resource-learn) | راهنماهای کاربردی فارسی درباره مفاهیم و اتصال ابزارها به API هوش مصنوعی. | `persian` · `tutorial` · `iranrouter` |
| [بلاگ فنی ایران روتر](https://iranrouter.com/fa/blog?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=resource-blog) | مقاله‌های عمیق فارسی درباره Reasoning، Function Calling، Embedding، RAG و انتخاب مدل. | `blog` · `rag` · `embedding` · `function-calling` |
| [مستندات شروع سریع ایران روتر](https://iranrouter.com/fa/docs/quickstart?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=resource-quickstart) | راهنمای رسمی گام‌به‌گام دریافت کلید ir- و ارسال اولین درخواست به مدل‌های جهانی. | `docs` · `quickstart` · `api` |

## مشارکت

برای افزودن منبع جدید فقط فایل [`data/resources.json`](data/resources.json) را ویرایش کنید و اسکریپت زیر را اجرا کنید تا `README.md` و `site/resources.json` به‌صورت خودکار به‌روزرسانی شوند:

</div>

```bash
python3 scripts/build_and_validate.py
python3 -m unittest discover -s tests -v
```

---

## English Summary

A curated, schema-validated, bilingual directory of open-source **Persian & Iranian AI resources**: NLP toolkits (`Hazm`, `Hezar`, `DadmaTools`, `Parsivar`, `Shekar`), Persian models & labs (`ParsBERT`, `Dorna`, `Maral`, `HooshvareLab`, `PartAI`, `ViraIntelligentDataMining`), datasets & benchmarks (`ParsiNLU`, `PersianQA`, `FarsTail`), speech tools, fonts (`Vazirmatn`), infrastructure, and learning resources.

- Browse interactively: [iranrouter.github.io/awesome-ai-iran](https://iranrouter.github.io/awesome-ai-iran/)
- Maintained openly by [IranRouter](https://iranrouter.com/en?utm_source=github&utm_medium=referral&utm_campaign=evergreen-awesome-ai-iran&utm_content=readme-en) (`iranrouter.com`) — the official AI API gateway for Iran (one `ir-` key, 570+ models, Rial billing).
- Related repositories: [`examples`](https://github.com/IranRouter/examples) · [`ai-coding-setup`](https://github.com/IranRouter/ai-coding-setup) · [`telegram-ai-bot-template`](https://github.com/IranRouter/telegram-ai-bot-template) · [`models.dev`](https://github.com/IranRouter/models.dev)

<div dir="rtl">

> تنها وب‌سایت رسمی برند ایران روتر **iranrouter.com** است.

</div>

## Contributing & Security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
