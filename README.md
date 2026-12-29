Last updated: 2026-12-06

# مكتبة navec للغة APL

مكتبة navec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `navec`.

## التثبيت

```
عمار مكتبة تحميل navec
```

أو من داخل مشروعك:

```apl
استورد navec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `navec`، فلازم تكون متسطبة:

```
pip install navec
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 97، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نافيك_بق_PQ` | `navec.pq.PQ` | دالة |
| `نافيك_بق_PQ_بريكومبوت` | `navec.pq.PQ.precompute` | دالة |
| `نافيك_بق_PQ_سامبليد` | `navec.pq.PQ.sampled` | دالة |
| `نافيك_بق_PQ_سيم` | `navec.pq.PQ.sim` | دالة |
| `نافيك_بق_PQ_فروم_ملف` | `navec.pq.PQ.from_file` | دالة |
| `نافيك_بق_PQ_ونباك` | `navec.pq.PQ.unpack` | دالة |
| `نافيك_تار_تار` | `navec.tar.Tar` | دالة |
| `نافيك_تار_تار_حمّل` | `navec.tar.Tar.load` | دالة |
| `نافيك_تار_فرّغ_تار` | `navec.tar.DumpTar` | دالة |
| `نافيك_تار_فرّغ_تار_فرّغ` | `navec.tar.DumpTar.dump` | دالة |
| `نافيك_ترين_بق_حشو` | `navec.train.pq.pad` | دالة |
| `نافيك_ترين_بق_كوانتيز` | `navec.train.pq.quantize` | دالة |
| `نافيك_ترين_توكينس_جد_توكينس` | `navec.train.tokens.find_tokens` | دالة |
| `نافيك_ترين_جلوف_اقرأ_تشونكس` | `navec.train.glove.read_chunks` | دالة |
| `نافيك_ترين_جلوف_اقرأ_جلوف_فوكاب` | `navec.train.glove.read_glove_vocab` | دالة |
| `نافيك_ترين_جلوف_اقرأ_جلوف_يمب` | `navec.train.glove.read_glove_emb` | دالة |
| `نافيك_ترين_جلوف_بارس_جلوف_فوكاب` | `navec.train.glove.parse_glove_vocab` | دالة |
| `نافيك_ترين_جلوف_بارس_جلوف_كوك` | `navec.train.glove.parse_glove_cooc` | دالة |
| `نافيك_ترين_جلوف_بارس_جلوف_يمب` | `navec.train.glove.parse_glove_emb` | دالة |
| `نافيك_ترين_جلوف_بارس_سجل` | `navec.train.glove.parse_log` | دالة |
| `نافيك_ترين_جلوف_ترانس_جلوف_فوكاب` | `navec.train.glove.trans_glove_vocab` | دالة |
| `نافيك_ترين_جلوف_ترانس_جلوف_يمب` | `navec.train.glove.trans_glove_emb` | دالة |
| `نافيك_ترين_جلوف_تكرار_اقرأ` | `navec.train.glove.iter_read` | دالة |
| `نافيك_ترين_جلوف_جلوف` | `navec.train.glove.Glove` | دالة |
| `نافيك_ترين_جلوف_جلوف_شوفل` | `navec.train.glove.Glove.shuffle` | دالة |
| `نافيك_ترين_جلوف_جلوف_شوفل_2` | `navec.train.glove.glove_shuffle` | دالة |
| `نافيك_ترين_جلوف_جلوف_فروم_ينف` | `navec.train.glove.Glove.from_env` | دالة |
| `نافيك_ترين_جلوف_جلوف_فوكاب` | `navec.train.glove.Glove.vocab` | دالة |
| `نافيك_ترين_جلوف_جلوف_فوكاب_2` | `navec.train.glove.glove_vocab` | دالة |
| `نافيك_ترين_جلوف_جلوف_كوك` | `navec.train.glove.Glove.cooc` | دالة |
| `نافيك_ترين_جلوف_جلوف_كوك_2` | `navec.train.glove.glove_cooc` | دالة |
| `نافيك_ترين_جلوف_جلوف_يمب` | `navec.train.glove.Glove.emb` | دالة |
| `نافيك_ترين_جلوف_جلوف_يمب_2` | `navec.train.glove.glove_emb` | دالة |
| `نافيك_ترين_جلوف_حمّل_جلوف_فوكاب` | `navec.train.glove.load_glove_vocab` | دالة |
| `نافيك_ترين_جلوف_حمّل_جلوف_كوك` | `navec.train.glove.load_glove_cooc` | دالة |
| `نافيك_ترين_جلوف_حمّل_جلوف_يمب` | `navec.train.glove.load_glove_emb` | دالة |
| `نافيك_ترين_جلوف_فورمات_جلوف_فوكاب` | `navec.train.glove.format_glove_vocab` | دالة |
| `نافيك_ترين_جلوف_فورمات_جلوف_كوك` | `navec.train.glove.format_glove_cooc` | دالة |
| `نافيك_ترين_س_3_S3` | `navec.train.s3.S3` | دالة |
| `نافيك_ترين_س_3_S3_دونلود` | `navec.train.s3.S3.download` | دالة |
| `نافيك_ترين_س_3_S3_فروم_ينف` | `navec.train.s3.S3.from_env` | دالة |
| `نافيك_ترين_س_3_S3_وبلود` | `navec.train.s3.S3.upload` | دالة |
| `نافيك_ترين_س_3_بروجريس` | `navec.train.s3.Progress` | دالة |
| `نافيك_ترين_س_3_بروجريس_شو` | `navec.train.s3.Progress.show` | دالة |
| `نافيك_ترين_س_3_جلب_كلينت` | `navec.train.s3.get_client` | دالة |
| `نافيك_ترين_س_3_دونلود` | `navec.train.s3.download` | دالة |
| `نافيك_ترين_س_3_وبلود` | `navec.train.s3.upload` | دالة |
| `نافيك_ترين_سجل_سجل_معلومات` | `navec.train.log.log_info` | دالة |
| `نافيك_ترين_كتل_باك_افتح_بين` | `navec.train.ctl.pack.open_bin` | دالة |
| `نافيك_ترين_كتل_باك_باك` | `navec.train.ctl.pack.pack` | دالة |
| `نافيك_ترين_كتل_بق_بق_حشو` | `navec.train.ctl.pq.pq_pad` | دالة |
| `نافيك_ترين_كتل_بق_بق_فيت` | `navec.train.ctl.pq.pq_fit` | دالة |
| `نافيك_ترين_كتل_توكينيز_توكينيز` | `navec.train.ctl.tokenize.tokenize` | دالة |
| `نافيك_ترين_كتل_س_3_س_3_دونلود` | `navec.train.ctl.s3.s3_download` | دالة |
| `نافيك_ترين_كتل_س_3_س_3_وبلود` | `navec.train.ctl.s3.s3_upload` | دالة |
| `نافيك_ترين_كتل_فوكاب_فوكاب_باك` | `navec.train.ctl.vocab.vocab_pack` | دالة |
| `نافيك_ترين_كتل_فوكاب_فوكاب_عدد` | `navec.train.ctl.vocab.vocab_count` | دالة |
| `نافيك_ترين_كتل_فوكاب_فوكاب_كوانتيل` | `navec.train.ctl.vocab.vocab_quantile` | دالة |
| `نافيك_ترين_كتل_فوكاب_فوكاب_ونباك` | `navec.train.ctl.vocab.vocab_unpack` | دالة |
| `نافيك_ترين_كتل_كوربوس_كوربوس_اقرأ` | `navec.train.ctl.corpus.corpus_read` | دالة |
| `نافيك_ترين_كتل_كوك_كوك_بارس` | `navec.train.ctl.cooc.cooc_parse` | دالة |
| `نافيك_ترين_كتل_كوك_كوك_شوفل` | `navec.train.ctl.cooc.cooc_shuffle` | دالة |
| `نافيك_ترين_كتل_كوك_كوك_عدد` | `navec.train.ctl.cooc.cooc_count` | دالة |
| `نافيك_ترين_كتل_ميرج_ألحق_سينتينيل` | `navec.train.ctl.merge.append_sentinel` | دالة |
| `نافيك_ترين_كتل_ميرج_أول` | `navec.train.ctl.merge.first` | دالة |
| `نافيك_ترين_كتل_ميرج_بارس_أزواج` | `navec.train.ctl.merge.parse_pairs` | دالة |
| `نافيك_ترين_كتل_ميرج_ثانية` | `navec.train.ctl.merge.second` | دالة |
| `نافيك_ترين_كتل_ميرج_حمّل_ديكوديد_كوك` | `navec.train.ctl.merge.load_decoded_cooc` | دالة |
| `نافيك_ترين_كتل_ميرج_ديكود_كوك` | `navec.train.ctl.merge.decode_cooc` | دالة |
| `نافيك_ترين_كتل_ميرج_فوكاب_كلمات` | `navec.train.ctl.merge.vocab_words` | دالة |
| `نافيك_ترين_كتل_ميرج_فوكاب_يدس` | `navec.train.ctl.merge.vocab_ids` | دالة |
| `نافيك_ترين_كتل_ميرج_مجموع_جراوبس` | `navec.train.ctl.merge.sum_groups` | دالة |
| `نافيك_ترين_كتل_ميرج_ميرج` | `navec.train.ctl.merge.merge` | دالة |
| `نافيك_ترين_كتل_ميرج_ميرج_فوكابس` | `navec.train.ctl.merge.merge_vocabs` | دالة |
| `نافيك_ترين_كتل_ميرج_ميرج_كوكس` | `navec.train.ctl.merge.merge_coocs` | دالة |
| `نافيك_ترين_كتل_ميرج_ينكود_كوك` | `navec.train.ctl.merge.encode_cooc` | دالة |
| `نافيك_ترين_كتل_يمب_يمب_فيت` | `navec.train.ctl.emb.emb_fit` | دالة |
| `نافيك_ترين_كوانتيليس_اسحب` | `navec.train.quantiles.pop` | دالة |
| `نافيك_ترين_كوانتيليس_جلب_كوانتيليس` | `navec.train.quantiles.get_quantiles` | دالة |
| `نافيك_ريكورد_ريكورد` | `navec.record.Record` | دالة |
| `نافيك_فوكاب_فوكاب` | `navec.vocab.Vocab` | دالة |
| `نافيك_فوكاب_فوكاب_توب` | `navec.vocab.Vocab.top` | دالة |
| `نافيك_فوكاب_فوكاب_جلب` | `navec.vocab.Vocab.get` | دالة |
| `نافيك_فوكاب_فوكاب_سامبليد` | `navec.vocab.Vocab.sampled` | دالة |
| `نافيك_فوكاب_فوكاب_عدد` | `navec.vocab.Vocab.count` | دالة |
| `نافيك_فوكاب_فوكاب_فروم_جلوف` | `navec.vocab.Vocab.from_glove` | دالة |
| `نافيك_فوكاب_فوكاب_فروم_ملف` | `navec.vocab.Vocab.from_file` | دالة |
| `نافيك_ميتا_ميتا` | `navec.meta.Meta` | دالة |
| `نافيك_ميتا_ميتا_تشيك_بروتوكول` | `navec.meta.Meta.check_protocol` | دالة |
| `نافيك_ميتا_ميتا_فروم_جسون` | `navec.meta.Meta.from_json` | دالة |
| `نافيك_ميتا_ميتا_فروم_ملف` | `navec.meta.Meta.from_file` | دالة |
| `نافيك_نافيك_نافيك` | `navec.navec.Navec` | دالة |
| `نافيك_نافيك_نافيك_جلب` | `navec.navec.Navec.get` | دالة |
| `نافيك_نافيك_نافيك_حمّل` | `navec.navec.Navec.load` | دالة |
| `نافيك_نافيك_نافيك_سامبليد` | `navec.navec.Navec.sampled` | دالة |
| `نافيك_نافيك_نافيك_سيم` | `navec.navec.Navec.sim` | دالة |
| `نافيك_نافيك_نافيك_فرّغ` | `navec.navec.Navec.dump` | دالة |
| `نافيك_ترين_جلوف_COOC_ريكورد` | `navec.train.glove.COOC_RECORD` | ثابت |
| `نافيك_ترين_جلوف_COOC_ريكورد_SIZE` | `navec.train.glove.COOC_RECORD_SIZE` | ثابت |
| `نافيك_ترين_جلوف_KB` | `navec.train.glove.KB` | ثابت |
| `نافيك_ترين_جلوف_MB` | `navec.train.glove.MB` | ثابت |
| `نافيك_ترين_جلوف_PIPE` | `navec.train.glove.PIPE` | ثابت |
| `نافيك_ترين_جلوف_ديفنول` | `navec.train.glove.DEVNULL` | ثابت |
| `نافيك_ترين_س_3_URL` | `navec.train.s3.URL` | ثابت |
| `نافيك_ترين_كتل_كوربوس_BURIY_NEWS` | `navec.train.ctl.corpus.BURIY_NEWS` | ثابت |
| `نافيك_ترين_كتل_كوربوس_BURIY_ويبهوس` | `navec.train.ctl.corpus.BURIY_WEBHOSE` | ثابت |
| `نافيك_ترين_كتل_كوربوس_LENTA` | `navec.train.ctl.corpus.LENTA` | ثابت |
| `نافيك_ترين_كتل_كوربوس_ODS_جازيتا` | `navec.train.ctl.corpus.ODS_GAZETA` | ثابت |
| `نافيك_ترين_كتل_كوربوس_ODS_ينتيرفاكس` | `navec.train.ctl.corpus.ODS_INTERFAX` | ثابت |
| `نافيك_ترين_كتل_كوربوس_RIA` | `navec.train.ctl.corpus.RIA` | ثابت |
| `نافيك_ترين_كتل_كوربوس_TAIGA_PROZA` | `navec.train.ctl.corpus.TAIGA_PROZA` | ثابت |
| `نافيك_ترين_كتل_كوربوس_TAIGA_فونتانكا` | `navec.train.ctl.corpus.TAIGA_FONTANKA` | ثابت |
| `نافيك_ترين_كتل_كوربوس_WIKI` | `navec.train.ctl.corpus.WIKI` | ثابت |
| `نافيك_ترين_كتل_كوربوس_ليبروسيك` | `navec.train.ctl.corpus.LIBRUSEC` | ثابت |
| `نافيك_ترين_كتل_كوك_MB` | `navec.train.ctl.cooc.MB` | ثابت |
| `نافيك_فوكاب_PAD` | `navec.vocab.PAD` | ثابت |
| `نافيك_فوكاب_UNK` | `navec.vocab.UNK` | ثابت |
| `نافيك_ميتا_ميتا_بروتوكول` | `navec.meta.Meta.PROTOCOL` | ثابت |
| `نافيك_نافيك_META` | `navec.navec.META` | ثابت |
| `نافيك_نافيك_PQ` | `navec.navec.PQ_` | ثابت |
| `نافيك_نافيك_VOCAB` | `navec.navec.VOCAB` | ثابت |
