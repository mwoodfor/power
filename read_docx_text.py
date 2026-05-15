from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET

folder = Path(r'c:\Users\mwood\Documents\SUPD')
for p in sorted(folder.glob('*.docx')):
    print('FILE:', p.name)
    with zipfile.ZipFile(p, 'r') as z:
        xml = z.read('word/document.xml')
    root = ET.fromstring(xml)
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    para_num = 0
    for para in root.findall('.//w:p', ns):
        texts = [t.text for t in para.findall('.//w:t', ns) if t.text]
        line = ''.join(texts).strip()
        if line:
            para_num += 1
            print(f'{para_num}: {line}')
    print('-' * 40)
