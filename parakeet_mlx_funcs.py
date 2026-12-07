"""مولّد تلقائياً — مكتبة parakeet_mlx لـ APL.

مكتبة parakeet_mlx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parakeet_mlx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARAKEET_MLX_FUNCS = {
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_اتينتيون": "parakeet_mlx.attention.RelPositionMultiHeadAttention",
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_اتينتيون_ريل_شيفت": "parakeet_mlx.attention.RelPositionMultiHeadAttention.rel_shift",
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_لوكال_اتينتيون": "parakeet_mlx.attention.RelPositionMultiHeadLocalAttention",
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_لوكال_اتينتيون_ضرب_مصفوفات_بف": "parakeet_mlx.attention.RelPositionMultiHeadLocalAttention.matmul_pv",
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_لوكال_اتينتيون_ضرب_مصفوفات_قك": "parakeet_mlx.attention.RelPositionMultiHeadLocalAttention.matmul_qk",
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيونال_ينكودينج": "parakeet_mlx.attention.RelPositionalEncoding",
    "باراكيت_ملكس_اتينتيون_ريل_بوسيتيونال_ينكودينج_كالكولات_بي": "parakeet_mlx.attention.RelPositionalEncoding.calculate_pe",
    "باراكيت_ملكس_اتينتيون_لوكال_ريل_بوسيتيونال_ينكودينج": "parakeet_mlx.attention.LocalRelPositionalEncoding",
    "باراكيت_ملكس_اتينتيون_لوكال_ريل_بوسيتيونال_ينكودينج_كالكولات_بي": "parakeet_mlx.attention.LocalRelPositionalEncoding.calculate_pe",
    "باراكيت_ملكس_اتينتيون_مولتي_رأس_اتينتيون": "parakeet_mlx.attention.MultiHeadAttention",
    "باراكيت_ملكس_اليجنمينت_اليجنيد_توكين": "parakeet_mlx.alignment.AlignedToken",
    "باراكيت_ملكس_اليجنمينت_اليجنيد_سينتينك": "parakeet_mlx.alignment.AlignedSentence",
    "باراكيت_ملكس_اليجنمينت_اليجنيد_نتيجة": "parakeet_mlx.alignment.AlignedResult",
    "باراكيت_ملكس_اليجنمينت_توكينس_إلى_سينتينسيس": "parakeet_mlx.alignment.tokens_to_sentences",
    "باراكيت_ملكس_اليجنمينت_سينتينسيس_إلى_نتيجة": "parakeet_mlx.alignment.sentences_to_result",
    "باراكيت_ملكس_اليجنمينت_سينتينك_إعداد": "parakeet_mlx.alignment.SentenceConfig",
    "باراكيت_ملكس_اليجنمينت_ميرج_الأطول_كومون_سوبسيكوينك": "parakeet_mlx.alignment.merge_longest_common_subsequence",
    "باراكيت_ملكس_اليجنمينت_ميرج_الأطول_كونتيجواوس": "parakeet_mlx.alignment.merge_longest_contiguous",
    "باراكيت_ملكس_اوديو_بريبروسيس_ارجس": "parakeet_mlx.audio.PreprocessArgs",
    "باراكيت_ملكس_اوديو_جلب_لوجميل": "parakeet_mlx.audio.get_logmel",
    "باراكيت_ملكس_اوديو_حمّل_اوديو": "parakeet_mlx.audio.load_audio",
    "باراكيت_ملكس_اوديو_ستفت": "parakeet_mlx.audio.stft",
    "باراكيت_ملكس_اوديو_سلاني_ميل_فيلتيربانك": "parakeet_mlx.audio.slaney_mel_filterbank",
    "باراكيت_ملكس_باراكيت_CTC_ديكودينج_ارجس": "parakeet_mlx.parakeet.CTCDecodingArgs",
    "باراكيت_ملكس_باراكيت_RNNT_ديكودينج_ارجس": "parakeet_mlx.parakeet.RNNTDecodingArgs",
    "باراكيت_ملكس_باراكيت_TDT_ديكودينج_ارجس": "parakeet_mlx.parakeet.TDTDecodingArgs",
    "باراكيت_ملكس_باراكيت_أساس_باراكيت": "parakeet_mlx.parakeet.BaseParakeet",
    "باراكيت_ملكس_باراكيت_أساس_باراكيت_ترانسكريب": "parakeet_mlx.parakeet.BaseParakeet.transcribe",
    "باراكيت_ملكس_باراكيت_أساس_باراكيت_ترانسكريب_تدفق": "parakeet_mlx.parakeet.BaseParakeet.transcribe_stream",
    "باراكيت_ملكس_باراكيت_أساس_باراكيت_جينيرات": "parakeet_mlx.parakeet.BaseParakeet.generate",
    "باراكيت_ملكس_باراكيت_باراكيت_CTC": "parakeet_mlx.parakeet.ParakeetCTC",
    "باراكيت_ملكس_باراكيت_باراكيت_CTC_ارجس": "parakeet_mlx.parakeet.ParakeetCTCArgs",
    "باراكيت_ملكس_باراكيت_باراكيت_CTC_جينيرات": "parakeet_mlx.parakeet.ParakeetCTC.generate",
    "باراكيت_ملكس_باراكيت_باراكيت_CTC_ديكود": "parakeet_mlx.parakeet.ParakeetCTC.decode",
    "باراكيت_ملكس_باراكيت_باراكيت_RNNT": "parakeet_mlx.parakeet.ParakeetRNNT",
    "باراكيت_ملكس_باراكيت_باراكيت_RNNT_ارجس": "parakeet_mlx.parakeet.ParakeetRNNTArgs",
    "باراكيت_ملكس_باراكيت_باراكيت_RNNT_جينيرات": "parakeet_mlx.parakeet.ParakeetRNNT.generate",
    "باراكيت_ملكس_باراكيت_باراكيت_RNNT_ديكود": "parakeet_mlx.parakeet.ParakeetRNNT.decode",
    "باراكيت_ملكس_باراكيت_باراكيت_RNNT_ديكود_بيم": "parakeet_mlx.parakeet.ParakeetRNNT.decode_beam",
    "باراكيت_ملكس_باراكيت_باراكيت_RNNT_ديكود_جريدي": "parakeet_mlx.parakeet.ParakeetRNNT.decode_greedy",
    "باراكيت_ملكس_باراكيت_باراكيت_TDT": "parakeet_mlx.parakeet.ParakeetTDT",
    "باراكيت_ملكس_باراكيت_باراكيت_TDT_ارجس": "parakeet_mlx.parakeet.ParakeetTDTArgs",
    "باراكيت_ملكس_باراكيت_باراكيت_TDT_جينيرات": "parakeet_mlx.parakeet.ParakeetTDT.generate",
    "باراكيت_ملكس_باراكيت_باراكيت_TDT_ديكود": "parakeet_mlx.parakeet.ParakeetTDT.decode",
    "باراكيت_ملكس_باراكيت_باراكيت_TDT_ديكود_بيم": "parakeet_mlx.parakeet.ParakeetTDT.decode_beam",
    "باراكيت_ملكس_باراكيت_باراكيت_TDT_ديكود_جريدي": "parakeet_mlx.parakeet.ParakeetTDT.decode_greedy",
    "باراكيت_ملكس_باراكيت_باراكيت_تدتكتك": "parakeet_mlx.parakeet.ParakeetTDTCTC",
    "باراكيت_ملكس_باراكيت_باراكيت_تدتكتك_ارجس": "parakeet_mlx.parakeet.ParakeetTDTCTCArgs",
    "باراكيت_ملكس_باراكيت_بيم": "parakeet_mlx.parakeet.Beam",
    "باراكيت_ملكس_باراكيت_جريدي": "parakeet_mlx.parakeet.Greedy",
    "باراكيت_ملكس_باراكيت_ديكودينج_إعداد": "parakeet_mlx.parakeet.DecodingConfig",
    "باراكيت_ملكس_باراكيت_ستريمينج_باراكيت": "parakeet_mlx.parakeet.StreamingParakeet",
    "باراكيت_ملكس_باراكيت_ستريمينج_باراكيت_أضف_اوديو": "parakeet_mlx.parakeet.StreamingParakeet.add_audio",
    "باراكيت_ملكس_بوست_أول_وبيركاس": "parakeet_mlx.boost.first_uppercase",
    "باراكيت_ملكس_بوست_ادفانك": "parakeet_mlx.boost.advance",
    "باراكيت_ملكس_بوست_بريبيند": "parakeet_mlx.boost.prebind",
    "باراكيت_ملكس_بوست_بريفيلتير": "parakeet_mlx.boost.prefilter",
    "باراكيت_ملكس_بوست_بريماب": "parakeet_mlx.boost.premap",
    "باراكيت_ملكس_بوست_سكال": "parakeet_mlx.boost.scale",
    "باراكيت_ملكس_بوست_سيتل": "parakeet_mlx.boost.settle",
    "باراكيت_ملكس_بوست_كلمات": "parakeet_mlx.boost.words",
    "باراكيت_ملكس_بوست_كومبين": "parakeet_mlx.boost.combine",
    "باراكيت_ملكس_بوست_ليفت": "parakeet_mlx.boost.lift",
    "باراكيت_ملكس_بوست_ماتشين": "parakeet_mlx.boost.Machine",
    "باراكيت_ملكس_بوست_ماتشين_بوتينتيال": "parakeet_mlx.boost.Machine.potential",
    "باراكيت_ملكس_بوست_ماتشين_عند_نهاية": "parakeet_mlx.boost.Machine.at_end",
    "باراكيت_ملكس_توكينيزير_ديكود": "parakeet_mlx.tokenizer.decode",
    "باراكيت_ملكس_ذاكرة_مؤقتة_روتاتينج_كونفورمير_ذاكرة_مؤقتة": "parakeet_mlx.cache.RotatingConformerCache",
    "باراكيت_ملكس_ذاكرة_مؤقتة_روتاتينج_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كف": "parakeet_mlx.cache.RotatingConformerCache.update_and_fetch_kv",
    "باراكيت_ملكس_ذاكرة_مؤقتة_روتاتينج_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كونف": "parakeet_mlx.cache.RotatingConformerCache.update_and_fetch_conv",
    "باراكيت_ملكس_ذاكرة_مؤقتة_كونفورمير_ذاكرة_مؤقتة": "parakeet_mlx.cache.ConformerCache",
    "باراكيت_ملكس_ذاكرة_مؤقتة_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كف": "parakeet_mlx.cache.ConformerCache.update_and_fetch_kv",
    "باراكيت_ملكس_ذاكرة_مؤقتة_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كونف": "parakeet_mlx.cache.ConformerCache.update_and_fetch_conv",
    "باراكيت_ملكس_رنت_LSTM": "parakeet_mlx.rnnt.LSTM",
    "باراكيت_ملكس_رنت_بريديكت_ارجس": "parakeet_mlx.rnnt.PredictArgs",
    "باراكيت_ملكس_رنت_بريديكت_نيتورك": "parakeet_mlx.rnnt.PredictNetwork",
    "باراكيت_ملكس_رنت_بريديكت_نيتورك_ارجس": "parakeet_mlx.rnnt.PredictNetworkArgs",
    "باراكيت_ملكس_رنت_جوينت_ارجس": "parakeet_mlx.rnnt.JointArgs",
    "باراكيت_ملكس_رنت_جوينت_نيتورك": "parakeet_mlx.rnnt.JointNetwork",
    "باراكيت_ملكس_رنت_جوينت_نيتورك_ارجس": "parakeet_mlx.rnnt.JointNetworkArgs",
    "باراكيت_ملكس_كتك_اوكس_CTC_ارجس": "parakeet_mlx.ctc.AuxCTCArgs",
    "باراكيت_ملكس_كتك_كونف_ASR_ديكودير": "parakeet_mlx.ctc.ConvASRDecoder",
    "باراكيت_ملكس_كتك_كونف_ASR_ديكودير_ارجس": "parakeet_mlx.ctc.ConvASRDecoderArgs",
    "باراكيت_ملكس_كلي_أسقط_كونترول_توكينس": "parakeet_mlx.cli.drop_control_tokens",
    "باراكيت_ملكس_كلي_إلى_تكست": "parakeet_mlx.cli.to_txt",
    "باراكيت_ملكس_كلي_إلى_جسون": "parakeet_mlx.cli.to_json",
    "باراكيت_ملكس_كلي_إلى_سرت": "parakeet_mlx.cli.to_srt",
    "باراكيت_ملكس_كلي_إلى_فت": "parakeet_mlx.cli.to_vtt",
    "باراكيت_ملكس_كلي_ترانسكريب": "parakeet_mlx.cli.transcribe",
    "باراكيت_ملكس_كلي_شو_فيرسيون": "parakeet_mlx.cli.show_version",
    "باراكيت_ملكس_كلي_فورمات_تيميستامب": "parakeet_mlx.cli.format_timestamp",
    "باراكيت_ملكس_كونفورمير_دو_ستريدينج_سوبسامبلينج": "parakeet_mlx.conformer.DwStridingSubsampling",
    "باراكيت_ملكس_كونفورمير_دو_ستريدينج_سوبسامبلينج_كونف_فوروارد": "parakeet_mlx.conformer.DwStridingSubsampling.conv_forward",
    "باراكيت_ملكس_كونفورمير_دو_ستريدينج_سوبسامبلينج_كونف_قسّم_حسب_باتش": "parakeet_mlx.conformer.DwStridingSubsampling.conv_split_by_batch",
    "باراكيت_ملكس_كونفورمير_فيد_فوروارد": "parakeet_mlx.conformer.FeedForward",
    "باراكيت_ملكس_كونفورمير_كونفورمير": "parakeet_mlx.conformer.Conformer",
    "باراكيت_ملكس_كونفورمير_كونفورمير_ارجس": "parakeet_mlx.conformer.ConformerArgs",
    "باراكيت_ملكس_كونفورمير_كونفورمير_بلوك": "parakeet_mlx.conformer.ConformerBlock",
    "باراكيت_ملكس_كونفورمير_كونفورمير_بلوك_ضبط_اتينتيون_موديل": "parakeet_mlx.conformer.ConformerBlock.set_attention_model",
    "باراكيت_ملكس_كونفورمير_كونفورمير_ضبط_اتينتيون_موديل": "parakeet_mlx.conformer.Conformer.set_attention_model",
    "باراكيت_ملكس_كونفورمير_كونفولوتيون": "parakeet_mlx.conformer.Convolution",
    "باراكيت_ملكس_وتيلس_فروم_إعداد": "parakeet_mlx.utils.from_config",
    "باراكيت_ملكس_وتيلس_فروم_بريترينيد": "parakeet_mlx.utils.from_pretrained",
}

PARAKEET_MLX_CONSTS = {
}

IMPORT_MODULES = ['parakeet_mlx', 'parakeet_mlx.alignment', 'parakeet_mlx.attention', 'parakeet_mlx.audio', 'parakeet_mlx.boost', 'parakeet_mlx.cache', 'parakeet_mlx.cli', 'parakeet_mlx.conformer', 'parakeet_mlx.ctc', 'parakeet_mlx.parakeet', 'parakeet_mlx.rnnt', 'parakeet_mlx.tokenizer', 'parakeet_mlx.utils']
IMPORT_CHECK = r"(?<![\w.])(?:parakeet_mlx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARAKEET_MLX_HELP = [
    "# parakeet_mlx - مكتبة parakeet_mlx للغة APL",
]

_PARAKEET_MLX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parakeet_mlx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARAKEET_MLX_CONSTS:
        return PARAKEET_MLX_CONSTS[word]
    if word in PARAKEET_MLX_FUNCS:
        return PARAKEET_MLX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARAKEET_MLX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARAKEET_MLX_TOKEN.sub(_parakeet_mlx_replace, text)
