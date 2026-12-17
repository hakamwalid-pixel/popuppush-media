# تجربة Remotion — تقييم بس، مش للنشر (حكم ١٥ ديسمبر)
إعادة صنع ريل ٢١ ديسمبر «كم مرة ظهر عرضك؟» بنفس البريف والتوقيتات والنص والهوية بتاعة `production/montage/weekly_report.py` (نسخة 4510497)، بس بـReact/HTML بدل SVG.

التشغيل (من هالمجلد):
    npm install
    npx remotion render src/index.ts WeeklyReport out/silent.mp4 --browser-executable=<chromium> --concurrency=2
    # الصوت: نفس مؤثرات sfx_bed.py (2.95,4.40,6.90 / 3.90 / 5.15) وبعدين ffmpeg -c:v copy
الناتج: `reels/tests/remotion/PopupPush_weekly_report_remotion.mp4`

⛔ ما بينجدول ولا بيبدّل ميديا بميتريكول. ⛔ Remotion بدّه ترخيص شركة للاستعمال التجاري (UBitc أكبر من ٣ أشخاص) = قرار حكم.
النسخ المستعملة: remotion / @remotion/cli 4.0.300، react 18.3.1، كروميوم الجهاز (ما نزّل Chrome Headless Shell).
