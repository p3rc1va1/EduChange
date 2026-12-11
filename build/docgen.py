"""Small helper around odfpy for producing clean, monochrome ODT documents."""
from odf.opendocument import OpenDocumentText
from odf.style import (Style, TextProperties, ParagraphProperties, TableColumnProperties,
                       TableCellProperties, TableProperties, PageLayout, PageLayoutProperties,
                       MasterPage, Header, Footer, TableRowProperties)
from odf.text import H, P, Span, PageNumber, PageCount, LineBreak
from odf.table import Table, TableColumn, TableRow, TableCell

FONT = "Liberation Serif"
SANS = "Liberation Sans"
BLACK = "#000000"
GREY = "#555555"
RULE = "0.5pt solid #000000"
THIN = "0.5pt solid #000000"


class Doc:
    def __init__(self, running_title):
        self.d = OpenDocumentText()
        self.running_title = running_title
        self._tcount = 0
        self._styles()

    # ------------------------------------------------------------------ styles
    def _ps(self, name, size="11pt", bold=False, italic=False, font=FONT, before="0cm",
            after="0.2cm", align="justify", color=BLACK, keep=False, indent=None,
            first=None, line="115%", auto=False, border=None, padding=None, caps=False,
            spacing=None, parent=None, extra_pp=None):
        s = Style(name=name, family="paragraph")
        tp = dict(fontsize=str(size), fontname=font, fontfamily=font, color=color,
                  fontsizeasian=str(size), fontsizecomplex=str(size))
        if bold:
            tp.update(fontweight="bold", fontweightasian="bold", fontweightcomplex="bold")
        if italic:
            tp.update(fontstyle="italic", fontstyleasian="italic")
        if caps:
            tp.update(texttransform="uppercase")
        if spacing:
            tp.update(letterspacing=spacing)
        pp = dict(margintop=before, marginbottom=after, textalign=align, lineheight=line)
        if keep:
            pp["keepwithnext"] = "always"
        if indent is not None:
            pp["marginleft"] = indent
        if first is not None:
            pp["textindent"] = first
        if border:
            pp["borderbottom"] = border
        if padding:
            pp["paddingbottom"] = padding
        if extra_pp:
            pp.update(extra_pp)
        s.addElement(ParagraphProperties(**pp))
        s.addElement(TextProperties(**tp))
        (self.d.automaticstyles if auto else self.d.styles).addElement(s)
        return s

    def _styles(self):
        d = self.d
        # fonts
        from odf.style import FontFace
        for f in (FONT, SANS):
            d.fontfacedecls.addElement(FontFace(name=f, fontfamily=f, fontfamilygeneric="roman" if f == FONT else "swiss", fontpitch="variable"))

        self.s_body = self._ps("Body", after="0.18cm")
        self.s_body_left = self._ps("BodyLeft", align="start", after="0.18cm")
        self.s_small = self._ps("Small", size="9pt", align="start", after="0.08cm", line="110%")
        self.s_small_i = self._ps("SmallItalic", size="9pt", italic=True, align="start", after="0.08cm", color=GREY)
        self.s_note = self._ps("Note", size="9.5pt", italic=True, align="justify", after="0.2cm", color=GREY)
        self.s_h1 = self._ps("H1", size="17pt", bold=True, font=SANS, before="0cm", after="0.3cm",
                             align="start", keep=True, border="1.2pt solid #000000", padding="0.12cm")
        self.s_h2 = self._ps("H2", size="12.5pt", bold=True, font=SANS, before="0.35cm", after="0.15cm",
                             align="start", keep=True)
        self.s_h3 = self._ps("H3", size="10.5pt", bold=True, font=SANS, before="0.2cm", after="0.08cm",
                             align="start", keep=True, caps=True, spacing="0.03cm")
        self.s_kicker = self._ps("Kicker", size="9pt", font=SANS, align="start", after="0.1cm", caps=True,
                                 spacing="0.05cm", color=GREY)
        self.s_bullet = self._ps("Bullet", indent="0.55cm", first="-0.4cm", after="0.1cm", align="start")
        self.s_bullet_s = self._ps("BulletSmall", size="9pt", indent="0.4cm", first="-0.3cm", after="0.04cm",
                                   align="start", line="108%")
        self.s_cell = self._ps("Cell", size="9.5pt", align="start", after="0.05cm", line="110%")
        self.s_cellb = self._ps("CellBold", size="9.5pt", bold=True, font=SANS, align="start", after="0.05cm")
        self.s_cellh = self._ps("CellHead", size="8.5pt", bold=True, font=SANS, align="start", after="0.02cm",
                                caps=True, spacing="0.02cm")
        self.s_celll = self._ps("CellLarge", size="11pt", align="start", after="0.05cm", line="118%")
        self.s_cellc = self._ps("CellCenter", size="9.5pt", align="center", after="0.05cm")
        self.s_quote = self._ps("Quote", size="10.5pt", italic=True, align="start", indent="0.6cm",
                                after="0.2cm", extra_pp=dict(borderleft="1.5pt solid #000000", paddingleft="0.3cm"))
        self.s_title = self._ps("TitleBig", size="30pt", bold=True, font=SANS, align="start", after="0.2cm", line="105%")
        self.s_subtitle = self._ps("SubTitle", size="14pt", font=SANS, align="start", after="0.15cm", color=GREY)
        self.s_header = self._ps("HeaderP", size="8.5pt", font=SANS, align="start", after="0cm", color=GREY,
                                 border="0.5pt solid #000000", padding="0.08cm")
        self.s_footer = self._ps("FooterP", size="8.5pt", font=SANS, align="end", after="0cm", color=GREY)

        # text spans
        self.t_bold = Style(name="TBold", family="text")
        self.t_bold.addElement(TextProperties(fontweight="bold", fontweightasian="bold"))
        self.t_it = Style(name="TItalic", family="text")
        self.t_it.addElement(TextProperties(fontstyle="italic"))
        d.styles.addElement(self.t_bold)
        d.styles.addElement(self.t_it)

        # page layouts
        for name, w, h in (("Portrait", "21cm", "29.7cm"), ("Landscape", "29.7cm", "21cm")):
            pl = PageLayout(name="PL" + name)
            pl.addElement(PageLayoutProperties(pagewidth=w, pageheight=h, printorientation=name.lower(),
                                               margintop="1.4cm", marginbottom="1.3cm",
                                               marginleft="2.1cm" if name == "Portrait" else "1.6cm",
                                               marginright="2.1cm" if name == "Portrait" else "1.6cm"))
            from odf.style import HeaderStyle, FooterStyle, HeaderFooterProperties
            hs = HeaderStyle()
            hs.addElement(HeaderFooterProperties(minheight="0.6cm", marginbottom="0.45cm"))
            fs = FooterStyle()
            fs.addElement(HeaderFooterProperties(minheight="0.5cm", margintop="0.35cm"))
            pl.addElement(hs)
            pl.addElement(fs)
            d.automaticstyles.addElement(pl)
            mp = MasterPage(name=name, pagelayoutname=pl)
            hd = Header()
            hp = P(stylename=self.s_header, text=self.running_title)
            hd.addElement(hp)
            ft = Footer()
            fp = P(stylename=self.s_footer, text="Page ")
            fp.addElement(PageNumber(selectpage="current", text="1"))
            fp.addText(" of ")
            fp.addElement(PageCount(text="1"))
            ft.addElement(fp)
            mp.addElement(hd)
            mp.addElement(ft)
            d.masterstyles.addElement(mp)
        # first page (cover) without header
        mp = MasterPage(name="Cover", pagelayoutname="PLPortrait")
        d.masterstyles.addElement(mp)

        # break styles that switch master page
        self.br = {}
        for name in ("Portrait", "Landscape", "Cover"):
            s = Style(name="Break" + name, family="paragraph", parentstylename=self.s_body, masterpagename=name)
            s.addElement(ParagraphProperties(margintop="0cm", marginbottom="0cm"))
            s.addElement(TextProperties(fontsize="2pt"))
            d.automaticstyles.addElement(s)
            self.br[name] = s
        s = Style(name="PageBreak", family="paragraph")
        s.addElement(ParagraphProperties(breakbefore="page", margintop="0cm", marginbottom="0cm"))
        s.addElement(TextProperties(fontsize="2pt"))
        d.automaticstyles.addElement(s)
        self.s_pb = s

    # --------------------------------------------------------------- content
    def rich(self, style, text):
        """Paragraph with **bold** and _italic_ inline markup."""
        p = P(stylename=style)
        self._fill(p, text)
        self.d.text.addElement(p)
        return p

    def _fill(self, p, text):
        import re
        parts = re.split(r"(\*\*.+?\*\*|__.+?__)", text)
        for part in parts:
            if not part:
                continue
            if part.startswith("**"):
                p.addElement(Span(stylename=self.t_bold, text=part[2:-2]))
            elif part.startswith("__"):
                p.addElement(Span(stylename=self.t_it, text=part[2:-2]))
            else:
                p.addText(part)

    def para(self, text, style=None):
        return self.rich(style or self.s_body, text)

    def h1(self, text):
        self.d.text.addElement(P(stylename=self.s_h1, text=text))

    def h2(self, text):
        self.d.text.addElement(P(stylename=self.s_h2, text=text))

    def h3(self, text):
        self.d.text.addElement(P(stylename=self.s_h3, text=text))

    def kicker(self, text):
        self.d.text.addElement(P(stylename=self.s_kicker, text=text))

    def bullets(self, items, small=False):
        for it in items:
            p = P(stylename=self.s_bullet_s if small else self.s_bullet)
            self._fill(p, "•\t" if False else "•  " + it)
            self.d.text.addElement(p)

    def note(self, text):
        self.rich(self.s_note, text)

    def quote(self, text):
        self.rich(self.s_quote, text)

    def page(self, orientation=None):
        """Start a new page; switching orientation uses a master-page break."""
        if orientation:
            self.d.text.addElement(P(stylename=self.br[orientation]))
        else:
            self.d.text.addElement(P(stylename=self.s_pb))

    # ----------------------------------------------------------------- tables
    def table(self, widths_cm, rows, header=True, shade_header=True, cell_styles=None,
              first_col_bold=False, padding="0.14cm", heights=None, valign="top", border=THIN,
              col_shade=None):
        """rows: list of rows; each cell = str | list[str] (paragraphs) | ("style", content).
        A cell may be a dict {text, span, style, shade}."""
        self._tcount += 1
        tn = f"T{self._tcount}"
        ts = Style(name=tn, family="table")
        ts.addElement(TableProperties(width=f"{sum(widths_cm):.2f}cm", align="left",
                                      margintop="0.1cm", marginbottom="0.3cm"))
        self.d.automaticstyles.addElement(ts)
        t = Table(name=tn, stylename=ts)
        for i, w in enumerate(widths_cm):
            cs = Style(name=f"{tn}C{i}", family="table-column")
            cs.addElement(TableColumnProperties(columnwidth=f"{w}cm"))
            self.d.automaticstyles.addElement(cs)
            t.addElement(TableColumn(stylename=cs))

        def cellstyle(shade, key):
            name = f"{tn}cell{key}"
            if name in self._cs_cache:
                return self._cs_cache[name]
            s = Style(name=name, family="table-cell")
            props = dict(border=border, padding=padding, verticalalign=valign)
            if shade:
                props["backgroundcolor"] = shade
            s.addElement(TableCellProperties(**props))
            self.d.automaticstyles.addElement(s)
            self._cs_cache[name] = s
            return s

        self._cs_cache = getattr(self, "_cs_cache", {})
        covered = {}
        for ri, row in enumerate(rows):
            rs = None
            if heights and heights[ri] if heights and ri < len(heights) else False:
                rs = Style(name=f"{tn}R{ri}", family="table-row")
                rs.addElement(TableRowProperties(minrowheight=heights[ri], useoptimalrowheight="false"))
                self.d.automaticstyles.addElement(rs)
            tr = TableRow(stylename=rs) if rs else TableRow()
            ci = 0
            from odf.table import CoveredTableCell
            cells = list(row)
            while cells or covered.get(ci, 0) > 0:
                if covered.get(ci, 0) > 0:
                    covered[ci] -= 1
                    tr.addElement(CoveredTableCell())
                    ci += 1
                    continue
                cell = cells.pop(0)
                span = 1
                rspan = 1
                if isinstance(cell, dict):
                    rspan = cell.get("rowspan", 1)
                    if rspan > 1:
                        covered[ci] = rspan - 1
                style = None
                shade = None
                if isinstance(cell, dict):
                    span = cell.get("span", 1)
                    style = cell.get("style")
                    shade = cell.get("shade")
                    cell = cell.get("text", "")
                is_head = header and ri == 0
                if is_head and shade_header and shade is None:
                    shade = "#E6E6E6"
                if shade is None and col_shade and ci in col_shade:
                    shade = col_shade[ci]
                tc = TableCell(stylename=cellstyle(shade, (shade or "none").replace("#", "")),
                               valuetype="string", numbercolumnsspanned=span if span > 1 else None)
                kw = {}
                if span > 1:
                    kw["numbercolumnsspanned"] = span
                if rspan > 1:
                    kw["numberrowsspanned"] = rspan
                tc = TableCell(stylename=cellstyle(shade, (shade or "none").replace("#", "")), valuetype="string", **kw)
                paras = cell if isinstance(cell, list) else [cell]
                for ptxt in paras:
                    st = style
                    if st is None:
                        if is_head:
                            st = self.s_cellh
                        elif first_col_bold and ci == 0:
                            st = self.s_cellb
                        else:
                            st = self.s_cell
                    if isinstance(ptxt, tuple):
                        st, ptxt = ptxt
                        if isinstance(st, str):
                            st = {"CellHead": self.s_cellh, "CellBold": self.s_cellb, "Small": self.s_small,
                                  "SmallItalic": self.s_small_i, "Cell": self.s_cell, "CellLarge": self.s_celll}[st]
                    if isinstance(ptxt, str) and ptxt.startswith("• "):
                        st2 = self.s_bullet_s
                        p = P(stylename=st2)
                    else:
                        p = P(stylename=st)
                    self._fill(p, ptxt)
                    tc.addElement(p)
                tr.addElement(tc)
                from odf.table import CoveredTableCell
                for _ in range(span - 1):
                    tr.addElement(CoveredTableCell())
                ci += span
            t.addElement(tr)
        self.d.text.addElement(t)
        return t

    def save(self, path):
        self.d.save(path)
