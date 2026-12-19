"""Build the editable PowerPoint starter. Requires python-pptx and Pillow."""
import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from PIL import ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Emu, Pt


# Design coordinates match the 1200 x 675 HTML canvas.
WIDTH, HEIGHT = 1200, 675
BLUE, BLACK, WHITE, GRAY = '3333B2', '000000', 'FFFFFF', '808080'
SANS, SERIF = 'Libertinus Sans', 'Linux Libertine O'
FONTS = Path(__file__).with_name('fonts')
TITLE = 'Report title'
AUTHOR = 'Presenter'
DATE = 'Date'


def px(value):
    return Emu(round(value * 9525))


def solid(fill, color):
    fill.solid()
    fill.fore_color.rgb = RGBColor.from_string(color)


def shape(slide, kind, x, y, w, h, color):
    obj = slide.shapes.add_shape(kind, px(x), px(y), px(w), px(h))
    # All shapes get their fill, line and effects here.
    obj._element.remove(obj._element.find(qn("p:style")))
    obj.shadow.inherit = False
    obj.line.fill.background()
    if color:
        solid(obj.fill, color)
    else:
        obj.fill.background()
    return obj


def set_text(obj, value, size, family=SANS, bold=False, color=BLACK, align=PP_ALIGN.LEFT):
    frame = obj.text_frame
    frame.clear()
    frame.auto_size = MSO_AUTO_SIZE.NONE
    frame.word_wrap = True
    frame.margin_top = frame.margin_bottom = frame.margin_left = frame.margin_right = 0
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.text = value
    for p in frame.paragraphs:
        p.alignment = align
        p.font.name = family
        p.font.size = Pt(size * .75)
        p.font.bold = bold
        p.font.color.rgb = RGBColor.from_string(color)
    return frame


def text(slide, value, x, y, w, h, size, **style):
    obj = slide.shapes.add_textbox(px(x), px(y), px(w), px(h))
    set_text(obj, value, size, **style)
    return obj


def line_count(value, font, width):
    lines = 0
    for paragraph in value.split('\n'):
        line = ''
        lines += 1
        for word in paragraph.split():
            candidate = (line + ' ' + word).strip()
            if line and font.getlength(candidate) > width:
                lines += 1
                line = word
            else:
                line = candidate
    return lines


def navigation(frames):
    groups = {}
    for index, frame in enumerate(frames, start=1):
        slots = groups.setdefault(frame.section, [])
        column = len(slots) % 12
        if column and frames[slots[-1] - 1].subsection != frame.subsection:
            slots.append(None if column == 11 else '|')
        slots.append(index)
    return groups


def draw_navigation(slide, current, slides, frames, groups, nav_height):
    shape(slide, MSO_SHAPE.RECTANGLE, 0, 0, WIDTH, nav_height, BLACK)
    label_font = ImageFont.truetype(str(FONTS / 'LibertinusSans-Bold.otf'), 16)
    widths = [max(label_font.getlength(name) + 2, min(len(slots), 12) * 10)
              for name, slots in groups.items()]
    space = WIDTH - 46 - sum(widths)
    if space < 0:
        raise ValueError('Shorten the section labels to fit the headline.')
    gap = space / max(1, len(groups) - 1)
    x = 23
    for (name, slots), width in zip(groups.items(), widths):
        active = current and frames[current - 1].section == name
        label = text(slide, name, x, 7, width, 23, 16, bold=True, color='FF0000' if active else GRAY)
        label.text_frame.word_wrap = False
        label.click_action.target_slide = slides[slots[0]]
        for i, slot in enumerate(slots):
            left, top = x + 2 + i % 12 * 10, 30 + i // 12 * 10
            if slot is None:
                continue
            if slot == '|':
                shape(slide, MSO_SHAPE.RECTANGLE, left + 3, top, 1, 8, GRAY)
                continue
            near = active and frames[slot - 1].subsection == frames[current - 1].subsection
            dot = shape(slide, MSO_SHAPE.OVAL, left, top, 8, 8, WHITE if slot == current else BLACK)
            dot.line.color.rgb = RGBColor.from_string(WHITE if near else GRAY)
            dot.line.width = px(1)
            dot.click_action.target_slide = slides[slot]
        x += width + gap


def cover(slide, nav_height, title_font):
    lines = line_count(TITLE, title_font, 1036)
    height = 102 + (lines - 1) * 43
    top = 180 + (nav_height - 48) / 2 - (height - 102) / 2
    panel = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 64, top, 1072, height, BLUE)
    panel.adjustments[0] = 11 / height
    effects = panel._element.spPr.find(qn('a:effectLst'))
    effects.append(parse_xml(f'<a:outerShdw {nsdecls("a")} blurRad="47625" dist="76200" dir="2700000">'
                             '<a:srgbClr val="000000"><a:alpha val="40000"/></a:srgbClr></a:outerShdw>'))
    set_text(panel, TITLE, 38, SERIF, True, WHITE, PP_ALIGN.CENTER)
    text(slide, AUTHOR, 75, top + height + 41, 1050, 48, 29, align=PP_ALIGN.CENTER)
    text(slide, DATE, 75, top + height + 158, 1050, 48, 29, align=PP_ALIGN.CENTER)


def content_top(header_bottom, height):
    # Beamer's default frame glue has a 1 to 1.5 stretch ratio.
    return header_bottom + .4 * (630 - header_bottom - height)


def bullet_slide(slide, header_bottom):
    items = [
        'First point.',
        'Second point.',
        'Third point.',
    ]
    font = ImageFont.truetype(str(FONTS / 'LibertinusSans-Regular.otf'), 29)
    height = sum(36 * line_count(item, font, 992) for item in items) + 8 * (len(items) - 1)
    top = content_top(header_bottom, height) + 7
    obj = text(slide, '\n'.join(items), 75, top, 1050, height, 29)
    for p in obj.text_frame.paragraphs:
        p.line_spacing = Pt(27)
        p.space_before = Pt(0)
        p.space_after = Pt(6)
        prop = p._p.get_or_add_pPr()
        prop.set('marL', str(px(58)))
        prop.set('indent', str(-px(27)))
        # PowerPoint keeps the bullet and hanging indent when the user adds a line.
        namespace = nsdecls('a')
        for element in (f'<a:buClr {namespace}><a:srgbClr val="{BLUE}"/></a:buClr>',
                        f'<a:buSzPct {namespace} val="50000"/>',
                        f'<a:buChar {namespace} char="●"/>'):
            prop.insert_element_before(parse_xml(element), 'a:defRPr')


def interval_slide(slide, header_bottom):
    top = content_top(header_bottom, 119)
    shape(slide, MSO_SHAPE.RECTANGLE, 300, top + 57, 600, 2, BLACK)
    for x, label in [(300, 'a'), (600, 'm'), (900, 'b')]:
        shape(slide, MSO_SHAPE.OVAL, x - 6, top + 52, 12, 12, BLUE)
        obj = text(slide, label, x - 28, top + 3, 56, 40, 29, align=PP_ALIGN.CENTER)
        obj.text_frame.paragraphs[0].font.italic = True
    caption = text(slide, 'Example relation ', 75, top + 81, 1050, 40, 26, align=PP_ALIGN.CENTER)
    paragraph = caption.text_frame.paragraphs[0]
    # Editable inline runs also display in viewers without an equation engine.
    for value in ('m', ' = (', 'a', ' + ', 'b', ')/2.'):
        run = paragraph.add_run()
        run.text = value
        run.font.italic = value in ('m', 'a', 'b')


@dataclass
class Frame:
    section: str
    subsection: str
    title: str
    draw: Callable


def build(path):
    frames = [
        Frame('Method', 'Construction', 'Example list', bullet_slide),
        Frame('Geometry', 'Interval', 'Example figure', interval_slide),
    ]
    deck = Presentation()
    deck.slide_width, deck.slide_height = px(WIDTH), px(HEIGHT)
    deck.core_properties.title = TITLE
    deck.core_properties.author = ''
    deck.core_properties.last_modified_by = ''
    slides = [deck.slides.add_slide(deck.slide_layouts[6]) for _ in range(1 + len(frames))]
    groups = navigation(frames)
    rows = max(((len(slots) + 11) // 12 for slots in groups.values()), default=1)
    nav_height = 48 + 10 * (rows - 1)
    title_font = ImageFont.truetype(str(FONTS / 'LinLibertine_RB.otf'), 38)
    for index, slide in enumerate(slides):
        solid(slide.background.fill, WHITE)
        draw_navigation(slide, index, slides, frames, groups, nav_height)
        if index == 0:
            cover(slide, nav_height, title_font)
        else:
            frame = frames[index - 1]
            height = 56 + 47 * (line_count(frame.title, title_font, WIDTH - 46) - 1)
            shape(slide, MSO_SHAPE.RECTANGLE, 0, nav_height, WIDTH, height, BLUE)
            for y, start, end, depth in [(nav_height - 8, BLACK, BLUE, 8),
                                         (nav_height + height, BLUE, WHITE, 6)]:
                fade = shape(slide, MSO_SHAPE.RECTANGLE, 0, y, WIDTH, depth, None)
                fade.fill.gradient()
                fade.fill.gradient_angle = 270
                for stop, color in zip(fade.fill.gradient_stops, (start, end)):
                    stop.color.rgb = RGBColor.from_string(color)
            text(slide, frame.title, 23, nav_height, WIDTH - 46, height, 38,
                 family=SERIF, bold=True, color=WHITE)
            frame.draw(slide, nav_height + height + 6)
        text(slide, f'{index + 1} / {len(slides)}', 75, 630, WIDTH - 107, 41, 32,
             bold=True, align=PP_ALIGN.RIGHT)
    deck.save(path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='Destination .pptx file')
    build(parser.parse_args().output)
