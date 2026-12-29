Last updated: 2026-12-07

# مكتبة parakeet_mlx للغة APL

مكتبة parakeet_mlx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `parakeet_mlx`.

## التثبيت

```
عمار مكتبة تحميل parakeet_mlx
```

أو من داخل مشروعك:

```apl
استورد parakeet_mlx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `parakeet_mlx`، فلازم تكون متسطبة:

```
pip install parakeet-mlx
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 103، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_اتينتيون` | `parakeet_mlx.attention.RelPositionMultiHeadAttention` | دالة |
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_اتينتيون_ريل_شيفت` | `parakeet_mlx.attention.RelPositionMultiHeadAttention.rel_shift` | دالة |
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_لوكال_اتينتيون` | `parakeet_mlx.attention.RelPositionMultiHeadLocalAttention` | دالة |
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_لوكال_اتينتيون_ضرب_مصفوفات_بف` | `parakeet_mlx.attention.RelPositionMultiHeadLocalAttention.matmul_pv` | دالة |
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيون_مولتي_رأس_لوكال_اتينتيون_ضرب_مصفوفات_قك` | `parakeet_mlx.attention.RelPositionMultiHeadLocalAttention.matmul_qk` | دالة |
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيونال_ينكودينج` | `parakeet_mlx.attention.RelPositionalEncoding` | دالة |
| `باراكيت_ملكس_اتينتيون_ريل_بوسيتيونال_ينكودينج_كالكولات_بي` | `parakeet_mlx.attention.RelPositionalEncoding.calculate_pe` | دالة |
| `باراكيت_ملكس_اتينتيون_لوكال_ريل_بوسيتيونال_ينكودينج` | `parakeet_mlx.attention.LocalRelPositionalEncoding` | دالة |
| `باراكيت_ملكس_اتينتيون_لوكال_ريل_بوسيتيونال_ينكودينج_كالكولات_بي` | `parakeet_mlx.attention.LocalRelPositionalEncoding.calculate_pe` | دالة |
| `باراكيت_ملكس_اتينتيون_مولتي_رأس_اتينتيون` | `parakeet_mlx.attention.MultiHeadAttention` | دالة |
| `باراكيت_ملكس_اليجنمينت_اليجنيد_توكين` | `parakeet_mlx.alignment.AlignedToken` | دالة |
| `باراكيت_ملكس_اليجنمينت_اليجنيد_سينتينك` | `parakeet_mlx.alignment.AlignedSentence` | دالة |
| `باراكيت_ملكس_اليجنمينت_اليجنيد_نتيجة` | `parakeet_mlx.alignment.AlignedResult` | دالة |
| `باراكيت_ملكس_اليجنمينت_توكينس_إلى_سينتينسيس` | `parakeet_mlx.alignment.tokens_to_sentences` | دالة |
| `باراكيت_ملكس_اليجنمينت_سينتينسيس_إلى_نتيجة` | `parakeet_mlx.alignment.sentences_to_result` | دالة |
| `باراكيت_ملكس_اليجنمينت_سينتينك_إعداد` | `parakeet_mlx.alignment.SentenceConfig` | دالة |
| `باراكيت_ملكس_اليجنمينت_ميرج_الأطول_كومون_سوبسيكوينك` | `parakeet_mlx.alignment.merge_longest_common_subsequence` | دالة |
| `باراكيت_ملكس_اليجنمينت_ميرج_الأطول_كونتيجواوس` | `parakeet_mlx.alignment.merge_longest_contiguous` | دالة |
| `باراكيت_ملكس_اوديو_بريبروسيس_ارجس` | `parakeet_mlx.audio.PreprocessArgs` | دالة |
| `باراكيت_ملكس_اوديو_جلب_لوجميل` | `parakeet_mlx.audio.get_logmel` | دالة |
| `باراكيت_ملكس_اوديو_حمّل_اوديو` | `parakeet_mlx.audio.load_audio` | دالة |
| `باراكيت_ملكس_اوديو_ستفت` | `parakeet_mlx.audio.stft` | دالة |
| `باراكيت_ملكس_اوديو_سلاني_ميل_فيلتيربانك` | `parakeet_mlx.audio.slaney_mel_filterbank` | دالة |
| `باراكيت_ملكس_باراكيت_CTC_ديكودينج_ارجس` | `parakeet_mlx.parakeet.CTCDecodingArgs` | دالة |
| `باراكيت_ملكس_باراكيت_RNNT_ديكودينج_ارجس` | `parakeet_mlx.parakeet.RNNTDecodingArgs` | دالة |
| `باراكيت_ملكس_باراكيت_TDT_ديكودينج_ارجس` | `parakeet_mlx.parakeet.TDTDecodingArgs` | دالة |
| `باراكيت_ملكس_باراكيت_أساس_باراكيت` | `parakeet_mlx.parakeet.BaseParakeet` | دالة |
| `باراكيت_ملكس_باراكيت_أساس_باراكيت_ترانسكريب` | `parakeet_mlx.parakeet.BaseParakeet.transcribe` | دالة |
| `باراكيت_ملكس_باراكيت_أساس_باراكيت_ترانسكريب_تدفق` | `parakeet_mlx.parakeet.BaseParakeet.transcribe_stream` | دالة |
| `باراكيت_ملكس_باراكيت_أساس_باراكيت_جينيرات` | `parakeet_mlx.parakeet.BaseParakeet.generate` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_CTC` | `parakeet_mlx.parakeet.ParakeetCTC` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_CTC_ارجس` | `parakeet_mlx.parakeet.ParakeetCTCArgs` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_CTC_جينيرات` | `parakeet_mlx.parakeet.ParakeetCTC.generate` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_CTC_ديكود` | `parakeet_mlx.parakeet.ParakeetCTC.decode` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_RNNT` | `parakeet_mlx.parakeet.ParakeetRNNT` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_RNNT_ارجس` | `parakeet_mlx.parakeet.ParakeetRNNTArgs` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_RNNT_جينيرات` | `parakeet_mlx.parakeet.ParakeetRNNT.generate` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_RNNT_ديكود` | `parakeet_mlx.parakeet.ParakeetRNNT.decode` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_RNNT_ديكود_بيم` | `parakeet_mlx.parakeet.ParakeetRNNT.decode_beam` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_RNNT_ديكود_جريدي` | `parakeet_mlx.parakeet.ParakeetRNNT.decode_greedy` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_TDT` | `parakeet_mlx.parakeet.ParakeetTDT` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_TDT_ارجس` | `parakeet_mlx.parakeet.ParakeetTDTArgs` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_TDT_جينيرات` | `parakeet_mlx.parakeet.ParakeetTDT.generate` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_TDT_ديكود` | `parakeet_mlx.parakeet.ParakeetTDT.decode` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_TDT_ديكود_بيم` | `parakeet_mlx.parakeet.ParakeetTDT.decode_beam` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_TDT_ديكود_جريدي` | `parakeet_mlx.parakeet.ParakeetTDT.decode_greedy` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_تدتكتك` | `parakeet_mlx.parakeet.ParakeetTDTCTC` | دالة |
| `باراكيت_ملكس_باراكيت_باراكيت_تدتكتك_ارجس` | `parakeet_mlx.parakeet.ParakeetTDTCTCArgs` | دالة |
| `باراكيت_ملكس_باراكيت_بيم` | `parakeet_mlx.parakeet.Beam` | دالة |
| `باراكيت_ملكس_باراكيت_جريدي` | `parakeet_mlx.parakeet.Greedy` | دالة |
| `باراكيت_ملكس_باراكيت_ديكودينج_إعداد` | `parakeet_mlx.parakeet.DecodingConfig` | دالة |
| `باراكيت_ملكس_باراكيت_ستريمينج_باراكيت` | `parakeet_mlx.parakeet.StreamingParakeet` | دالة |
| `باراكيت_ملكس_باراكيت_ستريمينج_باراكيت_أضف_اوديو` | `parakeet_mlx.parakeet.StreamingParakeet.add_audio` | دالة |
| `باراكيت_ملكس_بوست_أول_وبيركاس` | `parakeet_mlx.boost.first_uppercase` | دالة |
| `باراكيت_ملكس_بوست_ادفانك` | `parakeet_mlx.boost.advance` | دالة |
| `باراكيت_ملكس_بوست_بريبيند` | `parakeet_mlx.boost.prebind` | دالة |
| `باراكيت_ملكس_بوست_بريفيلتير` | `parakeet_mlx.boost.prefilter` | دالة |
| `باراكيت_ملكس_بوست_بريماب` | `parakeet_mlx.boost.premap` | دالة |
| `باراكيت_ملكس_بوست_سكال` | `parakeet_mlx.boost.scale` | دالة |
| `باراكيت_ملكس_بوست_سيتل` | `parakeet_mlx.boost.settle` | دالة |
| `باراكيت_ملكس_بوست_كلمات` | `parakeet_mlx.boost.words` | دالة |
| `باراكيت_ملكس_بوست_كومبين` | `parakeet_mlx.boost.combine` | دالة |
| `باراكيت_ملكس_بوست_ليفت` | `parakeet_mlx.boost.lift` | دالة |
| `باراكيت_ملكس_بوست_ماتشين` | `parakeet_mlx.boost.Machine` | دالة |
| `باراكيت_ملكس_بوست_ماتشين_بوتينتيال` | `parakeet_mlx.boost.Machine.potential` | دالة |
| `باراكيت_ملكس_بوست_ماتشين_عند_نهاية` | `parakeet_mlx.boost.Machine.at_end` | دالة |
| `باراكيت_ملكس_توكينيزير_ديكود` | `parakeet_mlx.tokenizer.decode` | دالة |
| `باراكيت_ملكس_ذاكرة_مؤقتة_روتاتينج_كونفورمير_ذاكرة_مؤقتة` | `parakeet_mlx.cache.RotatingConformerCache` | دالة |
| `باراكيت_ملكس_ذاكرة_مؤقتة_روتاتينج_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كف` | `parakeet_mlx.cache.RotatingConformerCache.update_and_fetch_kv` | دالة |
| `باراكيت_ملكس_ذاكرة_مؤقتة_روتاتينج_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كونف` | `parakeet_mlx.cache.RotatingConformerCache.update_and_fetch_conv` | دالة |
| `باراكيت_ملكس_ذاكرة_مؤقتة_كونفورمير_ذاكرة_مؤقتة` | `parakeet_mlx.cache.ConformerCache` | دالة |
| `باراكيت_ملكس_ذاكرة_مؤقتة_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كف` | `parakeet_mlx.cache.ConformerCache.update_and_fetch_kv` | دالة |
| `باراكيت_ملكس_ذاكرة_مؤقتة_كونفورمير_ذاكرة_مؤقتة_حدّث_اند_فيتش_كونف` | `parakeet_mlx.cache.ConformerCache.update_and_fetch_conv` | دالة |
| `باراكيت_ملكس_رنت_LSTM` | `parakeet_mlx.rnnt.LSTM` | دالة |
| `باراكيت_ملكس_رنت_بريديكت_ارجس` | `parakeet_mlx.rnnt.PredictArgs` | دالة |
| `باراكيت_ملكس_رنت_بريديكت_نيتورك` | `parakeet_mlx.rnnt.PredictNetwork` | دالة |
| `باراكيت_ملكس_رنت_بريديكت_نيتورك_ارجس` | `parakeet_mlx.rnnt.PredictNetworkArgs` | دالة |
| `باراكيت_ملكس_رنت_جوينت_ارجس` | `parakeet_mlx.rnnt.JointArgs` | دالة |
| `باراكيت_ملكس_رنت_جوينت_نيتورك` | `parakeet_mlx.rnnt.JointNetwork` | دالة |
| `باراكيت_ملكس_رنت_جوينت_نيتورك_ارجس` | `parakeet_mlx.rnnt.JointNetworkArgs` | دالة |
| `باراكيت_ملكس_كتك_اوكس_CTC_ارجس` | `parakeet_mlx.ctc.AuxCTCArgs` | دالة |
| `باراكيت_ملكس_كتك_كونف_ASR_ديكودير` | `parakeet_mlx.ctc.ConvASRDecoder` | دالة |
| `باراكيت_ملكس_كتك_كونف_ASR_ديكودير_ارجس` | `parakeet_mlx.ctc.ConvASRDecoderArgs` | دالة |
| `باراكيت_ملكس_كلي_أسقط_كونترول_توكينس` | `parakeet_mlx.cli.drop_control_tokens` | دالة |
| `باراكيت_ملكس_كلي_إلى_تكست` | `parakeet_mlx.cli.to_txt` | دالة |
| `باراكيت_ملكس_كلي_إلى_جسون` | `parakeet_mlx.cli.to_json` | دالة |
| `باراكيت_ملكس_كلي_إلى_سرت` | `parakeet_mlx.cli.to_srt` | دالة |
| `باراكيت_ملكس_كلي_إلى_فت` | `parakeet_mlx.cli.to_vtt` | دالة |
| `باراكيت_ملكس_كلي_ترانسكريب` | `parakeet_mlx.cli.transcribe` | دالة |
| `باراكيت_ملكس_كلي_شو_فيرسيون` | `parakeet_mlx.cli.show_version` | دالة |
| `باراكيت_ملكس_كلي_فورمات_تيميستامب` | `parakeet_mlx.cli.format_timestamp` | دالة |
| `باراكيت_ملكس_كونفورمير_دو_ستريدينج_سوبسامبلينج` | `parakeet_mlx.conformer.DwStridingSubsampling` | دالة |
| `باراكيت_ملكس_كونفورمير_دو_ستريدينج_سوبسامبلينج_كونف_فوروارد` | `parakeet_mlx.conformer.DwStridingSubsampling.conv_forward` | دالة |
| `باراكيت_ملكس_كونفورمير_دو_ستريدينج_سوبسامبلينج_كونف_قسّم_حسب_باتش` | `parakeet_mlx.conformer.DwStridingSubsampling.conv_split_by_batch` | دالة |
| `باراكيت_ملكس_كونفورمير_فيد_فوروارد` | `parakeet_mlx.conformer.FeedForward` | دالة |
| `باراكيت_ملكس_كونفورمير_كونفورمير` | `parakeet_mlx.conformer.Conformer` | دالة |
| `باراكيت_ملكس_كونفورمير_كونفورمير_ارجس` | `parakeet_mlx.conformer.ConformerArgs` | دالة |
| `باراكيت_ملكس_كونفورمير_كونفورمير_بلوك` | `parakeet_mlx.conformer.ConformerBlock` | دالة |
| `باراكيت_ملكس_كونفورمير_كونفورمير_بلوك_ضبط_اتينتيون_موديل` | `parakeet_mlx.conformer.ConformerBlock.set_attention_model` | دالة |
| `باراكيت_ملكس_كونفورمير_كونفورمير_ضبط_اتينتيون_موديل` | `parakeet_mlx.conformer.Conformer.set_attention_model` | دالة |
| `باراكيت_ملكس_كونفورمير_كونفولوتيون` | `parakeet_mlx.conformer.Convolution` | دالة |
| `باراكيت_ملكس_وتيلس_فروم_إعداد` | `parakeet_mlx.utils.from_config` | دالة |
| `باراكيت_ملكس_وتيلس_فروم_بريترينيد` | `parakeet_mlx.utils.from_pretrained` | دالة |
