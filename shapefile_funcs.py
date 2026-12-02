"""مولّد تلقائياً — مكتبة shapefile لـ APL.

ملفات shapefile.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shapefile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHAPEFILE_FUNCS = {
    "شيب_فايل_B_بوكس": "shapefile.BBox",
    "شيب_فايل_M_بوكس": "shapefile.MBox",
    "شيب_فايل_M_بوكس_يكسباند": "shapefile.MBox.expand",
    "شيب_فايل_Z_بوكس": "shapefile.ZBox",
    "شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق": "shapefile.ReadWriteSeekableBinStream",
    "شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_ابحث": "shapefile.ReadWriteSeekableBinStream.seek",
    "شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_اقرأ": "shapefile.ReadWriteSeekableBinStream.read",
    "شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_اكتب": "shapefile.ReadWriteSeekableBinStream.write",
    "شيب_فايل_اقرأ_اكتب_سيكابل_بين_تدفق_تيل": "shapefile.ReadWriteSeekableBinStream.tell",
    "شيب_فايل_اقرأ_سيكابل_بين_تدفق": "shapefile.ReadSeekableBinStream",
    "شيب_فايل_اقرأ_سيكابل_بين_تدفق_ابحث": "shapefile.ReadSeekableBinStream.seek",
    "شيب_فايل_اقرأ_سيكابل_بين_تدفق_اقرأ": "shapefile.ReadSeekableBinStream.read",
    "شيب_فايل_اقرأ_سيكابل_بين_تدفق_تيل": "shapefile.ReadSeekableBinStream.tell",
    "شيب_فايل_اكتب_سيكابل_بين_تدفق": "shapefile.WriteSeekableBinStream",
    "شيب_فايل_اكتب_سيكابل_بين_تدفق_ابحث": "shapefile.WriteSeekableBinStream.seek",
    "شيب_فايل_اكتب_سيكابل_بين_تدفق_اكتب": "shapefile.WriteSeekableBinStream.write",
    "شيب_فايل_اكتب_سيكابل_بين_تدفق_تيل": "shapefile.WriteSeekableBinStream.tell",
    "شيب_فايل_بوسيبل_بيانات_لوس": "shapefile.PossibleDataLoss",
    "شيب_فايل_بوسيبلي_كوروبت_ملف_هيدير": "shapefile.PossiblyCorruptFileHeader",
    "شيب_فايل_بوكس_وفيرلاب": "shapefile.bbox_overlap",
    "شيب_فايل_بوكس_يحتوي": "shapefile.bbox_contains",
    "شيب_فايل_بوليجون": "shapefile.Polygon",
    "شيب_فايل_بوليجون_M": "shapefile.PolygonM",
    "شيب_فايل_بوليجون_Z": "shapefile.PolygonZ",
    "شيب_فايل_بوليلين": "shapefile.Polyline",
    "شيب_فايل_بوليلين_M": "shapefile.PolylineM",
    "شيب_فايل_بوليلين_Z": "shapefile.PolylineZ",
    "شيب_فايل_بوينت": "shapefile.Point",
    "شيب_فايل_بوينت_M": "shapefile.PointM",
    "شيب_فايل_بوينت_Z": "shapefile.PointZ",
    "شيب_فايل_بوينت_اكتب_إلى_بيت_تدفق": "shapefile.Point.write_to_byte_stream",
    "شيب_فايل_بوينت_فروم_بيت_تدفق": "shapefile.Point.from_byte_stream",
    "شيب_فايل_جيو_JSON_بوليجون": "shapefile.GeoJSONPolygon",
    "شيب_فايل_جيو_JSON_بوينت": "shapefile.GeoJSONPoint",
    "شيب_فايل_جيو_JSON_جيوميتري_كوليكتيون": "shapefile.GeoJSONGeometryCollection",
    "شيب_فايل_جيو_JSON_خطأ": "shapefile.GeoJSON_Error",
    "شيب_فايل_جيو_JSON_سطر_نص": "shapefile.GeoJSONLineString",
    "شيب_فايل_جيو_JSON_فيتور": "shapefile.GeoJSONFeature",
    "شيب_فايل_جيو_JSON_فيتور_كوليكتيون": "shapefile.GeoJSONFeatureCollection",
    "شيب_فايل_جيو_JSON_فيتور_كوليكتيون_ويث_B_بوكس": "shapefile.GeoJSONFeatureCollectionWithBBox",
    "شيب_فايل_جيو_JSON_مولتي_بوليجون": "shapefile.GeoJSONMultiPolygon",
    "شيب_فايل_جيو_JSON_مولتي_بوينت": "shapefile.GeoJSONMultiPoint",
    "شيب_فايل_جيو_JSON_مولتي_سطر_نص": "shapefile.GeoJSONMultiLineString",
    "شيب_فايل_دبف_ريدير": "shapefile.DbfReader",
    "شيب_فايل_دبف_ريدير_ابحث_إلى_ريك": "shapefile.DbfReader.seek_to_rec",
    "شيب_فايل_دبف_ريدير_تكرار_ريكوردس": "shapefile.DbfReader.iterRecords",
    "شيب_فايل_دبف_ريدير_جد_ديليتيون_فلاجيد_ريكوردس": "shapefile.DbfReader.find_deletion_flagged_records",
    "شيب_فايل_دبف_ريدير_ريكورد": "shapefile.DbfReader.record",
    "شيب_فايل_دبف_ريدير_ريكوردس": "shapefile.DbfReader.records",
    "شيب_فايل_دبف_ملف_استثناء": "shapefile.dbfFileException",
    "شيب_فايل_دبف_نص_بيانات_لوس": "shapefile.DbfStringDataLoss",
    "شيب_فايل_دبف_وريتير": "shapefile.DbfWriter",
    "شيب_فايل_دبف_وريتير_أغلق": "shapefile.DbfWriter.close",
    "شيب_فايل_دبف_وريتير_ريكورد": "shapefile.DbfWriter.record",
    "شيب_فايل_دبف_وريتير_فيلد": "shapefile.DbfWriter.field",
    "شيب_فايل_ديكودير": "shapefile.Decoder",
    "شيب_فايل_ريبلاك_لاشيء_ويث_نوداتا": "shapefile.replace_None_with_NODATA",
    "شيب_فايل_ريدابل_بين_تدفق": "shapefile.ReadableBinStream",
    "شيب_فايل_ريدابل_بين_تدفق_اقرأ": "shapefile.ReadableBinStream.read",
    "شيب_فايل_ريدير": "shapefile.Reader",
    "شيب_فايل_ريدير_تكرار_ريكوردس": "shapefile.Reader.iterRecords",
    "شيب_فايل_ريدير_تكرار_شاب_ريكوردس": "shapefile.Reader.iterShapeRecords",
    "شيب_فايل_ريدير_تكرار_شابيس": "shapefile.Reader.iterShapes",
    "شيب_فايل_ريدير_حمّل": "shapefile.Reader.load",
    "شيب_فايل_ريدير_حمّل_دبف": "shapefile.Reader.load_dbf",
    "شيب_فايل_ريدير_حمّل_شب": "shapefile.Reader.load_shp",
    "شيب_فايل_ريدير_حمّل_شكس": "shapefile.Reader.load_shx",
    "شيب_فايل_ريدير_ريكورد": "shapefile.Reader.record",
    "شيب_فايل_ريدير_ريكوردس": "shapefile.Reader.records",
    "شيب_فايل_ريدير_شاب": "shapefile.Reader.shape",
    "شيب_فايل_ريدير_شاب_ريكورد": "shapefile.Reader.shapeRecord",
    "شيب_فايل_ريدير_شاب_ريكوردس": "shapefile.Reader.shapeRecords",
    "شيب_فايل_ريدير_شابيس": "shapefile.Reader.shapes",
    "شيب_فايل_رينج_بوكس": "shapefile.ring_bbox",
    "شيب_فايل_رينج_سامبلينج_خطأ": "shapefile.RingSamplingError",
    "شيب_فايل_رينج_عينة": "shapefile.ring_sample",
    "شيب_فايل_رينج_يحتوي_بوينت": "shapefile.ring_contains_point",
    "شيب_فايل_رينج_يحتوي_رينج": "shapefile.ring_contains_ring",
    "شيب_فايل_ريويند": "shapefile.rewind",
    "شيب_فايل_سيجنيد_اري": "shapefile.signed_area",
    "شيب_فايل_شاب": "shapefile.Shape",
    "شيب_فايل_شاب_ريكورد": "shapefile.ShapeRecord",
    "شيب_فايل_شاب_ريكوردس": "shapefile.ShapeRecords",
    "شيب_فايل_شاب_هيدير_معلومات": "shapefile.ShapeHeaderInfo",
    "شيب_فايل_شابيس": "shapefile.Shapes",
    "شيب_فايل_شابيفيل_استثناء": "shapefile.ShapefileException",
    "شيب_فايل_شب_ريدير": "shapefile.ShpReader",
    "شيب_فايل_شب_ريدير_تكرار_شابيس": "shapefile.ShpReader.iterShapes",
    "شيب_فايل_شب_ريدير_ذاكرة_مؤقتة_كل_هيديرس": "shapefile.ShpReader.cache_all_headers",
    "شيب_فايل_شب_ريدير_شاب": "shapefile.ShpReader.shape",
    "شيب_فايل_شب_ريدير_شاب_هيدير": "shapefile.ShpReader.shape_header",
    "شيب_فايل_شب_ريدير_شابيس": "shapefile.ShpReader.shapes",
    "شيب_فايل_شب_ريدير_هيديرس_جين": "shapefile.ShpReader.headers_gen",
    "شيب_فايل_شب_ريدير_وفسيتس": "shapefile.ShpReader.offsets",
    "شيب_فايل_شب_وريتير": "shapefile.ShpWriter",
    "شيب_فايل_شب_وريتير_شاب": "shapefile.ShpWriter.shape",
    "شيب_فايل_شكس_ريدير": "shapefile.ShxReader",
    "شيب_فايل_شكس_ريدير_شاب_لينجثس_B": "shapefile.ShxReader.shape_lengths_B",
    "شيب_فايل_شكس_ريدير_وفسيتس": "shapefile.ShxReader.offsets",
    "شيب_فايل_شكس_وريتير": "shapefile.ShxWriter",
    "شيب_فايل_فيلد": "shapefile.Field",
    "شيب_فايل_فيلد_تريم_اسم_ونتيل_ينكودابل": "shapefile.Field.trim_name_until_encodable",
    "شيب_فايل_فيلد_جلب_ستروكت": "shapefile.Field.get_struct",
    "شيب_فايل_فيلد_ديكود_اسم": "shapefile.Field.decode_name",
    "شيب_فايل_فيلد_فروم_بيت_تدفق": "shapefile.Field.from_byte_stream",
    "شيب_فايل_فيلد_فروم_ونتشيكيد": "shapefile.Field.from_unchecked",
    "شيب_فايل_فيلد_نوع": "shapefile.FieldType",
    "شيب_فايل_فيلد_ينكود_فيلد_ديسكريبتور": "shapefile.Field.encode_field_descriptor",
    "شيب_فايل_كان_هاف_بوكس_نو_أسطر_كوارجس": "shapefile.CanHaveBboxNoLinesKwargs",
    "شيب_فايل_كسول_ديليتيون": "shapefile.LazyDeletion",
    "شيب_فايل_كوروبت_دبف_ريكورد": "shapefile.CorruptDbfRecord",
    "شيب_فايل_كوروبت_شب_ريكورد": "shapefile.CorruptShpRecord",
    "شيب_فايل_كوروبت_شب_شاب_ريكورد": "shapefile.CorruptShpShapeRecord",
    "شيب_فايل_كوروبت_شكس_ريكورد": "shapefile.CorruptShxRecord",
    "شيب_فايل_كوروبت_شكس_شاب_ريكورد": "shapefile.CorruptShxShapeRecord",
    "شيب_فايل_مولتي_باتش": "shapefile.MultiPatch",
    "شيب_فايل_مولتي_بوينت": "shapefile.MultiPoint",
    "شيب_فايل_مولتي_بوينت_M": "shapefile.MultiPointM",
    "شيب_فايل_مولتي_بوينت_Z": "shapefile.MultiPointZ",
    "شيب_فايل_نول_شاب": "shapefile.NullShape",
    "شيب_فايل_نول_شاب_اكتب_إلى_بيت_تدفق": "shapefile.NullShape.write_to_byte_stream",
    "شيب_فايل_نول_شاب_فروم_بيت_تدفق": "shapefile.NullShape.from_byte_stream",
    "شيب_فايل_ورجانيز_بوليجون_رينجس": "shapefile.organize_polygon_rings",
    "شيب_فايل_وريتيبل_بين_تدفق": "shapefile.WriteableBinStream",
    "شيب_فايل_وريتيبل_بين_تدفق_اكتب": "shapefile.WriteableBinStream.write",
    "شيب_فايل_وريتير": "shapefile.Writer",
    "شيب_فايل_وريتير_أغلق": "shapefile.Writer.close",
    "شيب_فايل_وريتير_بالانك": "shapefile.Writer.balance",
    "شيب_فايل_وريتير_بوكس": "shapefile.Writer.bbox",
    "شيب_فايل_وريتير_بولي": "shapefile.Writer.poly",
    "شيب_فايل_وريتير_بوليز": "shapefile.Writer.polyz",
    "شيب_فايل_وريتير_بوليم": "shapefile.Writer.polym",
    "شيب_فايل_وريتير_بوينت": "shapefile.Writer.point",
    "شيب_فايل_وريتير_بوينتز": "shapefile.Writer.pointz",
    "شيب_فايل_وريتير_بوينتم": "shapefile.Writer.pointm",
    "شيب_فايل_وريتير_ريكورد": "shapefile.Writer.record",
    "شيب_فايل_وريتير_زبوكس": "shapefile.Writer.zbox",
    "شيب_فايل_وريتير_سطر": "shapefile.Writer.line",
    "شيب_فايل_وريتير_شاب": "shapefile.Writer.shape",
    "شيب_فايل_وريتير_لينيز": "shapefile.Writer.linez",
    "شيب_فايل_وريتير_لينيم": "shapefile.Writer.linem",
    "شيب_فايل_وريتير_مبوكس": "shapefile.Writer.mbox",
    "شيب_فايل_وريتير_مولتيباتش": "shapefile.Writer.multipatch",
    "شيب_فايل_وريتير_مولتيبوينت": "shapefile.Writer.multipoint",
    "شيب_فايل_وريتير_مولتيبوينتز": "shapefile.Writer.multipointz",
    "شيب_فايل_وريتير_مولتيبوينتم": "shapefile.Writer.multipointm",
    "شيب_فايل_وريتير_نول": "shapefile.Writer.null",
    "شيب_فايل_ونسوكسيسفول_ملف_دونلود": "shapefile.UnsuccessfulFileDownload",
    "شيب_فايل_يس_كو": "shapefile.is_cw",
    "شيب_فايل_يملك_جيو_ينتيرفاك": "shapefile.HasGeoInterface",
    "شيب_فايل_ينسور_ويثين_باوندس": "shapefile.ensure_within_bounds",
}

SHAPEFILE_CONSTS = {
    "شيب_فايل_FIRST_RING": "shapefile.FIRST_RING",
    "شيب_فايل_INNER_RING": "shapefile.INNER_RING",
    "شيب_فايل_IS_نوافذ": "shapefile.IS_WINDOWS",
    "شيب_فايل_NULL": "shapefile.NULL",
    "شيب_فايل_OUTER_RING": "shapefile.OUTER_RING",
    "شيب_فايل_POINT": "shapefile.POINT",
    "شيب_فايل_RING": "shapefile.RING",
    "شيب_فايل_افتراضي_USER_AGENT": "shapefile.DEFAULT_USER_AGENT",
    "شيب_فايل_بوليجون_2": "shapefile.POLYGON",
    "شيب_فايل_بوليجونز": "shapefile.POLYGONZ",
    "شيب_فايل_بوليجونم": "shapefile.POLYGONM",
    "شيب_فايل_بوليلين_2": "shapefile.POLYLINE",
    "شيب_فايل_بوليلينيز": "shapefile.POLYLINEZ",
    "شيب_فايل_بوليلينيم": "shapefile.POLYLINEM",
    "شيب_فايل_بوينتز": "shapefile.POINTZ",
    "شيب_فايل_بوينتم": "shapefile.POINTM",
    "شيب_فايل_تريانجل_FAN": "shapefile.TRIANGLE_FAN",
    "شيب_فايل_تريانجل_STRIP": "shapefile.TRIANGLE_STRIP",
    "شيب_فايل_فيربوس": "shapefile.VERBOSE",
    "شيب_فايل_فيلد_نوع_C": "shapefile.FieldType.C",
    "شيب_فايل_فيلد_نوع_D": "shapefile.FieldType.D",
    "شيب_فايل_فيلد_نوع_F": "shapefile.FieldType.F",
    "شيب_فايل_فيلد_نوع_L": "shapefile.FieldType.L",
    "شيب_فايل_فيلد_نوع_M": "shapefile.FieldType.M",
    "شيب_فايل_فيلد_نوع_N": "shapefile.FieldType.N",
    "شيب_فايل_مولتيباتش": "shapefile.MULTIPATCH",
    "شيب_فايل_مولتيبوينت": "shapefile.MULTIPOINT",
    "شيب_فايل_مولتيبوينتز": "shapefile.MULTIPOINTZ",
    "شيب_فايل_مولتيبوينتم": "shapefile.MULTIPOINTM",
    "شيب_فايل_نوداتا": "shapefile.NODATA",
    "شيب_فايل_يسداتا_LOWER_BOUND": "shapefile.ISDATA_LOWER_BOUND",
}

IMPORT_MODULES = ['shapefile']
IMPORT_CHECK = r"(?<![\w.])(?:shapefile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHAPEFILE_HELP = [
    "# shapefile - ملفات shapefile",
]

_SHAPEFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shapefile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHAPEFILE_CONSTS:
        return SHAPEFILE_CONSTS[word]
    if word in SHAPEFILE_FUNCS:
        return SHAPEFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHAPEFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHAPEFILE_TOKEN.sub(_shapefile_replace, text)
