"""Build the Vietnamese technical report from repository evidence.

Run with the bundled Python runtime (reportlab, pypdf, Pillow).
No application source, corpus, or stored index is changed.
"""
from pathlib import Path
from collections import Counter
import base64
import html
import json
import re
import shutil
import xml.etree.ElementTree as ET

from pypdf import PdfReader
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Preformatted, Flowable, KeepTogether, NextPageTemplate,
)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'backend/src/main/java/com/vnsearch'
OUT = ROOT / 'output/pdf'
TMP = ROOT / 'tmp/pdfs'
OUT.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)
PDF = OUT / 'Index-Query-Ranking.pdf'
HTML = OUT / 'Index-Query-Ranking.html'

for name, file in [('TimesVN', 'times.ttf'), ('TimesVN-Bold', 'timesbd.ttf'),
                   ('TimesVN-Italic', 'timesi.ttf'), ('TimesVN-BoldItalic', 'timesbi.ttf'),
                   ('MonoVN', 'consola.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path('C:/Windows/Fonts') / file)))
pdfmetrics.registerFontFamily('TimesVN', normal='TimesVN', bold='TimesVN-Bold',
                              italic='TimesVN-Italic', boldItalic='TimesVN-BoldItalic')
BLUE = colors.HexColor('#006b94')
PALE = colors.HexColor('#eaf4f8')
GRAY = colors.HexColor('#666666')
W, H = A4
CW = W - 100
styles = {
    'body': ParagraphStyle('body', fontName='TimesVN', fontSize=10.8, leading=13.2,
                           alignment=TA_JUSTIFY, spaceAfter=6),
    'h1': ParagraphStyle('h1', fontName='TimesVN-Bold', fontSize=17, leading=21,
                         spaceBefore=5, spaceAfter=12, keepWithNext=True),
    'h2': ParagraphStyle('h2', fontName='TimesVN-Bold', fontSize=12.8, leading=16,
                         spaceBefore=11, spaceAfter=7, keepWithNext=True),
    'h3': ParagraphStyle('h3', fontName='TimesVN-BoldItalic', fontSize=11.5, leading=15,
                         spaceBefore=9, spaceAfter=6, keepWithNext=True),
    'small': ParagraphStyle('small', fontName='TimesVN', fontSize=9, leading=11.5, spaceAfter=5),
    'source': ParagraphStyle('source', fontName='TimesVN-Italic', fontSize=8.7, leading=11,
                             textColor=GRAY, spaceAfter=8),
    'caption': ParagraphStyle('caption', fontName='TimesVN', fontSize=9.5, leading=12,
                              spaceBefore=5, spaceAfter=9, keepWithNext=False),
    'cell': ParagraphStyle('cell', fontName='TimesVN', fontSize=9, leading=11.4),
    'headcell': ParagraphStyle('headcell', fontName='TimesVN-Bold', fontSize=9, leading=11.4),
    'formula': ParagraphStyle('formula', fontName='MonoVN', fontSize=9, leading=13,
                              alignment=TA_CENTER, spaceBefore=5, spaceAfter=9),
    'code': ParagraphStyle('code', fontName='MonoVN', fontSize=8, leading=10.4,
                           leftIndent=8, spaceBefore=4, spaceAfter=8),
}
story = []
web = []
counter = Counter()

def clean(s):
    return str(s).replace('\u2013', '-').replace('\u2014', '-').replace('\u2010', '-')

def p(s, style='body'):
    s = clean(s)
    paragraph = Paragraph(s, styles[style])
    if (s == '<b>Công thức và bất biến.</b>' or s.startswith('<b>Thuật toán ')
            or s.startswith('<b>Bảng ') or (style == 'source' and s.startswith('Dòng '))):
        paragraph.keepWithNext = True
    story.append(paragraph)
    web.append(f'<p class="{style}">{s}</p>')

def head(s, level=1):
    s = clean(s)
    q = Paragraph(s, styles[f'h{level}'])
    if not s.startswith('Listing '):
        q.toc_level = level - 1
        q.toc_text = s
    story.append(q)
    web.append(f'<h{level}>{s}</h{level}>')

def page():
    story.append(PageBreak())
    web.append('<div class="pagebreak"></div>')

def source(s):
    previous = story.pop() if story and isinstance(story[-1], Paragraph) else None
    p('<b>Mã nguồn.</b> ' + s, 'source')
    if previous is not None:
        current = story.pop()
        story.append(KeepTogether([previous, current]))

def formula(s):
    label = story.pop() if story and isinstance(story[-1], Paragraph) and story[-1].text == '<b>Công thức và bất biến.</b>' else None
    items = ([label] if label is not None else [])
    items.append(Paragraph(html.escape(clean(s)).replace('\n', '<br/>'), styles['formula']))
    story.append(KeepTogether(items))
    web.append('<p class="formula">' + html.escape(clean(s)).replace('\n','<br/>') + '</p>')

def code(s, title=None):
    caption = None
    if title:
        counter['algorithm'] += 1
        p(f'<b>Thuật toán {counter["algorithm"]}.</b> {title}', 'caption')
        caption = story.pop()
    lines = clean(s.strip('\n')).splitlines()
    width = 96
    wrapped = []
    for line in lines:
        while len(line) > width:
            split = line.rfind(' ', 0, width)
            if split < 20:
                split = width
            wrapped.append(line[:split])
            line = '    ' + line[split:].lstrip()
        wrapped.append(line)
    text = '\n'.join(wrapped)
    pre = Preformatted(text, styles['code'])
    story.append(KeepTogether([caption, pre]) if caption is not None else pre)
    web.append('<pre>' + html.escape(text) + '</pre>')

def table(headers, rows, widths, caption):
    counter['table'] += 1
    p(f'<b>Bảng {counter["table"]}.</b> {caption}', 'caption')
    cap = story.pop()
    data = [[Paragraph(clean(html.escape(str(x))), styles['headcell']) for x in headers]]
    data += [[Paragraph(clean(str(x)), styles['cell']) for x in row] for row in rows]
    t = Table(data, colWidths=[CW*x for x in widths], repeatRows=1, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#eeeeee')),
        ('LINEABOVE', (0,0), (-1,0), .7, colors.black),
        ('LINEBELOW', (0,0), (-1,0), .5, colors.black),
        ('LINEBELOW', (0,-1), (-1,-1), .5, colors.black),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(KeepTogether([cap, t]))
    story.append(Spacer(1, 7))
    web.append('<table><thead><tr>' + ''.join('<th>'+html.escape(str(x))+'</th>' for x in headers)
               + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)
               + '</tbody></table>')

class Pipeline(Flowable):
    def __init__(self, labels, caption):
        Flowable.__init__(self)
        self.labels = labels
        self.width = CW
        self.height = 60 * len(labels) - 17
        self.caption = caption

    def draw(self):
        c = self.canv
        boxw, boxh = 362, 42
        x = (CW-boxw)/2
        y = self.height-boxh
        for i, (title, sub) in enumerate(self.labels):
            c.setFillColor(PALE)
            c.setStrokeColor(BLUE)
            c.setLineWidth(.9)
            c.roundRect(x,y,boxw,boxh,4,fill=1,stroke=1)
            c.setFillColor(colors.black)
            c.setFont('TimesVN-Bold', 10.5)
            c.drawCentredString(CW/2,y+25,title)
            c.setFont('TimesVN', 9.5)
            c.drawCentredString(CW/2,y+10,sub)
            if i < len(self.labels)-1:
                c.setStrokeColor(colors.black)
                c.line(CW/2,y,CW/2,y-17)
                c.line(CW/2,y-17,CW/2-3,y-12)
                c.line(CW/2,y-17,CW/2+3,y-12)
            y -= 60

def pipeline(labels, caption):
    counter['figure'] += 1
    story.append(Pipeline(labels, caption))
    p(f'<b>Hình {counter["figure"]}.</b> {caption}', 'caption')
    web.append('<div class="pipeline">'+''.join('<div><b>'+a+'</b><br/>'+b+'</div>' for a,b in labels)+'</div>')

def step(title, dsa, explanation, eq, pseudo, example, cost, refs, note=None):
    head(title, 2)
    p('<b>DSA dùng.</b> ' + dsa)
    p(explanation)
    if eq:
        p('<b>Công thức và bất biến.</b>')
        formula(eq)
    if pseudo:
        code(pseudo, title.split('. ', 1)[-1])
    p('<b>Ví dụ từng bước.</b> ' + example)
    p('<b>Chi phí.</b> ' + cost)
    if note:
        p('<b>Điểm cần lưu ý.</b> ' + note)
    source(refs)

class ReportDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if hasattr(flowable, 'toc_level'):
            key = f'heading-{self.seq.nextf("heading")}'
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.toc_text, key, flowable.toc_level, False)
            self.notify('TOCEntry', (min(flowable.toc_level,1), flowable.toc_text, self.page-1, key))

def body_page(c, doc):
    c.saveState()
    c.setFont('TimesVN-Italic', 9)
    c.drawString(50,H-30,'L. A. Kiet')
    c.drawRightString(W-50,H-30,'Index, Query và Ranking của CocCoc Plus')
    c.setStrokeColor(colors.HexColor('#bbbbbb'))
    c.setLineWidth(.3)
    c.line(50,H-36,W-50,H-36)
    c.setFont('TimesVN', 10)
    c.drawCentredString(W/2,27,str(doc.page-1))
    c.restoreState()

def cover_page(c, doc):
    c.saveState()
    c.setFont('TimesVN-Bold',12)
    c.drawCentredString(W/2,H-64,'ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH')
    c.setFont('TimesVN',11)
    c.drawCentredString(W/2,H-82,'TRƯỜNG ĐẠI HỌC QUỐC TẾ')
    c.drawImage(str(TMP/'iu-logo.png'),(W-245)/2,H-380,245,245,mask='auto')
    c.setFont('TimesVN-Bold',16)
    c.drawCentredString(W/2,H-441,'TÀI LIỆU KỸ THUẬT')
    c.setFont('TimesVN',11)
    c.drawCentredString(W/2,H-464,'MÔN HỌC: CẤU TRÚC DỮ LIỆU VÀ GIẢI THUẬT')
    c.setFont('TimesVN-Italic',12)
    c.drawCentredString(W/2,H-488,'Đề tài: Index, Query và Ranking')
    c.drawCentredString(W/2,H-506,'của máy tìm kiếm CocCoc Plus')
    c.setFont('TimesVN',11)
    c.drawCentredString(W/2,H-616,'Tháng 12 năm 2026')
    c.restoreState()


def write_report():
    logo = PdfReader(ROOT/'docs/newest/Crawl-Data.pdf').pages[0].images[0].image
    logo.save(TMP/'iu-logo.png')
    story.extend([NextPageTemplate('body'), Spacer(1,1), PageBreak()])
    web.append('<header><p>TRƯỜNG ĐẠI HỌC QUỐC TẾ</p><h1>Index, Query và Ranking của CocCoc Plus</h1>'
               '<p>Tài liệu kỹ thuật môn Cấu trúc dữ liệu và giải thuật</p>'
               '<p>Tháng 12 năm 2026</p></header>')
    p('MỤC LỤC', 'h1')
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle('toc1', fontName='TimesVN-Bold',fontSize=10,leading=13,spaceBefore=5),
        ParagraphStyle('toc2', fontName='TimesVN',fontSize=9.5,leading=12,leftIndent=13,firstLineIndent=0),
    ]
    toc.dotsMinLevel = 0
    story.append(toc)
    page()

    head('Tổng quan và phạm vi')
    p('<b>TÓM TẮT.</b> Báo cáo mô tả ba khối nối tiếp của máy tìm kiếm CocCoc Plus: '
      '<b>Index</b> biến tài liệu đã crawl thành chỉ mục; <b>Query</b> biến câu hỏi thành tập ứng viên; '
      '<b>Ranking</b> sắp thứ tự ứng viên và tạo đoạn trích. Mỗi khối được chia thành các bước, kèm DSA, '
      'công thức, mã giả, ví dụ, chi phí và vị trí mã nguồn. Nội dung phản ánh mã nguồn trong workspace '
      'ngày 08/12/2026; cấu hình mặc định hiện tại chọn BM25F.')
    p('Corpus được đọc trực tiếp khi lập báo cáo có 11.058 tài liệu. Các kết quả HTTP minh họa được lấy '
      'từ bản chụp đã lưu ngày 07/12/2026; không coi đó là một lần đo hiệu năng mới. Ví dụ tự tạo được '
      'ghi rõ để phân biệt với dữ liệu thật. Crawler và giao diện chỉ xuất hiện tại ranh giới đầu vào, đầu ra.')
    pipeline([
        ('Tài liệu đã crawl', 'URL, title, metaDescription, bodyText, outlinks, crawledAt'),
        ('PHẦN I. INDEX - bước I1 đến I7', 'Chuẩn hóa, tách từ, posting list, vị trí theo trường, nén và lưu'),
        ('PHẦN II. QUERY - bước Q1 đến Q6', 'Phân tích câu hỏi, hợp/giao/trừ tập, phrase và site filter'),
        ('PHẦN III. RANKING - bước R1 đến R7', 'BM25F, mức khớp, PageRank, top-K và snippet'),
        ('SearchResponse', 'Kết quả theo trang, điểm, đoạn trích và chẩn đoán tùy chọn'),
    ], 'Luồng dữ liệu chung. Index chạy khi dựng hoặc nạp chỉ mục; Query và Ranking chạy khi có truy vấn.')
    table(['Khối','Input','Output'],[
        ['Index','Danh sách WebDocument','SearchIndex và bản lưu index.json'],
        ['Query','Chuỗi truy vấn, SearchIndex','candidateDocIds, queryTermFrequency, droppedTerms'],
        ['Ranking','Ứng viên, thống kê chỉ mục, scorer','Danh sách đã xếp hạng và snippet'],
    ],[.16,.40,.44],'Hợp đồng dữ liệu giữa ba phần.')
    source('service/IndexBuilder.java; service/SearchEngineFacade.java: loadCorpus, search; model/SearchResponse.java.')

    page()
    head('Dữ liệu, ký hiệu và cấu hình dùng trong báo cáo',2)
    table(['Đại lượng','Giá trị hoặc ý nghĩa'],[
        ['N, V, P, Z','Số tài liệu, số term, tổng posting và tổng số vị trí được lưu'],
        ['m, L','Số âm tiết của văn bản và độ dài từ tối đa L = 4'],
        ['q, C, K','Số âm tiết truy vấn phân biệt, số ứng viên, số kết quả cần lấy trước phân trang'],
        ['F, E, r','Số trường F = 4; số cạnh nội bộ đồ thị; số vòng lặp PageRank'],
        ['Corpus hiện có','11.058 tài liệu; 8.560 vi, 2.448 en, 50 und; 55 hostname gốc'],
        ['Trường còn thiếu','87 title, 681 metaDescription, 75 bodyText'],
        ['Liên kết và kích thước','823.104 outlink thô; corpus 152.457.006 byte; index.json 270.518.592 byte'],
        ['Ranking mặc định','bm25f; k1 = 1,2; b = 0,75; title/description/body/URL = 0,60/0,20/0,15/0,05'],
        ['Tùy chọn khác','Bỏ dấu khi truy hồi: bật; chiết khấu khớp bỏ dấu: 0,50; LRU: 200 truy vấn'],
    ],[.27,.73],'Số liệu corpus được kiểm tra lại và ký hiệu phân tích.')
    p('Hostname được đếm từ URL gốc và giữ nguyên tiền tố www.; vì thế 55 hostname không mâu thuẫn '
      'với số 53 domain trong bản audit cũ đã gộp www. vào domain gốc. Outlink thô bao gồm link ra ngoài '
      'corpus, nên không được dùng thay cho E. Kích thước JSON trên đĩa bao gồm metadata, Base64, body '
      'nén và các chỉ mục phụ; nó không phải kích thước riêng của posting hoặc lượng RAM sử dụng.')
    source('backend/data/crawled-multi.json; backend/data/index.json; src/main/resources/application.properties; '
           'ranking/RankingSettings.java. Đường dẫn Java trong báo cáo đều tương đối với backend/src/main/java/com/vnsearch/.')

    page()
    head('PHẦN I. INDEX - xây dựng chỉ mục')
    p('Index trả lời câu hỏi “term này xuất hiện ở tài liệu nào và ở vị trí nào?”. Nếu quét toàn bộ '
      'body cho mỗi lượt tìm kiếm, cùng một phép chuẩn hóa và tách từ phải lặp lại. Chỉ mục đảo trả chi '
      'phí đó một lần lúc dựng chỉ mục, rồi dùng posting list khi truy vấn. Hệ thống hiện có hai lớp '
      'bổ sung nhau: chỉ mục term ghép cho các scorer cũ và chỉ mục âm tiết theo trường cho truy hồi, '
      'phrase và BM25F.')
    pipeline([
        ('I1. Chuẩn bị tài liệu và docId', 'Sắp xếp, cấp lại 0..N-1; nạp tuần tự'),
        ('I2 - I3. Chuẩn hóa và tách từ', 'Unicode NFC; SyllableTrie; quy hoạch động; stopword; alias bỏ dấu'),
        ('I4 - I5. Lập posting và chỉ mục theo trường', 'docId tăng dần; tf = số vị trí; title/description/body/URL độc lập'),
        ('I6 - I7. Nén và lưu', 'Delta + VByte; offsets; body Deflate; snapshot v4 và kiểm tra nguồn'),
    ], 'Các bước dựng chỉ mục. I5 vẫn giữ stopword và vị trí âm tiết của từng trường.')

    step('1.1. I1 - chuẩn bị tài liệu và giữ thứ tự docId',
         'Sắp xếp danh sách; đánh số liên tiếp; chia lô; bảng băm tài liệu.',
         'IndexBuilder tạo một InvertedIndex mới, sao chép danh sách, sắp theo docId cũ rồi cấp lại '
         'docId từ 0 đến N-1. Cách này xử lý trường hợp corpus có ID trùng. Với ít hơn 2.000 tài liệu, '
         'tách từ và nạp chạy tuần tự; từ ngưỡng đó, mỗi lô 512 tài liệu tách từ song song nhưng vẫn '
         'nạp vào index theo đúng thứ tự. Chỉ tokenizer bất biến được dùng chung; map posting không được ghi song song.',
         'docId(d_i) = i,  0 <= i < N\nlastDocId < docId moi',
         '''BUILD(documents):
  docs = SORT_BY_OLD_DOC_ID(documents)
  for i = 0 .. docs.size - 1: docs[i].docId = i
  index = NEW_INDEX(tokenizer)
  for batch in BATCHES(docs, 512):
    tokens = TOKENIZE_IN_ORDER(batch)  // parallel if N >= 2000
    for i = 0 .. batch.size - 1:
      index.ADD_DOCUMENT(batch[i], tokens[i])
  return index''',
         'Ví dụ minh họa: ID đầu vào [7, 2, 2] được sắp thành [2, 2, 7], rồi '
         'gán [0, 1, 2]. Posting mới chỉ cần append; không phải sắp từng posting list sau khi dựng.',
         'Sắp tài liệu O(N log N); tách từ phụ thuộc tổng số âm tiết; bộ token tạm của nhánh song song '
         'bị giới hạn theo một lô, nhưng toàn bộ corpus và index vẫn được giữ trong bộ nhớ.',
         'service/IndexBuilder.java: build, buildInBatches; index/InvertedIndex.java: addDocument. Listing A1.',
         'Gọi addDocument hai lần cùng ID hoặc với ID giảm bị từ chối. API dựng này không phải một cơ chế upsert.')

    step('1.2. I2 - chuẩn hóa Unicode và tạo hai biểu diễn',
         'Biến đổi chuỗi Unicode, biểu thức chính quy, tập stopword.',
         'VietnameseTokenizer chuẩn hóa NFC, chuyển chữ thường, giữ chữ và số, gom khoảng trắng. '
         'Mỗi Token có term, noDiacriticTerm và position. Hàm stripDiacritics đổi đ thành d, phân rã '
         'NFD rồi bỏ combining mark. Trong chỉ mục term, alias chỉ được thêm nếu khác term gốc; '
         'FieldIndex dùng namespace exact và fold riêng, kể cả khi chuỗi nhìn giống nhau.',
         'Token = (term, foldedTerm, position)\nfold("bóng_đá") = "bong_da"',
         '''NORMALIZE(text):
  text = LOWERCASE(NFC(text))
  text = REPLACE_NON_LETTER_NUMBER_WITH_SPACE(text)
  return COLLAPSE_SPACES(text)
FOLD(term):
  term = REPLACE_DD_WITH_D(term)
  return REMOVE_COMBINING_MARKS(NFD(term))''',
         '“BÓNG ĐÁ!” và một chuỗi tương đương ở dạng NFD đều có biểu diễn chuẩn “bóng đá”. '
         '“bong da” có thể truy hồi nhờ alias; hệ thống vẫn giữ bản có dấu để ưu tiên khớp chính xác khi xếp hạng.',
         'O(s) theo số ký tự s cho từng lượt chuẩn hóa hoặc bỏ dấu; bảng stopword tra trung bình O(1). '
         'Các bước tạo chuỗi và phân tách cũng cần bộ nhớ tuyến tính theo văn bản.',
         'index/VietnameseTokenizer.java: splitIntoSyllables, stripDiacritics, tokenize; ranking/SearchText.java.',
         'Bỏ dấu làm các từ khác nhau có cùng khóa, ví dụ “đá” và “da”. Đây là mở rộng khả năng tìm thấy, '
         'không phải chứng minh hai từ có cùng nghĩa.')

    step('1.3. I3 - tách từ tiếng Việt bằng quy hoạch động',
         'SyllableTrie có trọng số; mảng best và trace; quy hoạch động trên vị trí âm tiết.',
         'Tại biên i, segmenter thử một âm tiết lạ với trọng số 0,5 và các từ có trong trie dài '
         'tối đa bốn âm tiết. Nó cập nhật điểm tốt nhất ở biên kết thúc, rồi truy vết để lấy cách chia '
         'có tổng trọng số lớn nhất. Việc chọn từ dài nhất tại chỗ không bảo đảm tổng trọng số tốt nhất. '
         'Sau khi chia, âm tiết đơn là stopword bị bỏ; từ ghép không bị loại chỉ vì chứa một âm tiết stopword.',
         'best[j] = max(best[i] + w(syllables[i:j]))\nw(f,l) = (log2(f + 3))^a[l] * l^b[l]\nw(unknown syllable) = 0.5,  L = 4',
         '''SEGMENT(syllables):
  best[0] = 0; best[1..m] = -infinity
  for i = 0 .. m-1:
    RELAX(i+1, best[i] + 0.5, i)
    node = trie.root
    for j = i .. MIN(m-1, i+3):
      node = trie.CHILD(node, syllables[j])
      if node is absent: break
      if node.isWord: RELAX(j+1, best[i]+node.weight, i)
  return TRACE_BACK(trace, m)''',
         'Ví dụ số học minh họa: với ba âm tiết a b c, giả sử w(a b)=5, w(c)=1, '
         'w(a)=2, w(b c)=7. Chọn “a b” ngay cho tổng 6, còn DP tìm “a | b c” có tổng 9. '
         'Trong dự án, “bóng đá” có thể trở thành token bóng_đá, trong khi FieldIndex vẫn lưu hai âm tiết.',
         'O(mL) lượt đi trie với tra cạnh kỳ vọng O(1), cộng chi phí chuẩn hóa chuỗi; L=4 nên '
         'tuyến tính theo số âm tiết trong mô hình này. best, trace và kết quả cần O(m) bộ nhớ.',
         'index/MaxWeightSegmenter.java; index/VietnameseWordDictionary.java; datastructure/SyllableTrie.java. Listing A2.',
         'Tối ưu là tối ưu tổng trọng số từ điển, không phải tối ưu ngữ nghĩa câu. Tên riêng, từ mới và '
         'ngữ cảnh nhập nhằng vẫn có thể bị chia chưa phù hợp.')

    step('1.4. I4 - gom vị trí và dựng posting list',
         'Bảng băm term → danh sách vị trí; bảng băm term → posting list; tìm kiếm nhị phân.',
         'Với mỗi tài liệu, InvertedIndex gom các vị trí của cùng term trước, rồi tạo đúng một Posting '
         'cho term đó trong tài liệu. Posting gồm docId, termFrequency và int[] positions. TermDictionary '
         'intern chuỗi để dùng lại đối tượng. Metadata được lưu riêng với body đã nén. Vì nạp docId tăng '
         'dần nên cả tìm nhị phân, two-pointer merge và delta encoding đều dựa được vào cùng một bất biến.',
         'P(t) = [(d_1, tf_1, pos_1), ..., (d_k, tf_k, pos_k)]\nd_1 < ... < d_k;  tf_i = length(pos_i)\ndf(t) = length(P(t));  avgdl = totalTokens / N',
         '''ADD_DOCUMENT(doc, tokens):
  REQUIRE doc.id > lastDocId
  byTerm = EMPTY_MAP()
  for token in tokens:
    byTerm[token.term].APPEND(token.position)
    if token.fold != token.term:
      byTerm[token.fold].APPEND(token.position)
  for (term, positions) in byTerm:
    index[term].APPEND(Posting(doc.id, positions.size, positions))''',
         'Ví dụ minh họa: tài liệu 0 có term x ở [0,3], tài liệu 2 có x ở [1]. '
         'P(x)=[(0,2,[0,3]),(2,1,[1])], df(x)=2, tf(x,0)=2. Tìm tf(x,2) dùng binary search theo docId.',
         'Gom và append O(T) kỳ vọng theo số token cùng alias được sinh; một phép lấy tf hoặc positions '
         'tốn O(log df(t)). Bộ nhớ lõi O(V+P+Z+N), chưa tính body nén, chuỗi, metadata và chỉ mục trường.',
         'index/InvertedIndex.java: addDocument, binarySearchPosting; index/Posting.java; index/TermDictionary.java. Listing A3.',
         'docLength của lớp term là số token sau bỏ stopword, không tính alias như token mới. '
         'Độ dài trường của BM25F dùng âm tiết và là một thống kê khác.')

    step('1.5. I5 - chỉ mục vị trí theo bốn trường',
         'Bảng băm ghép khóa (field, exact/fold, term); posting có vị trí; mảng độ dài bốn trường.',
         'FieldIndex lập chỉ mục riêng cho TITLE, DESCRIPTION, BODY và URL. Nó giữ mọi âm tiết, '
         'bao gồm stopword, nên có thể kiểm tra cụm từ đúng vị trí. URL được giải mã percent-encoding '
         'trước khi chuẩn hóa. Mỗi trường bắt đầu vị trí từ 0; không thể ghép chữ ở cuối title với đầu body '
         'để tạo một phrase. FieldCandidateIndex hợp posting giữa các trường và giữa exact/fold để phục vụ truy hồi.',
         'key = FIELD + "|exact|" + term  (hoac "|fold|")\nlen_f(d) = so am tiet trong truong f\navglen_f = SUM_d len_f(d) / N',
         '''ADD_FIELDS(doc):
  for field in [TITLE, DESCRIPTION, BODY, URL]:
    syllables = NORMALIZED_SYLLABLES(TEXT(doc, field))
    length[doc.id][field] = syllables.size
    for position, term in ENUMERATE(syllables):
      positions[(field, exact, term)].APPEND(position)
      positions[(field, fold, FOLD(term))].APPEND(position)
    APPEND_ONE_POSTING_PER_KEY(doc.id, positions)''',
         'Ví dụ minh họa: title “Bóng đá Việt Nam” tạo bóng:[0], đá:[1], việt:[2], nam:[3]. '
         'Nếu body chỉ có “đá bóng” thì phrase “bóng đá” vẫn đúng ở title nhưng sai ở body. '
         'Title “bóng” và body “đá” không tạo ra một phrase hợp lệ.',
         'O(S) kỳ vọng theo tổng âm tiết và ký tự cần chuẩn hóa; hai namespace làm tăng số posting '
         'và vị trí. Tra tf theo một trường là O(log df_f(t)). Trung bình độ dài lấy O(1).',
         'index/FieldIndex.java: add, frequency, matchesPhrase; index/FieldCandidateIndex.java: lookup. Listing A4.',
         'Đây là chỉ mục âm tiết theo trường. Không được mô tả BM25F như chỉ dùng token ghép '
         'của VietnameseTokenizer hoặc như chỉ có một văn bản đã nối title với body.')

    step('1.6. I6 - nén posting bằng delta và VByte',
         'Mã hóa hiệu; số nguyên biến độ dài; tổng tích lũy offsets; nén vị trí theo từng đoạn.',
         'CompressedPostings tách posting thành ba dãy byte: docIds, offsets và positions. '
         'termFrequency không lưu riêng vì bằng số vị trí. offsets có count+1 phần tử; hiệu hai offset '
         'liền nhau khôi phục tf. docId và offset được delta toàn dãy; vị trí reset mốc ở mỗi tài liệu '
         'để tránh hiệu âm. VByte của dự án ghi bảy bit thấp trước; bit cao 1 nghĩa là còn byte tiếp.',
         'gap_i = value_i - value_(i-1),  value_(-1)=0\noffset_(i+1) = offset_i + tf_i\ntf_i = offset_(i+1) - offset_i',
         '''WRITE_VINT(value):
  while value >= 128:
    EMIT((value AND 127) OR 128)
    value = value UNSIGNED_SHIFT_RIGHT 7
  EMIT(value)
ENCODE_POSITIONS(postings):
  for posting in postings:
    previous = 0
    for p in posting.positions:
      WRITE_VINT(p - previous); previous = p''',
         'Dãy [3,17,19,40,1041] thành gap [3,14,2,21,1001]. Bốn gap đầu mỗi gap một byte; '
         '1001=105+7×128 thành E9 07 (hex). Tổng 6 byte thay cho 20 byte của năm int32. '
         'Đây chỉ là phép tính trên docId minh họa, chưa cộng offsets, positions và bao bì JSON.',
         'Nén hoặc giải nén O(P+Z); bộ nhớ mảng tạm và đầu ra cũng theo số phần tử. '
         'Mỗi số int không âm cần từ một đến năm byte.',
         'index/CompressedPostings.java: of, toPostings; index/VByteCodec.java: encodeSorted, encodeSegments, writeVInt. Listing A5.',
         'Nén posting hiện dùng khi lưu snapshot; khi nạp, các posting list được giải nén lại thành '
         'đối tượng trong RAM. Chưa có cơ chế chỉ giải nén một term từ file theo yêu cầu.')

    step('1.7. I7 - lưu snapshot, kiểm tra tương thích và body nén',
         'Tuần tự hóa JSON; bản ghi version/tokenizer; file tạm và thay thế; fingerprint nguồn; Deflate.',
         'Snapshot định dạng v4 chứa chỉ mục term nén, chỉ mục trường nén, độ dài, metadata và body nén. '
         'IndexPersistence ghi vào file tạm cùng thư mục rồi thay thế file đích; ưu tiên atomic move nếu '
         'hệ thống file hỗ trợ. Khi đọc, nó kiểm tra version, tokenizer và field index. Facade chọn '
         'corpus có dữ liệu trước khi chấp nhận snapshot, đối chiếu manifest nguồn; snapshot rỗng, cũ '
         'hoặc hỏng được bỏ qua để dựng lại. Body của từng tài liệu dùng Deflater, chỉ giải nén khi làm snippet.',
         'snapshot.version = 4\nchap nhan = dung version + tokenizer + fields + nguon phu hop',
         '''LOAD_OR_BUILD():
  source = FIRST_NONEMPTY_CORPUS(primary, fallback, seed)
  if SNAPSHOT_EXISTS and SOURCE_MANIFEST_MATCHES(source):
    try:
      index = LOAD_COMPATIBLE_V4_SNAPSHOT()
      if index.totalDocs > 0: return index
    catch read_or_format_error: continue_to_rebuild
  index = BUILD(source.documents)
  SAVE_TO_TEMP_THEN_REPLACE(index)
  SAVE_SOURCE_MANIFEST(source)
  return index''',
         'Cấu hình ưu tiên data/crawled-documents.json, sau đó data/crawled-multi.json rồi '
         'seed-documents.json. Trong workspace, corpus multi-domain có 11.058 trang. '
         'Nếu đổi tokenizer hoặc thay corpus, bản snapshot cũ không nên tiếp tục đại diện cho dữ liệu mới.',
         'Ghi/nạp cần đọc hoặc tạo toàn bộ snapshot, phụ thuộc tổng byte và số posting; body nén theo '
         'từng tài liệu. Kiểm tra manifest nguồn không băm toàn bộ corpus ở mỗi truy vấn.',
         'index/IndexPersistence.java; index/CompressedText.java; storage/IndexSource.java; '
         'service/SearchEngineFacade.java: loadCorpus, persistIndex.',
         'Manifest dùng đường dẫn tuyệt đối, kích thước và thời điểm sửa file. Thay nội dung nhưng giữ '
         'cả ba giá trị có thể không bị phát hiện. Deflater mặc định có khung zlib; không nên gọi phần '
         'dữ liệu này là raw Deflate không header chỉ dựa trên chú thích trong mã.')

    page()
    head('PHẦN II. QUERY - phân tích và truy hồi ứng viên')
    p('Query quyết định tài liệu nào được phép đi vào bước xếp hạng. Hệ thống có hai đường xử lý: '
      'truy vấn từ khóa thông thường dùng hợp các âm tiết để giữ cả kết quả khớp một phần; truy vấn '
      'có ngoặc kép, OR, dấu trừ hoặc site: đi qua cây AST và các ràng buộc. Vì vậy tên trường '
      'mustTerms trong ParsedQuery không có nghĩa mọi truy vấn thường đều được giao AND ngay từ đầu.')
    pipeline([
        ('Q1. QueryParser.parse', 'Cụm trong ngoặc kép; nhóm OR; -term; site:; positiveText'),
        ('Q2. Chọn đường truy hồi', 'Từ khóa thường: hợp âm tiết; cú pháp nâng cao: cây AST'),
        ('Q3 - Q4. Đánh giá tập và vị trí', 'Two-pointer; AND ngắn trước; NOT sau; phrase trong cùng trường'),
        ('Q5 - Q6. Lọc và nới điều kiện có kiểm soát', 'Host chính/subdomain; bỏ mustTerms nếu rỗng; trả droppedTerms'),
    ], 'Hai đường truy hồi dùng chung SearchIndex và các posting đã sắp xếp.')

    step('2.1. Q1 - nhận diện cú pháp và dựng ParsedQuery',
         'Quét chuỗi, regex cho ngoặc kép; các danh sách term, phrase, excluded và nhóm OR.',
         'Parser tách cụm trong ngoặc kép trước, sau đó đọc các từ còn lại. site: nhận host; '
         'dấu trừ mở đầu một từ tạo điều kiện loại; OR viết hoa nối các lựa chọn gần nhau. '
         'Nội dung cần tìm được đưa qua tokenizer dùng cùng từ điển với lúc lập chỉ mục. '
         'normalizedText giữ văn bản khẳng định đã chuẩn hóa để phục vụ truy hồi thường và mức khớp ranking; '
         'khi có nhóm OR, chuỗi này được để rỗng để tránh coi các lựa chọn là một phrase duy nhất.',
         'ParsedQuery = (mustTerms, phrases, excludedTerms, orGroups,\n               siteFilter, normalizedText, originalPhrases)',
         '''PARSE(raw):
  phrasesRaw, remaining = EXTRACT_QUOTED_PHRASES(raw)
  for word in WORDS(remaining):
    if STARTS_SITE(word): site = PARSE_HOST(word)
    else if word == "OR": BUILD_ADJACENT_OR_GROUP()
    else if STARTS_MINUS(word): excludedRaw.ADD(word[1:])
    else: mustRaw.ADD(word)
  TOKENIZE(mustRaw, excludedRaw, phrasesRaw, orGroupsRaw)
  return ParsedQuery(..., positiveText, originalPhrases)''',
         'Với <i>"bóng đá" site:vietnamnet.vn</i>, parser giữ cụm gốc “bóng đá”, nhóm term '
         'của phrase và siteFilter=vietnamnet.vn. Từ site không được đưa vào nội dung chấm điểm. '
         'Truy vấn chỉ có -giá không có mệnh đề khẳng định nên không lấy phần bù của cả corpus.',
         'Quét cú pháp tuyến tính theo chuỗi trong trường hợp thông thường; phần tách từ thêm O(mL). '
         'Bộ nhớ ParsedQuery theo số term và cụm của truy vấn.',
         'query/QueryParser.java: parse, positiveText, buildAst. Listing A6.',
         'Parser là cú pháp tìm kiếm gọn, không phải bộ phân tích Boolean tổng quát. '
         'Không có grammar cho ngoặc tròn, ưu tiên toán tử lồng nhau hay AND/NOT viết thành từ khóa. '
         'OR viết thường không được nhận là toán tử.')

    step('2.2. Q2 - truy hồi từ khóa thường bằng phép hợp',
         'Bảng băm tần suất truy vấn; posting union đã khử trùng; adapter FieldCandidateIndex.',
         'Nếu không có phrase, OR, điều kiện loại và site filter, CandidateResolver lấy các âm tiết '
         'của normalizedText. Với từng âm tiết, FieldCandidateIndex hợp mọi trường và alias bỏ dấu '
         'nếu bật. Resolver tiếp tục hợp giữa các âm tiết. Nhờ vậy tài liệu chỉ khớp một phần vẫn '
         'được xếp hạng, không biến mất trước khi ranking có cơ hội đánh giá.',
         'C(q) = UNION_(t in syllables(q)) UNION_f (P_f_exact(t)\n       UNION P_f_fold(fold(t)))',
         '''RESOLVE_STANDARD(parsed):
  candidates = []; qtf = EMPTY_MAP()
  for syllable in SYLLABLES(parsed.normalizedText):
    qtf[syllable] += 1
    ids = DOC_IDS(fieldAdapter.GET_POSTINGS(syllable))
    candidates = UNION_SORTED(candidates, ids)
  return (candidates, qtf, droppedTerms=[])''',
         'Trong bản chụp HTTP ngày 07/12, “bóng đá” có 8.410 ứng viên trên 11.058 tài liệu. '
         'Số này lớn vì chỉ cần khớp một âm tiết ở một trường và có thể khớp bỏ dấu; nó không nói '
         'rằng có 8.410 bài cùng nói chính xác về bóng đá.',
         'Mỗi union hai danh sách tốn O(a+b), không O(1). Vì hợp tuần tự, tổng chi phí là tổng độ dài '
         'posting và các tập trung gian đã duyệt; cận thô O(qFN), F=4 và số namespace là hằng số. '
         'Adapter cache kết quả lookup trong phạm vi một lần tạo adapter.',
         'query/CandidateResolver.java: resolve; index/FieldCandidateIndex.java: getPostings, lookup. Listing A7.',
         'Không có candidate cap hoặc ngưỡng điểm trước ranking trong đường phục vụ hiện tại. '
         'MaxCandidatesFilter tồn tại trong mã nhưng không nằm trong danh sách FILTERS đang áp dụng.')

    step('2.3. Q3 - cây AST và phép toán trên tập docId',
         'Composite AST; hai con trỏ; sắp thứ tự mệnh đề theo kích thước; phép trừ tập.',
         'TermNode là tập tài liệu chứa term; OrNode hợp các con; AndNode giao các mệnh đề khẳng định '
         'và áp NOT cuối cùng. Các con AND được sắp theo estimatedSize tăng dần để thu hẹp sớm. '
         'NotNode không tự tạo toàn bộ phần bù: nó chỉ loại docId khỏi tập đã có. '
         'PostingListMerger còn cung cấp cursor với galloping search; đường AndNode đang dùng '
         'intersect trên danh sách, nên không phải mọi AND đều tự động đi qua cursor.',
         'AND(A,B) = A intersection B\nOR(A,B) = A union B\nAND(A,NOT(B)) = A minus B',
         '''INTERSECT(a, b):
  i = 0; j = 0; result = []
  while i < a.size and j < b.size:
    if a[i] == b[j]: result.ADD(a[i]); i++; j++
    else if a[i] < b[j]: i++
    else: j++
  return result
EVALUATE_AND(children):
  positives = SORT_BY_ESTIMATED_SIZE(positive children)
  result = INTERSECT_ALL(positives)
  for negative in negatives: result = result MINUS negative.ids
  return result''',
         'Với A=[1,3,5,7], B=[2,3,5,8], AND=[3,5], OR=[1,2,3,5,7,8]. '
         'Nếu tập loại là [5] thì kết quả sau NOT là [3]. Ví dụ cú pháp tự tạo '
         '<i>laptop OR tablet -giá</i> tương ứng (laptop OR tablet) AND NOT giá.',
         'Giao, hợp và trừ hai danh sách đã sắp tăng: O(a+b). Sắp q con AND: O(q log q), '
         'chưa tính lookup ước lượng và đánh giá con. Cursor.next là O(1); skipTo nhảy khoảng cách '
         'Δ bằng galloping rồi binary search: O(log(Δ+1)).',
         'query/ast/AndNode.java, OrNode.java, NotNode.java; query/PostingListMerger.java; '
         'index/ArrayPostingCursor.java. Listing A8.',
         'Các phép toán yêu cầu danh sách docId tăng dần, không trùng. Ước lượng kích thước trên '
         'adapter có thể cần tạo posting union lần đầu; không thể luôn xem estimatedSize là phép O(1) độc lập.')

    step('2.4. Q4 - kiểm tra phrase bằng vị trí âm tiết',
         'Lọc thô bằng giao tập; mảng vị trí; tìm kiếm nhị phân vị trí kế tiếp.',
         'PhraseNode trước hết tìm tài liệu có các thành phần cần thiết. Sau đó adapter kiểm tra '
         'originalPhrase trong FieldIndex. Trong mỗi trường, chọn vị trí bắt đầu của âm tiết đầu, '
         'rồi yêu cầu các âm tiết tiếp theo ở vị trí start+1, start+2... . Nếu có một trường thỏa thì '
         'phrase đúng. Không phải sinh sẵn posting cho mọi cụm có thể có, và không phải quét body khi truy vấn.',
         'MATCH_F(d,t_0...t_(q-1))\niff EXISTS p: p+i in positions_F(d,t_i), for every i',
         '''MATCH_PHRASE(docId, phrase):
  terms = SYLLABLES(phrase)
  for field in FOUR_FIELDS:
    positions = GET_POSITION_LISTS(field, docId, terms)
    if any list is empty: continue
    for start in positions[0]:
      if every BINARY_CONTAINS(positions[i], start+i):
        return true
  return false''',
         '“bóng đá Việt Nam” có vị trí [0,1,2,3], nên “bóng đá” và “Việt Nam” khớp. '
         '“bóng chuyền đá” có bóng tại 0 và đá tại 2 nên không khớp “bóng đá”. '
         'Stopword trong FieldIndex không bị bỏ, vì thế cụm “đại học và nghiên cứu” không được '
         'biến thành các từ sát nhau giả tạo sau khi loại “và”.',
         'Sau khi lấy posting bằng binary search, thử r vị trí của âm tiết đầu cần '
         'O(r × Σ log(z_i+1)) mỗi trường; cộng chi phí tìm posting và lọc thô. '
         'r và z_i ở đây là số vị trí của các âm tiết trong một tài liệu, không phải vòng PageRank.',
         'query/ast/PhraseNode.java; index/FieldCandidateIndex.java: matchesPhrase; '
         'index/FieldIndex.java: matchesPhrase. Listing A9.',
         'Bản term ghép cũ cũng có hàm phrase theo token, nhưng đường truy hồi theo trường hiện tại '
         'dùng âm tiết và cụm gốc. Hai mô hình vị trí không được trộn khi giải thích tính đúng.')

    step('2.5. Q5 - lọc site và nới điều kiện khi không có kết quả',
         'Chain of Responsibility; phân tích URI; sort theo df; thử lại AST.',
         'DomainFilter đọc metadata URL của từng ứng viên, chấp nhận host trùng hoặc có hậu tố '
         '“.” + host cần tìm. Nếu đường truy hồi có ràng buộc trả rỗng, resolver có thể nới các '
         'mustTerms: bỏ term không tồn tại trước, rồi lần lượt bỏ term có df lớn nhất khi còn hơn '
         'một term. Phrase, OR, loại trừ và site được giữ. Danh sách droppedTerms cho biết điều kiện '
         'khẳng định nào đã được nới.',
         'ACCEPT_SITE(host,wanted) = host==wanted\n                         OR host.endsWith("."+wanted)',
         '''RELAX_IF_EMPTY(parsed):
  if no mustTerms: return EMPTY
  if phrase_has_missing_term or all_OR_alternatives_missing:
    return EMPTY
  remaining = mustTerms minus terms_with_df_zero
  if anything dropped: RETRY_AST_AND_FILTERS(remaining)
  SORT remaining BY df DESCENDING
  while remaining.size > 1:
    dropped.ADD(remaining.REMOVE_FIRST())
    if retry yields candidates: return candidates, dropped
  return EMPTY''',
         'site:vietnamnet.vn chấp nhận vietnamnet.vn và en.vietnamnet.vn, nhưng không chấp nhận '
         'fakevietnamnet.vn. Ví dụ minh họa <i>máy tính zzzzz site:example.com</i> có thể bỏ '
         'zzzzz nếu df=0, nhưng vẫn phải nằm trong example.com. Một phrase không tồn tại '
         'không tự biến thành truy vấn các từ rời.',
         'DomainFilter O(C) lần kiểm tra host, cộng chi phí đọc chuỗi URL. Sắp term O(q log q); '
         'nới có thể chạy lại tối đa O(q) lần truy hồi. Chi phí thực tế là tổng chi phí các lần thử.',
         'query/CandidateResolver.java: resolveConjunctive, relaxAndRetry, isUnmatchable; '
         'query/filter/DomainFilter.java.',
         'Truy vấn nâng cao vẫn có thể nới mustTerms, nên không được quảng bá rằng mọi từ không '
         'có ngoặc kép luôn là ràng buộc cứng. Site chỉ có một giá trị; thêm site: khác sẽ ghi đè giá trị trước.')

    step('2.6. Q6 - trả hợp đồng ứng viên và điều phối truy vấn',
         'Map tần suất truy vấn; LRU dùng bảng băm và danh sách liên kết; chụp tham chiếu trạng thái.',
         'ResolvedQuery đưa candidateDocIds, queryTermFrequency và droppedTerms sang ResultRanker. '
         'SearchEngineFacade kiểm tra LRU trước pipeline; khóa gồm chuỗi trim, lowercase, page và size. '
         'Chế độ debug bỏ qua đọc/ghi cache và có thể trả chi tiết ứng viên. Reindex làm mới trạng thái '
         'dẫn xuất và cache. Các tham chiếu index, scorer, PageRank và cache được đọc vào biến cục bộ '
         'để tránh đọc lặp các trường giữa lúc xử lý một truy vấn.',
         'cacheKey = lowercase(trim(query)) + "|p" + page + "|s" + size\nResolvedQuery = (candidateDocIds, queryTermFrequency, droppedTerms)',
         '''SEARCH(raw, page, size, debug):
  snapshot local references to index, scorer, PageRank, cache
  if not debug and cache contains key: return cached response
  parsed = parser.PARSE(raw)
  resolved = resolver.RESOLVE(index, parsed)
  ranked = ranker.RANK(resolved, topN=MAX(page*size,size))
  response = PAGINATE_AND_BUILD_RESPONSE(ranked)
  if not debug: cache.PUT(key, response)
  return response''',
         'Cùng truy vấn và cùng trang có thể dùng lại SearchResponse trong LRU. Trang 1 và trang 2 '
         'có khóa khác nhau. Bản chụp “bóng đá” có totalResults=8.410 nhưng trang đầu chỉ trả 10 kết quả; '
         'totalResults là số ứng viên, không phải số kết quả trên trang.',
         'Thao tác LRU O(1) trung bình sau khi có khóa; tạo/hash khóa theo độ dài chuỗi. '
         'Cache lưu cả response và giới hạn theo số entry, không theo tổng byte.',
         'query/CandidateResolver.java: ResolvedQuery; service/SearchEngineFacade.java: search; '
         'datastructure/LRUCache.java.',
         'Khóa lowercase làm “OR” và “or” trùng khóa dù parser chỉ nhận OR viết hoa; đây là hạn chế '
         'có thể ảnh hưởng đúng/sai khi cache được dùng. Chụp từng tham chiếu riêng cũng chưa phải '
         'một snapshot nguyên tử duy nhất cho toàn bộ trạng thái khi reindex đồng thời.')

    head('Ví dụ nối các bước Q1 đến Q6',2)
    table(['Câu truy vấn','Cách tạo ứng viên','Điều kiện được giữ'],[
        ['bóng đá','Hợp âm tiết trên mọi trường; có thể dùng alias bỏ dấu','Chấp nhận khớp một phần để ranking phân biệt'],
        ['"bóng đá"','Lọc thô theo term, rồi kiểm tra vị trí liên tiếp trong từng trường','Giữ nguyên phrase và thứ tự âm tiết'],
        ['"bóng đá" site:vietnamnet.vn','Ứng viên phrase đi qua DomainFilter','Giữ phrase; chỉ host chính hoặc subdomain hợp lệ'],
        ['laptop OR tablet -giá','Hợp hai lựa chọn rồi trừ tập chứa term loại','Giữ nhóm OR và điều kiện loại trừ'],
    ],[.25,.40,.35],'So sánh đường đi của bốn kiểu câu hỏi; ba hàng cuối sử dụng cú pháp nâng cao.')
    p('Với câu <i>"bóng đá" site:vietnamnet.vn</i>, Q1 nhận phrase và host. Q2 chọn nhánh AST. '
      'Q3 tìm tập có đủ thành phần; Q4 xác nhận hai âm tiết nằm liền nhau trong cùng một trường; '
      'Q5 kiểm tra host; Q6 chuyển danh sách còn lại cho ranking. Hai phép kiểm tra phrase và '
      'host không làm thay đổi nội dung gốc trong metadata.')
    p('Bản chụp HTTP và kiểm chứng runtime đã lưu ghi nhận 10 ứng viên cho câu có phrase và site, '
      'so với 8.410 ứng viên của câu thường. Hai con số thuộc hai điều kiện truy hồi khác nhau; '
      'không thể dùng riêng sự giảm số lượng đó để kết luận scorer tốt hơn. Ranking chỉ sắp '
      'những tài liệu đã đi qua các ràng buộc của câu hỏi.')
    source('query/QueryParser.java; query/CandidateResolver.java; index/FieldIndex.java; '
           'query/filter/DomainFilter.java; docs/search-debug/runtime-verification.json.')

    page()
    head('PHẦN III. RANKING - chấm điểm và chọn kết quả')
    p('Ranking nhận tập ứng viên đã truy hồi, chấm mọi ứng viên rồi chọn top-K. ScorerFactory cho '
      'phép chọn tfidf, bm25 hoặc bm25f; cấu hình đang dùng bm25f. Hai scorer đầu làm việc với thống kê '
      'term ghép của InvertedIndex, còn BM25F sử dụng chỉ mục âm tiết theo bốn trường và mức khớp tiêu đề. '
      'Đây là một biến thể BM25 theo trường có thêm quy tắc của dự án, không nên đồng nhất với mọi '
      'công thức BM25F trong tài liệu học thuật.')
    pipeline([
        ('R1 - R2. Chuẩn bị và tính điểm liên quan', 'TF-IDF/BM25 hoặc BM25F với tf bão hòa theo trường'),
        ('R3. Xác định mức khớp và ưu tiên dấu', 'Exact title > title phrase > all title terms > description phrase'),
        ('R4 - R5. Tín hiệu chất lượng', 'PageRank bằng CSR; độ mới tương đối; chỉ phá hòa với BM25F'),
        ('R6. Chọn top-K', 'Comparator: tier, fieldScore, qualityScore, docId'),
        ('R7. Sinh snippet và phân trang', 'Giải nén body top-K; cửa sổ trượt 25 từ; cắt trang'),
    ], 'Mức khớp, điểm trường và chất lượng là các tầng so sánh khác nhau.')

    step('3.1. R1 - TF-IDF và BM25 làm các phương án đối chiếu',
         'Map tần suất; vector trọng số truy vấn; tiền tính IDF; truy cập tf bằng binary search.',
         'TfIdfScorer dùng tf=1+log10(tf) và idf=log10(N/df). Nó chuẩn hóa vector truy vấn '
         'bằng chuẩn Euclid, nhưng chuẩn tài liệu dùng sqrt(docLength), không phải chuẩn Euclid '
         'của toàn vector TF-IDF. BM25Scorer dùng IDF có smoothing và tf bão hòa với chuẩn hóa độ dài. '
         'Các hệ số độc lập tài liệu được tính trong prepare một lần cho truy vấn.',
         'w(t) = (1+log10(tf(t))) * log10(N/df(t))\nS_tfidf = SUM_t w_q(t)*w_d(t) / (||w_q|| * sqrt(max(dl,1)))\nIDF_B(t) = ln(1 + (N-df(t)+0.5)/(df(t)+0.5))\nS_bm25 = SUM_t IDF_B(t) * tf*(k1+1) /\n         (tf + k1*(1-b+b*dl/avgdl))',
         '''PREPARE_BM25(query, index):
  for term in DISTINCT_QUERY_TERMS:
    if df(term) > 0: STORE(term, IDF_B(term))
  return docId ->
    norm = k1 * (1-b+b*dl(docId)/avgdl)
    SUM(term.idf * tf(term,docId)*(k1+1)/(tf(term,docId)+norm))''',
         'Ví dụ số học: N=100, df=10 cho IDF_B=ln(1+90,5/10,5)≈2,2637. '
         'Khi dl=avgdl, k1=1,2 thì norm=1,2. tf=1 cho phần bão hòa BM25 là 1; '
         'tf=10 cho 22/11,2≈1,9643. Tăng lặp từ 10 lần không làm đóng góp tăng 10 lần.',
         'Prepare theo số term q; chấm C tài liệu khoảng O(Cq log D) với D là độ dài posting '
         'lớn nhất cần tra. Các phép toán số học sau khi lấy tf là O(Cq).',
         'ranking/TfIdfScorer.java: prepare; ranking/BM25Scorer.java: idf, prepare; ranking/ScorerFactory.java.',
         'Tên “TF-IDF cosine” trong mã là nhãn của lớp; công thức chuẩn hóa thực tế là xấp xỉ như '
         'trên, không phải cosine đầy đủ. BM25Scorer duyệt các term phân biệt và không nhân riêng '
         'theo tần suất term trong truy vấn.')

    step('3.2. R2 - BM25F: điểm theo trường và khớp bỏ dấu',
         'Tập term phân biệt; thống kê df toàn trường; tf và độ dài riêng từng trường; tổng có trọng số.',
         'BM25FScorer tách các khóa truy vấn thành âm tiết, hợp với originalText nếu có và loại trùng. '
         'Nó sắp term để thứ tự cộng số thực ổn định. IDF dùng df của adapter truy hồi, tức tài liệu '
         'khớp ở bất kỳ trường nào và alias theo cấu hình. Trong mỗi trường, tf được bão hòa theo '
         'độ dài trường đó. Khớp bỏ dấu được chiết khấu rồi lấy max với khớp chính xác để không cộng '
         'trùng cùng bằng chứng.',
         'n_f(d) = k1*(1-b+b*len_f(d)/max(1,avglen_f))\nsat(tf,n) = tf/(tf+n),  sat(0,n)=0\nv_f(t,d) = max(sat(tf_exact,n_f), a*sat(tf_fold,n_f))\nS_f(d) = w_f * SUM_t IDF_B(t)*v_f(t,d) / SUM_t IDF_B(t)\nR(d) = SUM_f S_f(d);  a=0.50; SUM_f w_f=1',
         '''PREPARE_BM25F(original, query):
  terms = SORT(UNIQUE(SYLLABLES(query.keys) + SYLLABLES(original)))
  idfs = IDF_FROM_CANDIDATE_POSTINGS(terms)
SCORE_FIELDS(docId):
  for field in FOUR_FIELDS:
    norm = k1*(1-b+b*length(field,docId)/MAX(1,average(field)))
    for term in terms:
      value = SATURATE(exactTF(field,term,docId), norm)
      if accentInsensitive:
        value = MAX(value, 0.5*SATURATE(foldTF(field,term,docId),norm))
      scores[field] += idf[term] * value
    scores[field] *= weight[field] / SUM(idfs)
  return scores''',
         'Ví dụ minh họa một trường title có độ dài bằng trung bình: norm=1,2; '
         'tf=1 cho sat=1/2,2≈0,4545. Với trọng số title 0,60 và một term thì đóng góp title≈0,2727. '
         'Nếu chỉ khớp qua bỏ dấu, đóng góp≈0,1364. Các trường khác được tính bằng độ dài riêng.',
         'Với F=4, mỗi tài liệu cần O(Fq log D) cho các lần tra tf, cộng chuẩn hóa title/description '
         'để xác định tier. Không đọc hay giải nén toàn body trong vòng chấm điểm.',
         'ranking/BM25FScorer.java: prepareDetails, Prepared.explain, saturate; ranking/RankingSettings.java. Listing A10.',
         'Trọng số được chuẩn hóa về tổng 1; từng thành phần và R bị chặn. Công thức này cộng '
         'các trường sau khi bão hòa riêng, không gộp tf các trường rồi mới bão hòa. Khi tổng IDF bằng 0, '
         'scorer trả điểm 0.')

    step('3.3. R3 - mức khớp, dấu và thứ tự so sánh',
         'Phân tầng thứ tự ưu tiên; tập âm tiết title; so sánh bộ khóa; điểm vô hướng để xuất API.',
         'Scorer xét title và description đã chuẩn hóa. Exact title là mức cao nhất; sau đó title '
         'chứa cả phrase, title có đủ âm tiết truy vấn, description chứa phrase, và phần khớp còn lại. '
         'Tier được tính cho bản có dấu và bỏ dấu rồi lấy mức lớn hơn. Trong cùng tier, fieldScore '
         'có một dải ưu tiên exactAccents cộng với R. ResultRanker dùng tier, fieldScore, qualityScore '
         'rồi docId nhỏ hơn để phá hòa ổn định.',
         'fieldScore = [exactAccents] + R(d)\napiScore = 2*tier + fieldScore\norder = tier DESC, fieldScore DESC, qualityScore DESC, docId ASC',
         '''TIER(title, description, phrase, terms):
  if phrase is nonempty and title == phrase: return 5
  if title CONTAINS_WHOLE_PHRASE phrase: return 4
  if title HAS_ALL_DISTINCT_QUERY_TERMS: return 3
  if description CONTAINS_WHOLE_PHRASE phrase: return 2
  return 1
COMPARE(a,b):
  compare tier, then fieldScore, then qualityScore
  if still tied: prefer smaller docId''',
         'Với “bóng đá”, title “Bóng đá” thuộc tier 5; “Trực tiếp bóng đá hôm nay” thuộc tier 4; '
         '“Đá hay trong bóng tối” có đủ hai âm tiết nhưng không đúng cụm thì chỉ tier 3. '
         'Một body lặp từ rất nhiều vẫn không vượt tier cao hơn chỉ bằng tăng tf hoặc PageRank.',
         'Kiểm tra title/description theo số ký tự và số âm tiết metadata; comparator O(1) sau khi '
         'đã có điểm. Không cần sắp toàn corpus để xác định tier của một ứng viên.',
         'ranking/BM25FScorer.java: tier, Prepared.explain; ranking/ResultRanker.java: rank. Listing A11.',
         'Trong tier 1, exactAccents chỉ cần ít nhất một âm tiết truy vấn khớp exact ở một trường; '
         'không có nghĩa mọi âm tiết đều đúng dấu. API score không chứa qualityScore; khi điểm API '
         'bằng nhau, thứ tự còn phụ thuộc quality rồi docId.')
    table(['Tier','Điều kiện','Ví dụ minh họa cho “bóng đá”'],[
        ['5','Title chuẩn hóa bằng phrase','Bóng đá'],
        ['4','Title có phrase đúng thứ tự','Tin bóng đá hôm nay'],
        ['3','Title có đủ âm tiết, không cần liền nhau','Đá hay trong bóng tối'],
        ['2','Description có phrase','Title khác; mô tả chứa “bóng đá”'],
        ['1','Khớp có liên quan còn lại','Chỉ body hoặc URL khớp một âm tiết'],
        ['0','Không có điểm trường và không đạt tier cao','Không đủ bằng chứng khớp; vẫn có thể còn trong danh sách ứng viên'],
    ],[.09,.40,.51],'Các tier của scorer hiện tại. Đây là quy tắc phần mềm, không phải nhãn relevance do người đánh giá gán.')

    step('3.4. R4 - PageRank với ma trận thưa CSR',
         'Bảng băm URL → đỉnh; đồ thị có hướng; SparseMatrix CSR; power iteration.',
         'PageRankService tạo đồ thị chỉ từ các URL đã có trong index; bỏ self-link và link ra ngoài '
         'corpus. incoming lưu trọng số ở hàng đích, cột nguồn để nhân vector. Đỉnh không có cạnh '
         'nội bộ hợp lệ là dangling node và chia đều xác suất ra N đỉnh. Sau khi dựng, freeze chuyển '
         'sang ba mảng values, colIdx, rowPtr. Lặp dừng khi sai khác L1 nhỏ hơn 10^-6 hoặc đủ 100 vòng.',
         'M[j,i] = 1/outDegree(i) if i -> j\nPR_new(j) = (1-d)/N + d*SUM_i M[j,i]*PR(i)\n            + d*SUM_(i dangling) PR(i)/N\nd=0.85; diff=SUM_j abs(PR_new(j)-PR(j))',
         '''PAGERANK(documents):
  build incoming matrix from internal non-self links
  dangling[i] = (internalOutDegree[i] == 0)
  incoming.FREEZE_TO_CSR()
  PR = [1/N] * N
  repeat at most 100 times:
    links = incoming.MULTIPLY(PR)
    mass = SUM(PR[i] for dangling i)
    next[j] = 0.15/N + 0.85*links[j] + 0.85*mass/N
    diff = L1_DISTANCE(next,PR); PR = next
    if diff < 0.000001: break
  return PR''',
         'Ví dụ minh họa ba trang A→B, B→A, C không có link. Bắt đầu mỗi trang 1/3. '
         'Một vòng cho PR(A)=PR(B)=0,05+0,85×1/3+0,85×(1/3)/3≈0,42778, '
         'PR(C)≈0,14444. Tổng vẫn xấp xỉ 1. C không bị mất toàn bộ khối xác suất.',
         'Sau khi dựng đồ thị, mỗi vòng nhân CSR và cộng dangling tốn O(N+E); r vòng tốn O(r(N+E)), '
         'bộ nhớ O(N+E). Dựng ma trận còn phụ thuộc kiểm tra trùng/ghi cạnh của SparseMatrix; '
         'không nên gộp toàn bộ bước dựng vào cận nhân vector.',
         'ranking/PageRankService.java: computePageRank; datastructure/SparseMatrix.java: freeze, multiplyCsr. Listing A12.',
         'URL của outlink phải khớp chuỗi URL đã lưu để được xem là cạnh nội bộ. '
         'Số outlink thô 823.104 không bằng số phần tử khác 0 của ma trận. Corpus crawl có thiên lệch '
         'về nguồn và điều hướng, nên PageRank ở đây đo cấu trúc kho cục bộ.')

    step('3.5. R5 - độ mới và các tín hiệu bổ sung',
         'Chuẩn hóa điểm; hàm suy giảm mũ; Factory, Strategy và Decorator.',
         'Trong BM25F, PageRank được chia cho giá trị lớn nhất và chặn [0,1]. Độ mới tính từ '
         'crawledAt mới nhất trong corpus, không lấy ngày hiện tại và không có ngày xuất bản bài viết. '
         'Hai tín hiệu tạo qualityScore, chỉ dùng khi tier và fieldScore bằng nhau. Với tfidf/bm25, '
         'ScorerFactory dùng chuỗi decorator để nhân điểm gốc với các hệ số PageRank, title và recency; '
         'đây là hành vi khác BM25F.',
         'prNorm(d) = clip(PR(d)/maxPR,0,1)\nageDays(d) = max(0,(newestCrawl-crawledAt(d))/86400000)\nrecency(d) = exp(-ageDays/30)\nqualityScore = 0.30*prNorm + 0.20*recency',
         '''QUALITY(docId):
  pr = CLAMP(pageRank[docId]/maxPageRank, 0, 1)
  if crawledAt exists:
    age = MAX(0, (newest-crawledAt[docId])/DAY_MILLIS)
    recent = EXP(-age/30)
  else: recent = 0
  return beta*pr + delta*recent
FACTORY(type):
  if type == bm25f: return FIELD_SCORER_WITH_QUALITY_TIEBREAKER
  return RECENCY(TITLE(PAGERANK(BASE_SCORER)))''',
         'Nếu một trang có prNorm=0,8 và ageDays=30 thì quality=0,30×0,8+0,20/e≈0,31358. '
         'Trang có trường khớp kém hơn không vượt trang kia nhờ số 0,31358; quality chỉ phá hòa '
         'sau fieldScore. Một bài cũ vừa crawl vẫn có thể được coi là mới vì dữ liệu là thời điểm crawl.',
         'Tiền tính max PageRank và newest O(N); mỗi qualityScore O(1) sau khi có map. '
         'Khởi tạo scorer ở lúc refreshDerivedState, không tính lại PageRank cho từng truy vấn.',
         'ranking/BM25FScorer.java: constructor, Prepared.explain; ranking/ScorerFactory.java; '
         'ranking/decorator/PageRankBoostScorer.java, TitleBoostScorer.java, RecencyBoostScorer.java.',
         'beta, delta là cấu hình không âm; gamma áp cho title decorator của tfidf/bm25, '
         'không phải một phép boost title cộng thêm trong BM25F.')

    step('3.6. R6 - chọn top-K bằng MinHeap',
         'Min-heap trên mảng; Floyd heapify; comparator đa khóa; kỹ thuật hole khi sift.',
         'ResultRanker chấm toàn bộ C ứng viên và lưu ScoredCandidate. MinHeap.topK giữ K phần tử '
         'tốt nhất; đỉnh heap là phần tử yếu nhất đang được giữ. Khi heap đầy, phần tử mới chỉ vào '
         'nếu tốt hơn đỉnh. K phần tử đầu được heapify O(K); sau cùng lấy tăng dần rồi đảo lại. '
         'Comparator đảo chiều docId trong tiêu chí “lớn hơn” để docId nhỏ hơn đứng trước ở kết quả.',
         'heap.size <= K\nheap = K phan tu tot nhat da duyet\nT_select = O(C log K + K log K)',
         '''TOP_K(scored, K):
  heap = HEAPIFY(first MIN(K,C) elements)
  for item in remaining elements:
    if COMPARE(item, heap.MIN) > 0:
      heap.EXTRACT_MIN()
      heap.INSERT(item)
  result = EXTRACT_ALL_IN_ASCENDING_ORDER(heap)
  REVERSE(result)
  return result''',
         'Ví dụ điểm đơn [5,3,8,1,9,2,7], K=3. Sau khi đọc hết, heap giữ 7,8,9; '
         'kết quả là [9,8,7]. Trong hệ thống thật, so sánh cả tier, fieldScore và quality chứ '
         'không chỉ một số. Trang 2 size=10 cần topN=20 rồi lấy vị trí 11 đến 20.',
         'Heap dùng O(K) bộ nhớ, nhưng ResultRanker còn giữ danh sách scored O(C), vì vậy tổng '
         'bộ nhớ ranking hiện tại là O(C+K), chưa tính metadata và snippet. Khi K gần C, '
         'lợi thế so với sắp toàn danh sách giảm.',
         'ranking/ResultRanker.java: rank; datastructure/MinHeap.java: heapify, siftDown, topK. Listing A13.',
         'Các ứng viên ở cuối danh sách vẫn được chấm. Không được lấy trước 10.000 docId hoặc '
         'cắt theo PageRank rồi mới tính relevance, vì có thể mất exact title có docId lớn.')

    step('3.7. R7 - snippet bằng cửa sổ trượt và phân trang',
         'Mảng boolean khớp từ; cửa sổ trượt; tập âm tiết truy vấn; dựng chuỗi HTML.',
         'Chỉ sau khi chọn top-K, ResultRanker mới gọi getBodyText để giải nén body. SnippetBuilder '
         'chia theo khoảng trắng, đánh dấu từ khớp, rồi tìm cửa sổ tối đa 25 từ có nhiều lần khớp '
         'nhất. Dịch một bước thì trừ phần tử rời cửa sổ và cộng phần tử mới vào. Các từ khớp được '
         'bọc trong thẻ mark; ký tự HTML được escape trước khi trả. Facade cắt trang sau khi '
         'ranker đã sinh snippet cho topN kết quả.',
         'matches_(s+1) = matches_s - isMatch[s] + isMatch[s+w]\nw = min(25, so tu trong body)\nfrom = min((max(page,1)-1)*size, ranked.size)',
         '''BEST_WINDOW(isMatch, w):
  count = SUM(isMatch[0:w]); best = count; bestStart = 0
  for start = 1 .. n-w:
    count -= isMatch[start-1]
    count += isMatch[start+w-1]
    if count > best: best = count; bestStart = start
  return bestStart
RENDER(words, matches, bestStart, w):
  ESCAPE_HTML(each word)
  WRAP_MATCHES_WITH_MARK_TAGS()
  ADD_ELLIPSIS_IF_WINDOW_IS_TRUNCATED()''',
         'Với dấu khớp [0,1,0,1,1,0], w=3, các cửa sổ có tổng [1,2,2,2]. '
         'Thuật toán giữ cửa sổ tốt nhất xuất hiện trước, bắt đầu ở chỉ số 1. '
         'Trong kết quả “bóng đá”, hai thẻ mark cho “bóng” và “đá” chỉ là cách highlight, '
         'không có nghĩa phrase được truy hồi bằng hai từ không kiểm tra vị trí.',
         'Với n từ, tìm cửa sổ O(n) thay cho O(nw), dựng mảng và split cần O(n). '
         'Tổng chi phí gồm giải nén và duyệt body của topN. Trang sâu làm topN lớn hơn size, '
         'nên có thể sinh nhiều snippet hơn số kết quả thật sự trả về.',
         'ranking/SnippetBuilder.java: build, findBestWindow, render; ranking/QuerySyllables.java; '
         'service/SearchEngineFacade.java: search. Listing A14.',
         'Snippet chọn vùng nhiều lần khớp, không phải tóm tắt ngữ nghĩa. Văn bản sidebar còn trong '
         'body có thể đi vào đoạn trích; cửa sổ không được bảo đảm là một câu hoàn chỉnh.')

    head('Kiểm chứng trên mã nguồn và dữ liệu')
    head('Ví dụ xuyên suốt: truy vấn “bóng đá”',2)
    p('Ở Index, tài liệu được lưu theo ID và âm tiết từng trường. Ở Query, câu thường “bóng đá” '
      'đi qua phép hợp âm tiết trên bốn trường. Ở Ranking, mỗi ứng viên được kiểm tra tier trước '
      'khi so sánh điểm trường. Bản chụp HTTP ngày 07/12/2026 lưu indexFormat=4 và '
      'indexedDocuments=11.058. Đây là bằng chứng đã có trong repository, không phải response vừa '
      'được gọi lại trong lúc viết báo cáo.')
    snap = json.loads((ROOT/'docs/search-debug/api-after.json').read_text(encoding='utf-8'))
    response = snap['results'][0]['response']
    table(['Hạng','Title','Điểm API'],[
        [str(i+1), clean(x['title']), f"{x['score']:.8f}"] for i,x in enumerate(response['results'][:3])
    ],[.08,.72,.20],'Ba kết quả đầu của “bóng đá” trong bản chụp lưu sẵn.')
    d = response['diagnostics']
    p('Tập ứng viên trước/sau lọc của câu thường là 8.410. Có 24 title chứa literal phrase '
      '“bóng đá” trong bằng chứng runtime đã lưu; tất cả vẫn đủ điều kiện truy hồi. '
      'Với câu có ngoặc kép và site:vietnamnet.vn, bằng chứng runtime ghi nhận 10 ứng viên sau '
      'ràng buộc. Số lượng này phản ánh chính corpus và cấu hình tại thời điểm chụp.')
    p('Kết quả đầu “Bóng đá” có tier 5. Theo breakdown đã lưu, đóng góp title≈0,416636; '
      'description≈0,133287; body≈0,130814; URL=0. Tổng R≈0,680737. Có ưu tiên exactAccents '
      'nên fieldScore≈1,680737; apiScore=2×5+1,680737≈11,680737. Quality≈0,218524 dùng '
      'để phá hòa, không được cộng vào apiScore.')
    source('docs/search-debug/api-after.json, api-after-full.json.gz, runtime-verification.json; '
           'docs/search-debug/REPORT.md. Thời điểm capturedAt: 2026-12-07T15:42:49.434Z.')
    table(['Truy vấn','Ứng viên','Kết quả đầu trong bản chụp'],[
        [x['response']['query'],str(x['response']['totalResults']),clean(x['response']['results'][0]['title'])]
        for x in snap['results']
    ],[.22,.14,.64],'Minh họa trên năm câu hỏi từ bằng chứng HTTP lưu sẵn.')
    p('Các ví dụ cho thấy hệ thống giữ được title khớp mạnh và thứ tự có thể giải thích bằng '
      'tier/điểm trường. Chúng chưa phải bộ đánh giá relevance đầy đủ do con người gán nhãn. '
      'Không suy ra precision, recall, nDCG hoặc cải thiện độ trễ chỉ từ năm câu hỏi này; '
      'timeTakenMs của một response riêng cũng không phải latency benchmark.')

    head('Kiểm thử được chạy lại khi biên soạn',2)
    tests = collect_tests()
    table(['Nhóm','Test case','Lỗi / thất bại / bỏ qua'],[
        [k,str(v['tests']),f"{v['errors']} / {v['failures']} / {v['skipped']}"] for k,v in tests['groups'].items()
    ],[.48,.18,.34],'Tổng hợp testcase từ XML Surefire của lần chạy liên quan ngày 08/12/2026.')
    p(f"Tổng cộng <b>{tests['tests']} testcase</b>, {tests['failures']} thất bại, "
      f"{tests['errors']} lỗi và {tests['skipped']} bỏ qua. Kết quả được đếm từ các phần tử testcase "
      'để bao gồm nested test class, thay vì cộng lại cả suite cha và suite con. '
      'Log thực thi và số liệu trích xuất được lưu cùng bộ nguồn báo cáo. Chỉ chạy các lớp liên '
      'quan ba phần cùng MinHeap và SparseMatrix, không khẳng định đã chạy lại toàn bộ backend hoặc giao diện.')
    code('''.\\mvnw.cmd -B "-Dtest=com.vnsearch.index.*Test,com.vnsearch.query.*Test,
com.vnsearch.query.ast.*Test,com.vnsearch.ranking.*Test,
com.vnsearch.datastructure.MinHeapTest,com.vnsearch.datastructure.SparseMatrixTest" test''')
    p('Dòng lệnh trên được xuống dòng để trình bày; khi chạy cần ghép phần -Dtest thành một '
      'đối số không có ký tự xuống dòng. Các kiểm thử bao phủ vòng nén/giải nén, thứ tự posting, '
      'vị trí phrase, Unicode, stopword, hợp/giao tập, truy vấn có điều kiện, tier, bỏ dấu, '
      'nhồi từ, ứng viên có ID lớn, top-K, PageRank và tính ổn định khi hòa điểm.')
    source('backend/src/test/java/com/vnsearch/{index,query,ranking}/; datastructure/MinHeapTest.java; '
           'datastructure/SparseMatrixTest.java; backend/target/surefire-reports/TEST-*.xml.')

    page()
    head('Tổng hợp DSA và chi phí')
    table(['Bước','DSA','Chi phí chính','Cách đơn giản để đối chiếu'],[
        ['I1','Sort + cấp ID + chia lô','O(N log N) + tách từ','Nạp tùy thứ tự làm sai bất biến posting'],
        ['I2-I3','NFC, Trie, DP','O(s+mL), L=4','Chọn từ dài nhất tại mỗi vị trí'],
        ['I4','Map, posting, binary search','Dựng O(T) kỳ vọng; tra O(log df)','Quét mọi posting để lấy tf'],
        ['I5','Chỉ mục vị trí theo trường','Theo tổng âm tiết và vị trí','Quét body cho từng phrase'],
        ['I6','Delta, VByte, offsets','O(P+Z)','Lưu mọi số bằng int32'],
        ['Q2-Q3','Union/intersection/difference','O(a+b) cho hai danh sách','So sánh từng cặp O(ab)'],
        ['Q4','Lọc thô + vị trí + binary search','Phụ thuộc số vị trí và ứng viên','Quét toàn văn toàn corpus'],
        ['Q5','Domain filter + nới truy vấn','O(C) URL và nhiều lần truy hồi','Bỏ toàn bộ ràng buộc khi rỗng'],
        ['Q6','LRU','O(1) trung bình mỗi thao tác cache','Tính lại mọi câu lặp'],
        ['R1-R3','TF/IDF, bão hòa, tier','Khoảng O(CFq log D) + metadata','Chấm bằng số lần xuất hiện thuần túy'],
        ['R4','CSR + power iteration','O(r(N+E)) sau khi dựng đồ thị','Ma trận đặc O(rN²)'],
        ['R6','MinHeap top-K','O(C log K + K log K)','Sort toàn bộ O(C log C)'],
        ['R7','Cửa sổ trượt','O(n) mỗi body được chọn','Đếm lại từng cửa sổ O(nw)'],
    ],[.10,.25,.30,.35],'Cận chi phí theo triển khai thực tế. Các bước I/O và cấu trúc phụ được phân tích riêng trong từng mục.')

    head('Hạn chế và hướng cải tiến')
    for s in [
        '<b>Độ chính xác từ vựng.</b> Từ điển và trọng số DP không hiểu ngữ nghĩa; alias bỏ dấu '
        'tạo va chạm. Cần bộ câu có nhãn để đánh giá tách từ, exact/fold và độ liên quan theo miền.',
        '<b>Ứng viên rộng.</b> Hợp âm tiết có thể giữ phần lớn corpus; mỗi ứng viên vẫn được chấm. '
        'Có thể khảo sát tối ưu truy hồi có bảo đảm không làm mất title khớp mạnh, thay vì cắt docId tùy ý.',
        '<b>Bộ nhớ và lưu trữ.</b> Snapshot JSON v4 là bản đầy đủ; nạp sẽ giải nén toàn posting. '
        'Hai lớp chỉ mục và hai namespace tăng RAM. Hướng cải tiến gồm định dạng nhị phân, đọc '
        'posting theo term và truyền ứng viên đã chấm trực tiếp vào heap để bỏ danh sách scored O(C).',
        '<b>Phrase và parser.</b> Parser không có Boolean grammar tổng quát. Phrase đi qua cả '
        'lọc thô theo term ghép và kiểm tra âm tiết; cần thêm dữ liệu nhập nhằng từ điển để kiểm tra '
        'nguy cơ lọc thô quá chặt. Nới mustTerms phải tiếp tục được giải thích bằng droppedTerms.',
        '<b>Cache và cập nhật đồng thời.</b> Cần phân biệt OR viết hoa với từ “or” trong khóa cache. '
        'Có thể đóng gói index, scorer, PageRank và cache thành một đối tượng trạng thái để hoán đổi '
        'nguyên tử khi reindex, thay vì chỉ chụp từng tham chiếu riêng.',
        '<b>Chất lượng corpus.</b> Trường thiếu, nội dung menu/sidebar và lịch crawl làm sai lệch '
        'relevance, snippet và độ mới. Ngày crawl không thay cho ngày xuất bản; đồ thị cục bộ không '
        'đại diện toàn web. Cần đo sau khi làm sạch dữ liệu, không quy mọi lỗi cho scorer.',
        '<b>Phân trang.</b> Trang sâu làm K tăng và tạo snippet cho cả phần đứng trước trang cần '
        'trả. Có thể chỉ sinh snippet sau khi cắt trang và khảo sát phân trang bằng khóa thứ tự ổn định.',
        '<b>Đánh giá.</b> Unit test chứng minh các bất biến và hồi quy được chọn, không chứng minh '
        'chất lượng tìm kiếm tổng quát. Cần bộ relevance judgment, nDCG@K/MRR, latency p50/p95 '
        'và peak RAM trên cấu hình máy được ghi rõ.',
    ]: p(s)

    head('Tuyên bố sử dụng AI',2)
    p('AI được sử dụng để hỗ trợ đọc mã nguồn, tổng hợp cấu trúc, soạn bản thảo, tạo mã giả và '
      'dàn trang báo cáo. Công thức và mô tả luồng được đối chiếu với các lớp Java được dẫn; '
      'số liệu corpus được đọc từ file hiện có; ví dụ số học tự tạo được phân biệt với bản chụp '
      'HTTP lưu sẵn. Báo cáo không thay thế việc người thực hiện tự hiểu, giải thích và chịu '
      'trách nhiệm về phần nộp của mình.')

    head('Tài liệu và bằng chứng tham chiếu',2)
    for s in [
        '[1] Mã nguồn CocCoc-Plus, backend/src/main/java/com/vnsearch/index/, query/, ranking/, '
        'service/ và datastructure/, trạng thái workspace kiểm tra ngày 08/12/2026.',
        '[2] backend/src/main/resources/application.properties và backend/src/test/java/com/vnsearch/, '
        'cấu hình, kiểm thử và các bất biến liên quan.',
        '[3] backend/data/crawled-multi.json và backend/data/index.json, số liệu kiểm tra ngày 08/12/2026. '
        'output/pdf/report-evidence.json lưu số liệu tổng hợp phục vụ biên soạn.',
        '[4] docs/search-debug/api-after.json và api-after-full.json.gz, bản chụp HTTP ngày 07/12/2026; '
        'runtime-verification.json và REPORT.md mô tả kiểm chứng lưu sẵn.',
        '[5] docs/newest/Crawl-Data.pdf, mẫu cấu trúc và trình bày, tác giả Lê Anh Kiệt, tháng 12/2026.',
        '[6] scripts/build-index-query-ranking-report.py, nguồn biên soạn và dàn trang; '
        'output/pdf/report-verification.json, kết quả kiểm tra phục vụ bản báo cáo này.',
    ]: p(s,'small')

    page()
    head('Phụ lục A. Trích đoạn mã nguồn')
    p('Các listing sau được trích trực tiếp từ workspace khi tạo PDF, giữ số dòng thật trong file. '
      'Chỉ bỏ các dòng trống và chú thích một dòng đứng riêng để tiết kiệm chỗ; không thay đổi '
      'biểu thức Java. Nếu phương thức dài, chỉ trích phần cốt lõi và ghi rõ phạm vi dòng. '
      'Mã giả trong phần chính dùng để giải thích; listing là mã triển khai để đối chiếu.')
    listings = [
        ('A1','service/IndexBuilder.java','public InvertedIndex build(',31),
        ('A2','index/MaxWeightSegmenter.java','public int[] segment(',43),
        ('A3','index/InvertedIndex.java','Map<String, List<Integer>> positionsByTerm',30),
        ('A4','index/FieldIndex.java','public void add(',24),
        ('A5','index/VByteCodec.java','private static void writeVInt(',8),
        ('A6','query/QueryParser.java','public QueryNode buildAst(',32),
        ('A7','query/CandidateResolver.java','public static ResolvedQuery resolve(SearchIndex index, QueryParser.ParsedQuery parsed,',27),
        ('A8','query/PostingListMerger.java','public static List<Integer> intersect(',25),
        ('A9','index/FieldIndex.java','public boolean matchesPhrase(',28),
        ('A10','ranking/BM25FScorer.java','public Breakdown explain(',31),
        ('A11','ranking/BM25FScorer.java','private static int tier(',12),
        ('A12','ranking/PageRankService.java','double[] pr = new double[n]',37),
        ('A13','datastructure/MinHeap.java','public static <T> List<T> topK(',39),
        ('A14','ranking/SnippetBuilder.java','private int findBestWindow(',24),
    ]
    for label,file,needle,limit in listings:
        lines = (SRC/file).read_text(encoding='utf-8').splitlines()
        start = next(i for i,line in enumerate(lines) if needle in line)
        end = min(len(lines), start+limit)
        if needle.startswith(('public ', 'private ')):
            depth = 0
            opened = False
            for i in range(start, end):
                line = lines[i].split('//',1)[0]
                depth += line.count('{') - line.count('}')
                opened = opened or '{' in line
                if opened and depth == 0:
                    end = i+1
                    break
        selected = [(i+1,line) for i,line in enumerate(lines[start:end],start)
                    if line.strip() and not line.strip().startswith('//')]
        begin = len(story)
        head(f'Listing {label}. {file}',2)
        p(f'Dòng {start+1} đến {end} trong file gốc; trích phần liên quan.', 'source')
        code('\n'.join(f'{n:>4}  {line}' for n,line in selected))
        listing = story[begin:]
        del story[begin:]
        story.append(KeepTogether(listing))

    doc = ReportDoc(str(PDF),pagesize=A4,leftMargin=50,rightMargin=50,
                    topMargin=53,bottomMargin=45,title='Index, Query và Ranking của CocCoc Plus',
                    author='Lê Anh Kiệt',subject='Báo cáo kỹ thuật Cấu trúc dữ liệu và giải thuật')
    frame = Frame(50,45,CW,H-98,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id='cover',frames=[frame],onPage=cover_page),
        PageTemplate(id='body',frames=[frame],onPage=body_page),
    ])
    doc.multiBuild(story)
    css = '''body{font-family:"Times New Roman",serif;max-width:850px;margin:48px auto;
    padding:0 28px;font-size:17px;line-height:1.55;color:#111}header{text-align:center;padding:50px 0}
    h1{font-size:27px;margin-top:2em}h2{font-size:21px;margin-top:1.5em}p{text-align:justify}
    table{width:100%;border-collapse:collapse;font-size:15px;margin:12px 0 24px}
    th,td{text-align:left;vertical-align:top;padding:8px;border-bottom:1px solid #ccc}th{background:#eee}
    pre,.formula{font-family:Consolas,monospace;font-size:13px;line-height:1.55;white-space:pre-wrap}
    pre{background:#f5f5f5;padding:14px;overflow-wrap:anywhere}.formula{text-align:center}
    .source,.small{font-size:14px;color:#555}.pipeline>div{text-align:center;background:#eaf4f8;
    border:1px solid #006b94;border-radius:5px;padding:12px;margin:8px auto;max-width:620px}
    .pipeline>div+div:before{content:"↓";display:block;margin-top:-10px}
    @media print{body{margin:0;max-width:none;font-size:11pt}.pagebreak{break-before:page}
    h1,h2{break-after:avoid}pre,tr{break-inside:avoid}@page{size:A4;margin:20mm}}'''
    HTML.write_text('<!doctype html><html lang="vi"><meta charset="utf-8"><title>Index, Query và Ranking</title>'
                    '<style>'+css+'</style><body>'+''.join(web)+'</body></html>', encoding='utf-8')
    shutil.copy2(PDF,ROOT/'docs/newest/Index-Query-Ranking.pdf')
    shutil.copy2(HTML,ROOT/'docs/newest/Index-Query-Ranking.html')
    (OUT/'report-verification.json').write_text(json.dumps(tests,ensure_ascii=False,indent=2),encoding='utf-8')
    for filename in ['report-tests.log', 'report-evidence.json']:
        if (TMP/filename).exists():
            shutil.copy2(TMP/filename,OUT/filename)
    print(json.dumps({'pdf':str(PDF),'pages':len(PdfReader(PDF).pages),'tests':tests['tests']},ensure_ascii=True))

def collect_tests():
    groups = {}
    totals = Counter()
    for path in sorted((ROOT/'backend/target/surefire-reports').glob('TEST-*.xml')):
        suite = ET.parse(path).getroot()
        for case in suite.findall('.//testcase'):
            name = case.get('classname','')
            if name.startswith('com.vnsearch.index.'):
                group = 'Index'
            elif name.startswith('com.vnsearch.query.'):
                group = 'Query và AST'
            elif name.startswith('com.vnsearch.ranking.'):
                group = 'Ranking'
            elif name.startswith('com.vnsearch.datastructure.MinHeapTest'):
                group = 'MinHeap'
            elif name.startswith('com.vnsearch.datastructure.SparseMatrixTest'):
                group = 'SparseMatrix'
            else:
                continue
            counts = groups.setdefault(group,Counter())
            for key,value in [('tests',1),('failures',int(case.find('failure') is not None)),
                              ('errors',int(case.find('error') is not None)),
                              ('skipped',int(case.find('skipped') is not None))]:
                counts[key] += value
                totals[key] += value
    log_path = TMP/'report-tests.log' if (TMP/'report-tests.log').exists() else OUT/'report-tests.log'
    log = log_path.read_text(encoding='utf-8-sig',errors='replace')
    if 'BUILD SUCCESS' not in log or totals['failures'] or totals['errors']:
        raise RuntimeError('Expected successful Maven run with zero failing selected tests')
    return dict(totals,groups={k:dict(v) for k,v in groups.items()},
                executedDate='2026-12-08',mavenBuildSuccess=True)

if __name__ == '__main__':
    write_report()
