# -*- coding: utf-8 -*-
import sys, os, re
sys.stdout.reconfigure(encoding='utf-8')
from html.parser import HTMLParser

# ── HTML → plain text ──────────────────────────────────────────────────────
class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.in_skip = False
        self.in_h = False
        self.SKIP = {'style', 'script', 'head'}
        self.HEADS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6'}

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.in_skip = True
        if tag in self.HEADS:
            self.parts.append('\n\n### ')
            self.in_h = True
        elif tag == 'p':
            self.parts.append('\n\n')
        elif tag == 'br':
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.in_skip = False
        if tag in self.HEADS:
            self.parts.append('\n')
            self.in_h = False

    def handle_data(self, data):
        if not self.in_skip:
            self.parts.append(data)

def html_to_text(path):
    with open(path, encoding='utf-8') as f:
        raw = f.read()
    p = TextExtractor()
    p.feed(raw)
    text = ''.join(p.parts)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def count_cn(text):
    return len(re.sub(r'\s', '', text))

# ── 目录结构 ─────────────────────────────────────────────────────────────────
TOC = [
    (1,  '译者序', 'Gan_Fa_split_002.html', 1, None),
    (2,  '中文版序', 'Gan_Fa_split_003.html', 1, None),
    (3,  '前言', 'Gan_Fa_split_004.html', 1, None),
    (4,  '第1章　磨炼灵魂，提升心志：为什么要工作', 'Gan_Fa_split_005.html', 1, None),
    (5,  '我们为什么而工作', 'Gan_Fa_split_006.html', 2, '第1章'),
    (6,  '工作造就人格', 'Gan_Fa_split_007.html', 2, '第1章'),
    (7,  '"极度"认真地工作能扭转人生', 'Gan_Fa_split_008.html', 2, '第1章'),
    (8,  '那些智慧迸发的瞬间', 'Gan_Fa_split_009.html', 2, '第1章'),
    (9,  '乍看的不幸，实际上是幸事', 'Gan_Fa_split_010.html', 2, '第1章'),
    (10, '努力工作的彼岸是美好人生', 'Gan_Fa_split_011.html', 2, '第1章'),
    (11, '坚持"愚直地、认真地、诚实地"工作', 'Gan_Fa_split_012.html', 2, '第1章'),
    (12, '要每天反省', 'Gan_Fa_split_013.html', 2, '第1章'),
    (13, '第2章　让自己喜欢上所从事的工作：如何投入工作', 'Gan_Fa_split_014.html', 1, None),
    (14, '改变"心态"', 'Gan_Fa_split_015.html', 2, '第2章'),
    (15, '"迷恋"工作', 'Gan_Fa_split_016.html', 2, '第2章'),
    (16, '感动给人注入新的动力', 'Gan_Fa_split_017.html', 2, '第2章'),
    (17, '"抱着产品睡"', 'Gan_Fa_split_018.html', 2, '第2章'),
    (18, '倾听"产品的哭泣声"', 'Gan_Fa_split_019.html', 2, '第2章'),
    (19, '成为"自燃型"的人', 'Gan_Fa_split_020.html', 2, '第2章'),
    (20, '勇于在"旋涡中心"工作', 'Gan_Fa_split_021.html', 2, '第2章'),
    (21, '第3章　以"高目标"为动力：持续付出不亚于任何人的努力', 'Gan_Fa_split_022.html', 1, None),
    (22, '不断树立"高目标"', 'Gan_Fa_split_023.html', 2, '第3章'),
    (23, '首先"必须得想"', 'Gan_Fa_split_024.html', 2, '第3章'),
    (24, '把愿望渗透到"潜意识"', 'Gan_Fa_split_025.html', 2, '第3章'),
    (25, '当你竭尽全力时，神灵将会现身', 'Gan_Fa_split_026.html', 2, '第3章'),
    (26, '付出"不亚于任何人的努力"乃是自然的机理', 'Gan_Fa_split_027.html', 2, '第3章'),
    (27, '第4章　持续就是力量：抓紧今天这一天', 'Gan_Fa_split_028.html', 1, None),
    (28, '持续的力量能将"平凡"变为"非凡"', 'Gan_Fa_split_029.html', 2, '第4章'),
    (29, '比昨天更进一步', 'Gan_Fa_split_030.html', 2, '第4章'),
    (30, '全力过好今天这一天', 'Gan_Fa_split_031.html', 2, '第4章'),
    (31, '能力要用"将来进行时"', 'Gan_Fa_split_032.html', 2, '第4章'),
    (32, '将"不可能"变为"可能"', 'Gan_Fa_split_033.html', 2, '第4章'),
    (33, '"已经不行了"的时候才是真正的开始', 'Gan_Fa_split_034.html', 2, '第4章'),
    (34, '苦难和成功都是考验', 'Gan_Fa_split_035.html', 2, '第4章'),
    (35, '不要有感性的烦恼', 'Gan_Fa_split_036.html', 2, '第4章'),
    (36, '哪怕险峻高山，也要垂直攀登', 'Gan_Fa_split_037.html', 2, '第4章'),
    (37, '第5章　追求"完美主义"：怎样才能出色工作', 'Gan_Fa_split_038.html', 1, None),
    (38, '出色的工作产生于"完美主义"', 'Gan_Fa_split_039.html', 2, '第5章'),
    (39, '橡皮绝对擦不掉的错误', 'Gan_Fa_split_040.html', 2, '第5章'),
    (40, '最重要的是"注重细节"', 'Gan_Fa_split_041.html', 2, '第5章'),
    (41, '事先"看见完成时的状态"就定能成功', 'Gan_Fa_split_042.html', 2, '第5章'),
    (42, '抓住一切机会磨炼"敏锐度"', 'Gan_Fa_split_043.html', 2, '第5章'),
    (43, '不是"最佳"，而是"完美"', 'Gan_Fa_split_044.html', 2, '第5章'),
    (44, '第6章　"创造性"地工作：每天都要钻研创新', 'Gan_Fa_split_045.html', 1, None),
    (45, '敢于走"别人没走过的路"', 'Gan_Fa_split_046.html', 2, '第6章'),
    (46, '"扫地"改变人生', 'Gan_Fa_split_047.html', 2, '第6章'),
    (47, '外行的长处是可以自由发想', 'Gan_Fa_split_048.html', 2, '第6章'),
    (48, '既然定了计划，就一定要实现', 'Gan_Fa_split_049.html', 2, '第6章'),
    (49, '乐观构思、悲观计划、乐观实行', 'Gan_Fa_split_050.html', 2, '第6章'),
    (50, '将创造发明导向成功的"正确的地图"', 'Gan_Fa_split_051.html', 2, '第6章'),
    (51, '结语　人生·工作的结果=思维方式×热情×能力', 'Gan_Fa_split_052.html', 1, None),
    (52, '做人的"正确的思维方式"', 'Gan_Fa_split_053.html', 2, '结语'),
    (53, '附录　干法：经营者应该怎样工作', 'Gan_Fa_split_054.html', 1, None),
    (54, '关于盛和塾', 'Gan_Fa_split_055.html', 1, None),
]

SLUG = {
    1:  'yizhexu',
    2:  'zhongwenban-xu',
    3:  'qianyan',
    4:  'ch01-intro',
    5:  'ch01-01-why-work',
    6:  'ch01-02-work-shapes-character',
    7:  'ch01-03-extreme-sincerity',
    8:  'ch01-04-wisdom-moments',
    9:  'ch01-05-misfortune-is-fortune',
    10: 'ch01-06-hard-work-beautiful-life',
    11: 'ch01-07-honest-earnest-work',
    12: 'ch01-08-daily-reflection',
    13: 'ch02-intro',
    14: 'ch02-01-change-mindset',
    15: 'ch02-02-fall-in-love-with-work',
    16: 'ch02-03-emotion-drives',
    17: 'ch02-04-sleep-with-products',
    18: 'ch02-05-hear-products-cry',
    19: 'ch02-06-self-combustion',
    20: 'ch02-07-vortex-center',
    21: 'ch03-intro',
    22: 'ch03-01-high-goals',
    23: 'ch03-02-must-think',
    24: 'ch03-03-penetrate-subconscious',
    25: 'ch03-04-god-appears',
    26: 'ch03-05-unmatched-effort',
    27: 'ch04-intro',
    28: 'ch04-01-ordinary-to-extraordinary',
    29: 'ch04-02-one-step-further',
    30: 'ch04-03-live-today-fully',
    31: 'ch04-04-future-progressive',
    32: 'ch04-05-impossible-to-possible',
    33: 'ch04-06-real-start',
    34: 'ch04-07-hardship-and-success',
    35: 'ch04-08-no-emotional-worries',
    36: 'ch04-09-vertical-climb',
    37: 'ch05-intro',
    38: 'ch05-01-perfectionism',
    39: 'ch05-02-indelible-mistakes',
    40: 'ch05-03-attention-to-detail',
    41: 'ch05-04-visualize-completion',
    42: 'ch05-05-sharpen-sensitivity',
    43: 'ch05-06-not-best-but-perfect',
    44: 'ch06-intro',
    45: 'ch06-01-untrodden-path',
    46: 'ch06-02-sweeping-changes-life',
    47: 'ch06-03-outsider-advantage',
    48: 'ch06-04-must-achieve-plan',
    49: 'ch06-05-optimistic-plan-execute',
    50: 'ch06-06-correct-map',
    51: 'jieyu-intro',
    52: 'jieyu-correct-mindset',
    53: 'appendix-manager-work',
    54: 'shenghesu',
}

base = 'epub_extracted/contents'
os.makedirs('raw', exist_ok=True)

rows = []
for (order, title, src, level, parent) in TOC:
    path = os.path.join(base, src)
    text = html_to_text(path)
    chars = count_cn(text)
    slug = SLUG[order]
    fname = f'{order:02d}-{slug}.md'
    rows.append((order, title, level, chars, slug, fname, text))

# ── 打印字数表 ──────────────────────────────────────────────────────────────
print('序号  字数    标题')
print('─' * 60)
for (order, title, level, chars, slug, fname, text) in rows:
    indent = '  ' * (level - 1)
    print(f'{order:2d}  {chars:6d}字  {indent}{title}')

total = sum(r[3] for r in rows)
print(f'\n全书合计：{total} 字')

# ── 写 raw/*.md ──────────────────────────────────────────────────────────────
for (order, title, level, chars, slug, fname, text) in rows:
    md_path = os.path.join('raw', fname)
    # 去掉文本最顶部的书名行（固定是"干法"）
    clean = re.sub(r'^干法\s*\n+', '', text)
    # 以章节标题作为一级标题
    md_content = f'# {title}\n\n{clean}\n'
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_content)

print(f'\n已写入 {len(rows)} 个 markdown 文件到 raw/')

# ── 输出供 CLAUDE.md 使用的结构表（JSON 风格） ──────────────────────────────
print('\n=== STRUCTURE_DATA ===')
for (order, title, level, chars, slug, fname, text) in rows:
    print(f'{order}|{level}|{chars}|{slug}|{fname}|{title}')
print('=== END ===')
