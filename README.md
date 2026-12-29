Last updated: 2026-12-02

# مكتبة shapefile للغة APL

ملفات shapefile. كلمات عربية للغة APL تلف حزمة Python الحقيقية `shapefile`.

## التثبيت

```
عمار مكتبة تحميل shapefile
```

أو من داخل مشروعك:

```apl
استورد shapefile
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `shapefile`، فلازم تكون متسطبة:

```
pip install pyshp
```

## الكلمات اللي بتضيفها

**182 عنصراً عربياً** (الدوال: 151، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شيب_فايل_B_بوكس` | `shapefile.BBox` | دالة |
| `شيب_فايل_M_بوكس` | `shapefile.MBox` | دالة |
| `شيب_فايل_M_بوكس_يكسباند` | `shapefile.MBox.expand` | دالة |
| `شيب_فايل_Z_بوكس` | `shapefile.ZBox` | دالة |
| `شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق` | `shapefile.ReadWriteSeekableBinStream` | دالة |
| `شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_ابحث` | `shapefile.ReadWriteSeekableBinStream.seek` | دالة |
| `شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_اقرأ` | `shapefile.ReadWriteSeekableBinStream.read` | دالة |
| `شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_اكتب` | `shapefile.ReadWriteSeekableBinStream.write` | دالة |
| `شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_تيل` | `shapefile.ReadWriteSeekableBinStream.tell` | دالة |
| `شيب_فايل_اقرأ_سيكابل_بين_تدفق` | `shapefile.ReadSeekableBinStream` | دالة |
| `شيب_فايل_اقرأ_سيكابل_بين_تدفق_ابحث` | `shapefile.ReadSeekableBinStream.seek` | دالة |
| `شيب_فايل_اقرأ_سيكابل_بين_تدفق_اقرأ` | `shapefile.ReadSeekableBinStream.read` | دالة |
| `شيب_فايل_اقرأ_سيكابل_بين_تدفق_تيل` | `shapefile.ReadSeekableBinStream.tell` | دالة |
| `شيب_فايل_اكتب_سيكابل_بين_تدفق` | `shapefile.WriteSeekableBinStream` | دالة |
| `شيب_فايل_اكتب_سيكابل_بين_تدفق_ابحث` | `shapefile.WriteSeekableBinStream.seek` | دالة |
| `شيب_فايل_اكتب_سيكابل_بين_تدفق_اكتب` | `shapefile.WriteSeekableBinStream.write` | دالة |
| `شيب_فايل_اكتب_سيكابل_بين_تدفق_تيل` | `shapefile.WriteSeekableBinStream.tell` | دالة |
| `شيب_فايل_بوسيبل_بيانات_لوس` | `shapefile.PossibleDataLoss` | دالة |
| `شيب_فايل_بوسيبلي_كوروبت_ملف_هيدير` | `shapefile.PossiblyCorruptFileHeader` | دالة |
| `شيب_فايل_بوكس_وفيرلاب` | `shapefile.bbox_overlap` | دالة |
| `شيب_فايل_بوكس_يحتوي` | `shapefile.bbox_contains` | دالة |
| `شيب_فايل_بوليجون` | `shapefile.Polygon` | دالة |
| `شيب_فايل_بوليجون_M` | `shapefile.PolygonM` | دالة |
| `شيب_فايل_بوليجون_Z` | `shapefile.PolygonZ` | دالة |
| `شيب_فايل_بوليلين` | `shapefile.Polyline` | دالة |
| `شيب_فايل_بوليلين_M` | `shapefile.PolylineM` | دالة |
| `شيب_فايل_بوليلين_Z` | `shapefile.PolylineZ` | دالة |
| `شيب_فايل_بوينت` | `shapefile.Point` | دالة |
| `شيب_فايل_بوينت_M` | `shapefile.PointM` | دالة |
| `شيب_فايل_بوينت_Z` | `shapefile.PointZ` | دالة |
| `شيب_فايل_بوينت_اكتب_إلى_بيت_تدفق` | `shapefile.Point.write_to_byte_stream` | دالة |
| `شيب_فايل_بوينت_فروم_بيت_تدفق` | `shapefile.Point.from_byte_stream` | دالة |
| `شيب_فايل_جيو_JSON_بوليجون` | `shapefile.GeoJSONPolygon` | دالة |
| `شيب_فايل_جيو_JSON_بوينت` | `shapefile.GeoJSONPoint` | دالة |
| `شيب_فايل_جيو_JSON_جيوميتري_كوليكتيون` | `shapefile.GeoJSONGeometryCollection` | دالة |
| `شيب_فايل_جيو_JSON_خطأ` | `shapefile.GeoJSON_Error` | دالة |
| `شيب_فايل_جيو_JSON_سطر_نص` | `shapefile.GeoJSONLineString` | دالة |
| `شيب_فايل_جيو_JSON_فيتور` | `shapefile.GeoJSONFeature` | دالة |
| `شيب_فايل_جيو_JSON_فيتور_كوليكتيون` | `shapefile.GeoJSONFeatureCollection` | دالة |
| `شيب_فايل_جيو_JSON_فيتور_كوليكتيون_ويث_B_بوكس` | `shapefile.GeoJSONFeatureCollectionWithBBox` | دالة |
| `شيب_فايل_جيو_JSON_مولتي_بوليجون` | `shapefile.GeoJSONMultiPolygon` | دالة |
| `شيب_فايل_جيو_JSON_مولتي_بوينت` | `shapefile.GeoJSONMultiPoint` | دالة |
| `شيب_فايل_جيو_JSON_مولتي_سطر_نص` | `shapefile.GeoJSONMultiLineString` | دالة |
| `شيب_فايل_دبف_ريدير` | `shapefile.DbfReader` | دالة |
| `شيب_فايل_دبف_ريدير_ابحث_إلى_ريك` | `shapefile.DbfReader.seek_to_rec` | دالة |
| `شيب_فايل_دبف_ريدير_تكرار_ريكوردس` | `shapefile.DbfReader.iterRecords` | دالة |
| `شيب_فايل_دبف_ريدير_جد_ديليتيون_فلاجيد_ريكوردس` | `shapefile.DbfReader.find_deletion_flagged_records` | دالة |
| `شيب_فايل_دبف_ريدير_ريكورد` | `shapefile.DbfReader.record` | دالة |
| `شيب_فايل_دبف_ريدير_ريكوردس` | `shapefile.DbfReader.records` | دالة |
| `شيب_فايل_دبف_ملف_استثناء` | `shapefile.dbfFileException` | دالة |
| `شيب_فايل_دبف_نص_بيانات_لوس` | `shapefile.DbfStringDataLoss` | دالة |
| `شيب_فايل_دبف_وريتير` | `shapefile.DbfWriter` | دالة |
| `شيب_فايل_دبف_وريتير_أغلق` | `shapefile.DbfWriter.close` | دالة |
| `شيب_فايل_دبف_وريتير_ريكورد` | `shapefile.DbfWriter.record` | دالة |
| `شيب_فايل_دبف_وريتير_فيلد` | `shapefile.DbfWriter.field` | دالة |
| `شيب_فايل_ديكودير` | `shapefile.Decoder` | دالة |
| `شيب_فايل_ريبلاك_لاشيء_ويث_نوداتا` | `shapefile.replace_None_with_NODATA` | دالة |
| `شيب_فايل_ريدابل_بين_تدفق` | `shapefile.ReadableBinStream` | دالة |
| `شيب_فايل_ريدابل_بين_تدفق_اقرأ` | `shapefile.ReadableBinStream.read` | دالة |
| `شيب_فايل_ريدير` | `shapefile.Reader` | دالة |
| `شيب_فايل_ريدير_تكرار_ريكوردس` | `shapefile.Reader.iterRecords` | دالة |
| `شيب_فايل_ريدير_تكرار_شاب_ريكوردس` | `shapefile.Reader.iterShapeRecords` | دالة |
| `شيب_فايل_ريدير_تكرار_شابيس` | `shapefile.Reader.iterShapes` | دالة |
| `شيب_فايل_ريدير_حمّل` | `shapefile.Reader.load` | دالة |
| `شيب_فايل_ريدير_حمّل_دبف` | `shapefile.Reader.load_dbf` | دالة |
| `شيب_فايل_ريدير_حمّل_شب` | `shapefile.Reader.load_shp` | دالة |
| `شيب_فايل_ريدير_حمّل_شكس` | `shapefile.Reader.load_shx` | دالة |
| `شيب_فايل_ريدير_ريكورد` | `shapefile.Reader.record` | دالة |
| `شيب_فايل_ريدير_ريكوردس` | `shapefile.Reader.records` | دالة |
| `شيب_فايل_ريدير_شاب` | `shapefile.Reader.shape` | دالة |
| `شيب_فايل_ريدير_شاب_ريكورد` | `shapefile.Reader.shapeRecord` | دالة |
| `شيب_فايل_ريدير_شاب_ريكوردس` | `shapefile.Reader.shapeRecords` | دالة |
| `شيب_فايل_ريدير_شابيس` | `shapefile.Reader.shapes` | دالة |
| `شيب_فايل_رينج_بوكس` | `shapefile.ring_bbox` | دالة |
| `شيب_فايل_رينج_سامبلينج_خطأ` | `shapefile.RingSamplingError` | دالة |
| `شيب_فايل_رينج_عينة` | `shapefile.ring_sample` | دالة |
| `شيب_فايل_رينج_يحتوي_بوينت` | `shapefile.ring_contains_point` | دالة |
| `شيب_فايل_رينج_يحتوي_رينج` | `shapefile.ring_contains_ring` | دالة |
| `شيب_فايل_ريويند` | `shapefile.rewind` | دالة |
| `شيب_فايل_سيجنيد_اري` | `shapefile.signed_area` | دالة |
| `شيب_فايل_شاب` | `shapefile.Shape` | دالة |
| `شيب_فايل_شاب_ريكورد` | `shapefile.ShapeRecord` | دالة |
| `شيب_فايل_شاب_ريكوردس` | `shapefile.ShapeRecords` | دالة |
| `شيب_فايل_شاب_هيدير_معلومات` | `shapefile.ShapeHeaderInfo` | دالة |
| `شيب_فايل_شابيس` | `shapefile.Shapes` | دالة |
| `شيب_فايل_شابيفيل_استثناء` | `shapefile.ShapefileException` | دالة |
| `شيب_فايل_شب_ريدير` | `shapefile.ShpReader` | دالة |
| `شيب_فايل_شب_ريدير_تكرار_شابيس` | `shapefile.ShpReader.iterShapes` | دالة |
| `شيب_فايل_شب_ريدير_ذاكرة_مؤقتة_كل_هيديرس` | `shapefile.ShpReader.cache_all_headers` | دالة |
| `شيب_فايل_شب_ريدير_شاب` | `shapefile.ShpReader.shape` | دالة |
| `شيب_فايل_شب_ريدير_شاب_هيدير` | `shapefile.ShpReader.shape_header` | دالة |
| `شيب_فايل_شب_ريدير_شابيس` | `shapefile.ShpReader.shapes` | دالة |
| `شيب_فايل_شب_ريدير_هيديرس_جين` | `shapefile.ShpReader.headers_gen` | دالة |
| `شيب_فايل_شب_ريدير_وفسيتس` | `shapefile.ShpReader.offsets` | دالة |
| `شيب_فايل_شب_وريتير` | `shapefile.ShpWriter` | دالة |
| `شيب_فايل_شب_وريتير_شاب` | `shapefile.ShpWriter.shape` | دالة |
| `شيب_فايل_شكس_ريدير` | `shapefile.ShxReader` | دالة |
| `شيب_فايل_شكس_ريدير_شاب_لينجثس_B` | `shapefile.ShxReader.shape_lengths_B` | دالة |
| `شيب_فايل_شكس_ريدير_وفسيتس` | `shapefile.ShxReader.offsets` | دالة |
| `شيب_فايل_شكس_وريتير` | `shapefile.ShxWriter` | دالة |
| `شيب_فايل_فيلد` | `shapefile.Field` | دالة |
| `شيب_فايل_فيلد_تريم_اسم_ونتيل_ينكودابل` | `shapefile.Field.trim_name_until_encodable` | دالة |
| `شيب_فايل_فيلد_جلب_ستروكت` | `shapefile.Field.get_struct` | دالة |
| `شيب_فايل_فيلد_ديكود_اسم` | `shapefile.Field.decode_name` | دالة |
| `شيب_فايل_فيلد_فروم_بيت_تدفق` | `shapefile.Field.from_byte_stream` | دالة |
| `شيب_فايل_فيلد_فروم_ونتشيكيد` | `shapefile.Field.from_unchecked` | دالة |
| `شيب_فايل_فيلد_نوع` | `shapefile.FieldType` | دالة |
| `شيب_فايل_فيلد_ينكود_فيلد_ديسكريبتور` | `shapefile.Field.encode_field_descriptor` | دالة |
| `شيب_فايل_كان_هاف_بوكس_نو_أسطر_كوارجس` | `shapefile.CanHaveBboxNoLinesKwargs` | دالة |
| `شيب_فايل_كسول_ديليتيون` | `shapefile.LazyDeletion` | دالة |
| `شيب_فايل_كوروبت_دبف_ريكورد` | `shapefile.CorruptDbfRecord` | دالة |
| `شيب_فايل_كوروبت_شب_ريكورد` | `shapefile.CorruptShpRecord` | دالة |
| `شيب_فايل_كوروبت_شب_شاب_ريكورد` | `shapefile.CorruptShpShapeRecord` | دالة |
| `شيب_فايل_كوروبت_شكس_ريكورد` | `shapefile.CorruptShxRecord` | دالة |
| `شيب_فايل_كوروبت_شكس_شاب_ريكورد` | `shapefile.CorruptShxShapeRecord` | دالة |
| `شيب_فايل_مولتي_باتش` | `shapefile.MultiPatch` | دالة |
| `شيب_فايل_مولتي_بوينت` | `shapefile.MultiPoint` | دالة |
| `شيب_فايل_مولتي_بوينت_M` | `shapefile.MultiPointM` | دالة |
| `شيب_فايل_مولتي_بوينت_Z` | `shapefile.MultiPointZ` | دالة |
| `شيب_فايل_نول_شاب` | `shapefile.NullShape` | دالة |
| `شيب_فايل_نول_شاب_اكتب_إلى_بيت_تدفق` | `shapefile.NullShape.write_to_byte_stream` | دالة |
| `شيب_فايل_نول_شاب_فروم_بيت_تدفق` | `shapefile.NullShape.from_byte_stream` | دالة |
| `شيب_فايل_ورجانيز_بوليجون_رينجس` | `shapefile.organize_polygon_rings` | دالة |
| `شيب_فايل_وريتيبل_بين_تدفق` | `shapefile.WriteableBinStream` | دالة |
| `شيب_فايل_وريتيبل_بين_تدفق_اكتب` | `shapefile.WriteableBinStream.write` | دالة |
| `شيب_فايل_وريتير` | `shapefile.Writer` | دالة |
| `شيب_فايل_وريتير_أغلق` | `shapefile.Writer.close` | دالة |
| `شيب_فايل_وريتير_بالانك` | `shapefile.Writer.balance` | دالة |
| `شيب_فايل_وريتير_بوكس` | `shapefile.Writer.bbox` | دالة |
| `شيب_فايل_وريتير_بولي` | `shapefile.Writer.poly` | دالة |
| `شيب_فايل_وريتير_بوليز` | `shapefile.Writer.polyz` | دالة |
| `شيب_فايل_وريتير_بوليم` | `shapefile.Writer.polym` | دالة |
| `شيب_فايل_وريتير_بوينت` | `shapefile.Writer.point` | دالة |
| `شيب_فايل_وريتير_بوينتز` | `shapefile.Writer.pointz` | دالة |
| `شيب_فايل_وريتير_بوينتم` | `shapefile.Writer.pointm` | دالة |
| `شيب_فايل_وريتير_ريكورد` | `shapefile.Writer.record` | دالة |
| `شيب_فايل_وريتير_زبوكس` | `shapefile.Writer.zbox` | دالة |
| `شيب_فايل_وريتير_سطر` | `shapefile.Writer.line` | دالة |
| `شيب_فايل_وريتير_شاب` | `shapefile.Writer.shape` | دالة |
| `شيب_فايل_وريتير_لينيز` | `shapefile.Writer.linez` | دالة |
| `شيب_فايل_وريتير_لينيم` | `shapefile.Writer.linem` | دالة |
| `شيب_فايل_وريتير_مبوكس` | `shapefile.Writer.mbox` | دالة |
| `شيب_فايل_وريتير_مولتيباتش` | `shapefile.Writer.multipatch` | دالة |
| `شيب_فايل_وريتير_مولتيبوينت` | `shapefile.Writer.multipoint` | دالة |
| `شيب_فايل_وريتير_مولتيبوينتز` | `shapefile.Writer.multipointz` | دالة |
| `شيب_فايل_وريتير_مولتيبوينتم` | `shapefile.Writer.multipointm` | دالة |
| `شيب_فايل_وريتير_نول` | `shapefile.Writer.null` | دالة |
| `شيب_فايل_ونسوكسيسفول_ملف_دونلود` | `shapefile.UnsuccessfulFileDownload` | دالة |
| `شيب_فايل_يس_كو` | `shapefile.is_cw` | دالة |
| `شيب_فايل_يملك_جيو_ينتيرفاك` | `shapefile.HasGeoInterface` | دالة |
| `شيب_فايل_ينسور_ويثين_باوندس` | `shapefile.ensure_within_bounds` | دالة |
| `شيب_فايل_FIRST_RING` | `shapefile.FIRST_RING` | ثابت |
| `شيب_فايل_INNER_RING` | `shapefile.INNER_RING` | ثابت |
| `شيب_فايل_IS_نوافذ` | `shapefile.IS_WINDOWS` | ثابت |
| `شيب_فايل_NULL` | `shapefile.NULL` | ثابت |
| `شيب_فايل_OUTER_RING` | `shapefile.OUTER_RING` | ثابت |
| `شيب_فايل_POINT` | `shapefile.POINT` | ثابت |
| `شيب_فايل_RING` | `shapefile.RING` | ثابت |
| `شيب_فايل_افتراضي_USER_AGENT` | `shapefile.DEFAULT_USER_AGENT` | ثابت |
| `شيب_فايل_بوليجون_2` | `shapefile.POLYGON` | ثابت |
| `شيب_فايل_بوليجونز` | `shapefile.POLYGONZ` | ثابت |
| `شيب_فايل_بوليجونم` | `shapefile.POLYGONM` | ثابت |
| `شيب_فايل_بوليلين_2` | `shapefile.POLYLINE` | ثابت |
| `شيب_فايل_بوليلينيز` | `shapefile.POLYLINEZ` | ثابت |
| `شيب_فايل_بوليلينيم` | `shapefile.POLYLINEM` | ثابت |
| `شيب_فايل_بوينتز` | `shapefile.POINTZ` | ثابت |
| `شيب_فايل_بوينتم` | `shapefile.POINTM` | ثابت |
| `شيب_فايل_تريانجل_FAN` | `shapefile.TRIANGLE_FAN` | ثابت |
| `شيب_فايل_تريانجل_STRIP` | `shapefile.TRIANGLE_STRIP` | ثابت |
| `شيب_فايل_فيربوس` | `shapefile.VERBOSE` | ثابت |
| `شيب_فايل_فيلد_نوع_C` | `shapefile.FieldType.C` | ثابت |
| `شيب_فايل_فيلد_نوع_D` | `shapefile.FieldType.D` | ثابت |
| `شيب_فايل_فيلد_نوع_F` | `shapefile.FieldType.F` | ثابت |
| `شيب_فايل_فيلد_نوع_L` | `shapefile.FieldType.L` | ثابت |
| `شيب_فايل_فيلد_نوع_M` | `shapefile.FieldType.M` | ثابت |
| `شيب_فايل_فيلد_نوع_N` | `shapefile.FieldType.N` | ثابت |
| `شيب_فايل_مولتيباتش` | `shapefile.MULTIPATCH` | ثابت |
| `شيب_فايل_مولتيبوينت` | `shapefile.MULTIPOINT` | ثابت |
| `شيب_فايل_مولتيبوينتز` | `shapefile.MULTIPOINTZ` | ثابت |
| `شيب_فايل_مولتيبوينتم` | `shapefile.MULTIPOINTM` | ثابت |
| `شيب_فايل_نوداتا` | `shapefile.NODATA` | ثابت |
| `شيب_فايل_يسداتا_LOWER_BOUND` | `shapefile.ISDATA_LOWER_BOUND` | ثابت |
