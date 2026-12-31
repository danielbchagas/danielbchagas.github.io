"""Gera um currículo de uma página a partir do conteúdo público de index.html."""
from pathlib import Path
from xml.etree import ElementTree as ET
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

# Os períodos de trabalho aparecem apenas no PDF, associados ao id de cada empresa.
PDF_PERIODS = {
    'aguia-branca': 'jul. 2026 – atual',
    'localiza': 'ago. 2025 – jul. 2026',
    'ntt-data': 'set. 2024 – ago. 2025',
    'lg-lugar-de-gente': 'jul. 2023 – ago. 2024',
    'vetta': 'set. 2021 – fev. 2023',
    'runtalent': 'set. 2020 – set. 2021',
    'globalsys': 'jul. 2019 – ago. 2020',
    'vixteam': 'out. 2018 – jul. 2019',
}

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / 'index.html').read_text(encoding='utf-8')
main = ET.fromstring('<main>' + html.split('<main>', 1)[1].split('</main>', 1)[0] + '</main>')
w, h = A4
left, right = 35, w - 35
ink, accent, gray = '#181c26', '#ad3a0d', '#414954'
pdf = Canvas(str(ROOT / 'Daniel-Chagas-CV.pdf'), pagesize=A4, invariant=True)
pdf.setTitle('Daniel Chagas | Tech Lead .NET')
pdf.setAuthor('Daniel Chagas')
pdf.setSubject('Arquitetura de soluções, sistemas distribuídos e liderança técnica')

def label(x, y, text, size=10, color=ink, bold=False, align_right=False, href=None):
    face = 'Helvetica-Bold' if bold else 'Helvetica'
    length = stringWidth(text, face, size)
    if align_right:
        x -= length
    if x + length > right + .05 or x < left - .05 or y < 22:
        raise ValueError('Conteúdo fora da margem. Revise a diagramação: ' + text)
    pdf.setFont(face, size)
    pdf.setFillColor(color)
    pdf.drawString(x, y, text)
    if href:
        pdf.linkURL(href, (x, y - 2, x + length, y + size), relative=0, thickness=0)
    return x + length

def paragraph(y, text, size=10.3, leading=13.4):
    line = ''
    for word in text.split():
        new = (line + ' ' + word).strip()
        if stringWidth(new, 'Helvetica', size) > right - left:
            label(left, y, line, size, gray)
            y -= leading
            line = word
        else:
            line = new
    if line:
        label(left, y, line, size, gray)
    return y - leading

def heading(y, text):
    end = label(left, y, text.upper(), 10.2, accent, True)
    pdf.setStrokeColor('#ccd1d9')
    pdf.setLineWidth(.55)
    pdf.line(end + 9, y + 3, right, y + 3)
    return y - 18

def plain(el):
    return ' '.join(''.join(el.itertext()).split())

profile = main.find('section')
pdf.setFillColor('#f16a34')
pdf.rect(left, h-28, 48, 4, stroke=0, fill=1)
label(left, h-59, profile.find('div/div/h1').text, 26, ink, True)
label(right, h-56, profile.findtext('.//div[@class="place"]/span'), 10, gray, align_right=True)
label(left, h-79, '  |  '.join(c.text for c in profile.find('.//p[@class="role"]')), 13, accent, True)
x = left
for el in profile.findall('.//a'):
    url = el.get('href')
    x = label(x, h-96, url.split('://')[1].removeprefix('www.').rstrip('/'), 10, gray, href=url) + 19
label(right, h-96, 'danielbchagas.github.io', 10, accent, align_right=True, href='https://danielbchagas.github.io/')
y = paragraph(h-116, profile.findtext('.//p[@class="bio"]'))
y = heading(y-10, 'Experiência profissional')
for job in main.findall('.//details[@class="job"]'):
    org = job.findtext('.//h3')
    role = job.findtext('.//h4')
    end = label(left, y, org, 11, ink, True)
    end = label(end+6, y, '|  ' + role, 10.25, ink)
    period = PDF_PERIODS[job.get('id')]
    if right - stringWidth(period, 'Helvetica', 9.5) < end + 8:
        raise ValueError('Cargo ou empresa muito longos: ' + org)
    label(right, y, period, 9.5, gray, align_right=True)
    y = paragraph(y-15, job.findtext('./div/p'))
    if period.endswith('atual'):
        y = paragraph(y-1, job.findtext('./div/p[2]'))
    y -= 8.5
project = main.find('.//article[@class="project"]')
y = heading(y-3, 'Projeto de código aberto')
label(left, y, project.findtext('.//h3'), 11, ink, True)
label(right, y, 'Ver no GitHub', 10, accent, align_right=True, href=project.find('.//a').get('href'))
y = paragraph(y-14, project.findtext('.//p'))
y = heading(y-9, 'Competências técnicas')
skills, labelled = [], []
for group in main.findall('.//div[@class="skill"]'):
    items = [plain(el) for el in group.findall('p/span')]
    for description in group.findall('dl/div/dd'):
        note = description.get('data-cv-note')
        items.append(plain(description) + (f' ({note})' if note else ''))
    if not items:
        continue
    if group.get('data-cv-label') == 'true':
        labelled.append(plain(group.find('h3')) + ' – ' + ' • '.join(items))
    else:
        skills.extend(items)

# Mantém as áreas e suas ferramentas juntas na mesma linha quando possível.
line = ''
for item in skills + labelled:
    new = f'{line}  •  {item}' if line else item
    if line and stringWidth(new, 'Helvetica', 10) > right - left:
        y = paragraph(y, line, size=10, leading=13.3)
        line = item
    else:
        line = new
if line:
    y = paragraph(y, line, size=10, leading=13.3)
y = heading(y-9, 'Formação e certificações')
for item in main.findall('.//div[@class="credential"]'):
    end = label(left, y, item.findtext('h3'), 10.5, ink, True)
    label(end+6, y, '|  ' + item.findtext('p'), 10.2, gray)
    label(right, y, item.findtext('time'), 10, gray, align_right=True)
    y -= 17
print('Margem final em pontos:', round(y+17))
pdf.showPage()
pdf.save()
