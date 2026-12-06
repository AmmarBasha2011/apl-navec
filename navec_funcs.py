"""مولّد تلقائياً — مكتبة navec لـ APL.

مكتبة navec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية navec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NAVEC_FUNCS = {
    "نافيك_بق_PQ": "navec.pq.PQ",
    "نافيك_بق_PQ_بريكومبوت": "navec.pq.PQ.precompute",
    "نافيك_بق_PQ_سامبليد": "navec.pq.PQ.sampled",
    "نافيك_بق_PQ_سيم": "navec.pq.PQ.sim",
    "نافيك_بق_PQ_فروم_ملف": "navec.pq.PQ.from_file",
    "نافيك_بق_PQ_ونباك": "navec.pq.PQ.unpack",
    "نافيك_تار_تار": "navec.tar.Tar",
    "نافيك_تار_تار_حمّل": "navec.tar.Tar.load",
    "نافيك_تار_فرّغ_تار": "navec.tar.DumpTar",
    "نافيك_تار_فرّغ_تار_فرّغ": "navec.tar.DumpTar.dump",
    "نافيك_ترين_بق_حشو": "navec.train.pq.pad",
    "نافيك_ترين_بق_كوانتيز": "navec.train.pq.quantize",
    "نافيك_ترين_توكينس_جد_توكينس": "navec.train.tokens.find_tokens",
    "نافيك_ترين_جلوف_اقرأ_تشونكس": "navec.train.glove.read_chunks",
    "نافيك_ترين_جلوف_اقرأ_جلوف_فوكاب": "navec.train.glove.read_glove_vocab",
    "نافيك_ترين_جلوف_اقرأ_جلوف_يمب": "navec.train.glove.read_glove_emb",
    "نافيك_ترين_جلوف_بارس_جلوف_فوكاب": "navec.train.glove.parse_glove_vocab",
    "نافيك_ترين_جلوف_بارس_جلوف_كوك": "navec.train.glove.parse_glove_cooc",
    "نافيك_ترين_جلوف_بارس_جلوف_يمب": "navec.train.glove.parse_glove_emb",
    "نافيك_ترين_جلوف_بارس_سجل": "navec.train.glove.parse_log",
    "نافيك_ترين_جلوف_ترانس_جلوف_فوكاب": "navec.train.glove.trans_glove_vocab",
    "نافيك_ترين_جلوف_ترانس_جلوف_يمب": "navec.train.glove.trans_glove_emb",
    "نافيك_ترين_جلوف_تكرار_اقرأ": "navec.train.glove.iter_read",
    "نافيك_ترين_جلوف_جلوف": "navec.train.glove.Glove",
    "نافيك_ترين_جلوف_جلوف_شوفل": "navec.train.glove.Glove.shuffle",
    "نافيك_ترين_جلوف_جلوف_شوفل_2": "navec.train.glove.glove_shuffle",
    "نافيك_ترين_جلوف_جلوف_فروم_ينف": "navec.train.glove.Glove.from_env",
    "نافيك_ترين_جلوف_جلوف_فوكاب": "navec.train.glove.Glove.vocab",
    "نافيك_ترين_جلوف_جلوف_فوكاب_2": "navec.train.glove.glove_vocab",
    "نافيك_ترين_جلوف_جلوف_كوك": "navec.train.glove.Glove.cooc",
    "نافيك_ترين_جلوف_جلوف_كوك_2": "navec.train.glove.glove_cooc",
    "نافيك_ترين_جلوف_جلوف_يمب": "navec.train.glove.Glove.emb",
    "نافيك_ترين_جلوف_جلوف_يمب_2": "navec.train.glove.glove_emb",
    "نافيك_ترين_جلوف_حمّل_جلوف_فوكاب": "navec.train.glove.load_glove_vocab",
    "نافيك_ترين_جلوف_حمّل_جلوف_كوك": "navec.train.glove.load_glove_cooc",
    "نافيك_ترين_جلوف_حمّل_جلوف_يمب": "navec.train.glove.load_glove_emb",
    "نافيك_ترين_جلوف_فورمات_جلوف_فوكاب": "navec.train.glove.format_glove_vocab",
    "نافيك_ترين_جلوف_فورمات_جلوف_كوك": "navec.train.glove.format_glove_cooc",
    "نافيك_ترين_س_3_S3": "navec.train.s3.S3",
    "نافيك_ترين_س_3_S3_دونلود": "navec.train.s3.S3.download",
    "نافيك_ترين_س_3_S3_فروم_ينف": "navec.train.s3.S3.from_env",
    "نافيك_ترين_س_3_S3_وبلود": "navec.train.s3.S3.upload",
    "نافيك_ترين_س_3_بروجريس": "navec.train.s3.Progress",
    "نافيك_ترين_س_3_بروجريس_شو": "navec.train.s3.Progress.show",
    "نافيك_ترين_س_3_جلب_كلينت": "navec.train.s3.get_client",
    "نافيك_ترين_س_3_دونلود": "navec.train.s3.download",
    "نافيك_ترين_س_3_وبلود": "navec.train.s3.upload",
    "نافيك_ترين_سجل_سجل_معلومات": "navec.train.log.log_info",
    "نافيك_ترين_كتل_باك_افتح_بين": "navec.train.ctl.pack.open_bin",
    "نافيك_ترين_كتل_باك_باك": "navec.train.ctl.pack.pack",
    "نافيك_ترين_كتل_بق_بق_حشو": "navec.train.ctl.pq.pq_pad",
    "نافيك_ترين_كتل_بق_بق_فيت": "navec.train.ctl.pq.pq_fit",
    "نافيك_ترين_كتل_توكينيز_توكينيز": "navec.train.ctl.tokenize.tokenize",
    "نافيك_ترين_كتل_س_3_س_3_دونلود": "navec.train.ctl.s3.s3_download",
    "نافيك_ترين_كتل_س_3_س_3_وبلود": "navec.train.ctl.s3.s3_upload",
    "نافيك_ترين_كتل_فوكاب_فوكاب_باك": "navec.train.ctl.vocab.vocab_pack",
    "نافيك_ترين_كتل_فوكاب_فوكاب_عدد": "navec.train.ctl.vocab.vocab_count",
    "نافيك_ترين_كتل_فوكاب_فوكاب_كوانتيل": "navec.train.ctl.vocab.vocab_quantile",
    "نافيك_ترين_كتل_فوكاب_فوكاب_ونباك": "navec.train.ctl.vocab.vocab_unpack",
    "نافيك_ترين_كتل_كوربوس_كوربوس_اقرأ": "navec.train.ctl.corpus.corpus_read",
    "نافيك_ترين_كتل_كوك_كوك_بارس": "navec.train.ctl.cooc.cooc_parse",
    "نافيك_ترين_كتل_كوك_كوك_شوفل": "navec.train.ctl.cooc.cooc_shuffle",
    "نافيك_ترين_كتل_كوك_كوك_عدد": "navec.train.ctl.cooc.cooc_count",
    "نافيك_ترين_كتل_ميرج_ألحق_سينتينيل": "navec.train.ctl.merge.append_sentinel",
    "نافيك_ترين_كتل_ميرج_أول": "navec.train.ctl.merge.first",
    "نافيك_ترين_كتل_ميرج_بارس_أزواج": "navec.train.ctl.merge.parse_pairs",
    "نافيك_ترين_كتل_ميرج_ثانية": "navec.train.ctl.merge.second",
    "نافيك_ترين_كتل_ميرج_حمّل_ديكوديد_كوك": "navec.train.ctl.merge.load_decoded_cooc",
    "نافيك_ترين_كتل_ميرج_ديكود_كوك": "navec.train.ctl.merge.decode_cooc",
    "نافيك_ترين_كتل_ميرج_فوكاب_كلمات": "navec.train.ctl.merge.vocab_words",
    "نافيك_ترين_كتل_ميرج_فوكاب_يدس": "navec.train.ctl.merge.vocab_ids",
    "نافيك_ترين_كتل_ميرج_مجموع_جراوبس": "navec.train.ctl.merge.sum_groups",
    "نافيك_ترين_كتل_ميرج_ميرج": "navec.train.ctl.merge.merge",
    "نافيك_ترين_كتل_ميرج_ميرج_فوكابس": "navec.train.ctl.merge.merge_vocabs",
    "نافيك_ترين_كتل_ميرج_ميرج_كوكس": "navec.train.ctl.merge.merge_coocs",
    "نافيك_ترين_كتل_ميرج_ينكود_كوك": "navec.train.ctl.merge.encode_cooc",
    "نافيك_ترين_كتل_يمب_يمب_فيت": "navec.train.ctl.emb.emb_fit",
    "نافيك_ترين_كوانتيليس_اسحب": "navec.train.quantiles.pop",
    "نافيك_ترين_كوانتيليس_جلب_كوانتيليس": "navec.train.quantiles.get_quantiles",
    "نافيك_ريكورد_ريكورد": "navec.record.Record",
    "نافيك_فوكاب_فوكاب": "navec.vocab.Vocab",
    "نافيك_فوكاب_فوكاب_توب": "navec.vocab.Vocab.top",
    "نافيك_فوكاب_فوكاب_جلب": "navec.vocab.Vocab.get",
    "نافيك_فوكاب_فوكاب_سامبليد": "navec.vocab.Vocab.sampled",
    "نافيك_فوكاب_فوكاب_عدد": "navec.vocab.Vocab.count",
    "نافيك_فوكاب_فوكاب_فروم_جلوف": "navec.vocab.Vocab.from_glove",
    "نافيك_فوكاب_فوكاب_فروم_ملف": "navec.vocab.Vocab.from_file",
    "نافيك_ميتا_ميتا": "navec.meta.Meta",
    "نافيك_ميتا_ميتا_تشيك_بروتوكول": "navec.meta.Meta.check_protocol",
    "نافيك_ميتا_ميتا_فروم_جسون": "navec.meta.Meta.from_json",
    "نافيك_ميتا_ميتا_فروم_ملف": "navec.meta.Meta.from_file",
    "نافيك_نافيك_نافيك": "navec.navec.Navec",
    "نافيك_نافيك_نافيك_جلب": "navec.navec.Navec.get",
    "نافيك_نافيك_نافيك_حمّل": "navec.navec.Navec.load",
    "نافيك_نافيك_نافيك_سامبليد": "navec.navec.Navec.sampled",
    "نافيك_نافيك_نافيك_سيم": "navec.navec.Navec.sim",
    "نافيك_نافيك_نافيك_فرّغ": "navec.navec.Navec.dump",
}

NAVEC_CONSTS = {
    "نافيك_ترين_جلوف_COOC_ريكورد": "navec.train.glove.COOC_RECORD",
    "نافيك_ترين_جلوف_COOC_ريكورد_SIZE": "navec.train.glove.COOC_RECORD_SIZE",
    "نافيك_ترين_جلوف_KB": "navec.train.glove.KB",
    "نافيك_ترين_جلوف_MB": "navec.train.glove.MB",
    "نافيك_ترين_جلوف_PIPE": "navec.train.glove.PIPE",
    "نافيك_ترين_جلوف_ديفنول": "navec.train.glove.DEVNULL",
    "نافيك_ترين_س_3_URL": "navec.train.s3.URL",
    "نافيك_ترين_كتل_كوربوس_BURIY_NEWS": "navec.train.ctl.corpus.BURIY_NEWS",
    "نافيك_ترين_كتل_كوربوس_BURIY_ويبهوس": "navec.train.ctl.corpus.BURIY_WEBHOSE",
    "نافيك_ترين_كتل_كوربوس_LENTA": "navec.train.ctl.corpus.LENTA",
    "نافيك_ترين_كتل_كوربوس_ODS_جازيتا": "navec.train.ctl.corpus.ODS_GAZETA",
    "نافيك_ترين_كتل_كوربوس_ODS_ينتيرفاكس": "navec.train.ctl.corpus.ODS_INTERFAX",
    "نافيك_ترين_كتل_كوربوس_RIA": "navec.train.ctl.corpus.RIA",
    "نافيك_ترين_كتل_كوربوس_TAIGA_PROZA": "navec.train.ctl.corpus.TAIGA_PROZA",
    "نافيك_ترين_كتل_كوربوس_TAIGA_فونتانكا": "navec.train.ctl.corpus.TAIGA_FONTANKA",
    "نافيك_ترين_كتل_كوربوس_WIKI": "navec.train.ctl.corpus.WIKI",
    "نافيك_ترين_كتل_كوربوس_ليبروسيك": "navec.train.ctl.corpus.LIBRUSEC",
    "نافيك_ترين_كتل_كوك_MB": "navec.train.ctl.cooc.MB",
    "نافيك_فوكاب_PAD": "navec.vocab.PAD",
    "نافيك_فوكاب_UNK": "navec.vocab.UNK",
    "نافيك_ميتا_ميتا_بروتوكول": "navec.meta.Meta.PROTOCOL",
    "نافيك_نافيك_META": "navec.navec.META",
    "نافيك_نافيك_PQ": "navec.navec.PQ_",
    "نافيك_نافيك_VOCAB": "navec.navec.VOCAB",
}

IMPORT_MODULES = ['navec', 'navec.meta', 'navec.navec', 'navec.pq', 'navec.record', 'navec.tar', 'navec.train.ctl.cooc', 'navec.train.ctl.corpus', 'navec.train.ctl.emb', 'navec.train.ctl.merge', 'navec.train.ctl.pack', 'navec.train.ctl.pq', 'navec.train.ctl.s3', 'navec.train.ctl.tokenize', 'navec.train.ctl.vocab', 'navec.train.glove', 'navec.train.log', 'navec.train.pq', 'navec.train.quantiles', 'navec.train.s3', 'navec.train.tokens', 'navec.vocab']
IMPORT_CHECK = r"(?<![\w.])(?:navec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NAVEC_HELP = [
    "# navec - مكتبة navec للغة APL",
]

_NAVEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _navec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NAVEC_CONSTS:
        return NAVEC_CONSTS[word]
    if word in NAVEC_FUNCS:
        return NAVEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NAVEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NAVEC_TOKEN.sub(_navec_replace, text)
