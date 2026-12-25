"""Number the notes and tie each to its reference mark in the text.

The book numbers its notes with superior figures, afresh on each page. The readings garble the small figures, often
into !, ?, *, °, ® or •, and set them off from the word as a separate token. So, in proofreading/text.md (from
scripts/layout.py):

  - the notes are numbered through the book (the EPUB's note numbers), and each figure read is checked against its
    place on its page; a note carried over from the page before ("[+] …") is joined to it;
  - on each page, the marks in the text are found in order: a symbol, or a figure equal to the number of a note on the
    page, standing after a word or a closing mark; there must be as many as the page has notes. MARKS (below), checked
    on the scan, gives the mark's exact text where this finds the wrong one or none.

Writes proofreading/text-notes.md: the text with each mark as [^n] and each note as "[^n]: text".
Reports problems in proofreading/notes-check.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = ROOT / "proofreading" / "text.md"
OUT = ROOT / "proofreading" / "text-notes.md"
REPORT = ROOT / "proofreading" / "notes-check.md"

SYMBOL = r"[*°®•^]"      # (^: a superior figure read as a caret)
PUNCT_SYMBOL = r"[!?]"     # a figure read as ! or ?: only after a stop or a closing mark
# Marks settled on the scan, where the search finds the wrong ones or none: PDF page -> [(text as read, text with ⟨⟩
# where the mark stands)], one for each note on the page, in order. The readings often take a superior figure for a
# closing quotation mark, or drop it.
MARKS = {
    29: [('g. ‘^ I', 'g.’⟨⟩ I')],
    30: [('star. ‘^ There', 'star.’⟨⟩ There'), ('Professor Burnet, ^', 'Professor Burnet,⟨⟩')],
    43: [('ain.’ The p', 'ain.’⟨⟩ The p'), ('e.’ In ', 'e.’⟨⟩ In ')],
    44: [('e. ‘^ I', 'e.’⟨⟩ I')],
    48: [('dissolution. ‘Tertullian', 'dissolution.’⟨⟩ Tertullian'), ('world. 2 Pagan', 'world.⟨⟩ Pagan'), ('last gasp. ‘^ It', 'last gasp.’⟨⟩ It'), ('faith. 4 Modern', 'faith.⟨⟩ Modern')],
    53: [('es, ‘is', 'es,⟨⟩ ‘is'), ('aces.?', 'aces.⟨⟩')],
    56: [('aw. ‘Th', 'aw.⟨⟩ ‘Th')],
    61: [('ip. Rom', 'ip.⟨⟩ Rom'), ('urn. *', 'urn.⟨⟩')],
    62: [('es; she', 'es;⟨⟩ she'), ('n. 2 T', 'n.⟨⟩ T')],
    63: [('ty, and', 'ty,⟨⟩ and'), ('ris.’?', 'ris.’⟨⟩')],
    66: [('od, bec', 'od,⟨⟩ bec')],
    67: [('re. The', 're.⟨⟩ The'), ('sm 2 i', 'sm⟨⟩ i')],
    81: [('religion ‘—that', 'religion⟨⟩—that')],
    82: [('ss. But', 'ss.⟨⟩ But')],
    88: [('presumptuous. ‘^ Augustine', 'presumptuous.’⟨⟩ Augustine'), ('elsewhere? speaks', 'elsewhere⟨⟩ speaks')],
    89: [('worshippers. ‘^ The', 'worshippers.’⟨⟩ The'), ('swine. ‘^ Nor', 'swine.’⟨⟩ Nor'), ('Christians. 3 If', 'Christians.⟨⟩ If')],
    94: [('es. ‘He', 'es.⟨⟩ ‘He')],
    96: [('Stewart ‘calls', 'Stewart⟨⟩ calls'), ('g; 2 b', 'g;⟨⟩ b'), ('e. 3 T', 'e.⟨⟩ T')],
    97: [('living mind. “', 'living mind.’⟨⟩'), ('of Socrates.?', 'of Socrates.⟨⟩')],
    104: [('g. ^ T', 'g.⟨⟩ T'), ('experience. ‘^ The', 'experience.’⟨⟩ The')],
    107: [('m, ^ t', 'm,⟨⟩ t'), ('ur. Thi', 'ur.⟨⟩ Thi'), ('y. 3 T', 'y.⟨⟩ T')],
    111: [('faith ‘is', 'faith⟨⟩ is'), ('thought ‘—but', 'thought’⟨⟩—but'), ('all. ^ It', 'all.⟨⟩ It'), ('gracious. ‘*', 'gracious.’⟨⟩')],
    112: [('each other. Like', 'each other.⟨⟩ Like'), ('mon esprit.?', 'mon esprit.⟨⟩'), ('inside us. 3', 'inside us.⟨⟩'), ('Soul is not. *', 'Soul is not.⟨⟩')],
    115: [('distinctae. ^ He', 'distinctae.⟨⟩ He'), ('prophet, “^', 'prophet,’⟨⟩')],
    116: [('irrational Soul. 1', 'irrational Soul.⟨⟩')],
    119: [('e.’ Str', 'e.’⟨⟩ Str'), ('existence?', 'existence⟨⟩')],
    123: [('d. ^ H', 'd.⟨⟩ H'), ('t.’-But', 't.’⟨⟩ But'), ('y. 3 T', 'y.⟨⟩ T'), ('l. * G', 'l.⟨⟩ G'), ('e; 5 w', 'e;⟨⟩ w')],
    129: [('God. “', 'God.⟨⟩ “'), ('es.? He', 'es.⟨⟩ He')],
    131: [('in. But', 'in.⟨⟩ But'), (',’ 2 e', ',’⟨⟩ e'), ('.’ 3 B', '.’⟨⟩ B')],
    132: [('s.’ Plo', 's.’⟨⟩ Plo'), ('us.? Ne', 'us.⟨⟩ Ne'), ('e; 3 b', 'e;⟨⟩ b'), ('e. 4 H', 'e.⟨⟩ H'), ('ty. It ', 'ty.⟨⟩ It ')],
    133: [('ty. The', 'ty.⟨⟩ The'), ('o. 2 W', 'o.⟨⟩ W'), ('ed, we ', 'ed,⟨⟩ we '), ('hem. *', 'hem.⟨⟩')],
    134: [('ty.\nCan', 'ty.⟨⟩\nCan')],
    137: [('ght ‘ph', 'ght⟨⟩ ‘ph')],
    144: [('number three.’ Three', 'number three.’⟨⟩ Three'), ('ciple.? The', 'ciple.⟨⟩ The')],
    145: [('e,’ tha', 'e,’⟨⟩ tha')],
    147: [('oi, by ', 'oi,⟨⟩ by ')],
    149: [('s?! Jus', 's?⟨⟩ Jus'), ('ow.? Th', 'ow.⟨⟩ Th'), ('e. 3 I', 'e.⟨⟩ I')],
    150: [('.’ 1 B', '.’⟨⟩ B'), ('al. “It', 'al.⟨⟩ “It')],
    151: [('r. 1 E', 'r.⟨⟩ E'), ('m.’ “Pl', 'm.’⟨⟩ “Pl'), ('s. 3 I', 's.⟨⟩ I'), ('y. * I', 'y.⟨⟩ I'), ('t, ^ h', 't,⟨⟩ h'), ('); 6 f', ');⟨⟩ f')],
    153: [('through. ‘^ At', 'through.’⟨⟩ At'), ('feast; 2 it', 'feast;⟨⟩ it'), ('of value. 3', 'of value.⟨⟩')],
    156: [('.’ 1 I', '.’⟨⟩ I'), ('ce? he ', 'ce⟨⟩ he ')],
    160: [('es, ‘wh', 'es,⟨⟩ ‘wh'), ('er.? It', 'er.⟨⟩ It')],
    167: [('ms. But', 'ms.⟨⟩ But'), ('dy.? Ch', 'dy.⟨⟩ Ch'), ('.’ ^ T', '.’⟨⟩ T'), ('.’ * A', '.’⟨⟩ A'), ('.’ 5 C', '.’⟨⟩ C')],
    168: [('with Time; and', 'with Time;⟨⟩ and'), ('constantly.?', 'constantly.⟨⟩')],
    170: [('l.’ Ori', 'l.’⟨⟩ Ori')],
    171: [('t.’ Aft', 't.’⟨⟩ Aft'), ('ge.? Th', 'ge.⟨⟩ Th'), ('d. 3 T', 'd.⟨⟩ T'), ('.’ 4 T', '.’⟨⟩ T')],
    172: [('m.’ l F', 'm.’⟨⟩ l F'), ('l, 2 h', 'l,⟨⟩ h')],
    174: [('of contemplation.’ The world', 'of contemplation.’⟨⟩ The world'), ('of harmony; 2', 'of harmony;⟨⟩'), ('of things. 3', 'of things.⟨⟩'), ('true reality. 4 The', 'true reality.⟨⟩ The')],
    176: [('dy, ‘th', 'dy,⟨⟩ ‘th'), ('ts? in ', 'ts?⟨⟩ in ')],
    178: [('s, 1 ‘', 's,⟨⟩ ‘'), ('g.’ “It', 'g.’⟨⟩ “It'), ('l, 3 c', 'l,⟨⟩ c'), ('ure. 4', 'ure.⟨⟩')],
    179: [('es, ‘th', 'es,⟨⟩ ‘th'), ('may be ', 'may⟨⟩ be ')],
    180: [('son is ', 'son⟨⟩ is ')],
    183: [('ed. t W', 'ed.⟨⟩ W'), ('ts. ‘2', 'ts.’⟨⟩'), ('n. ‘3 H', 'n.’⟨⟩ H'), ('an. 4’ ', 'an.⟨⟩ ‘'), ('e. ^ W', 'e.⟨⟩ W')],
    185: [('nt. ‘^', 'nt.’⟨⟩'), ('em.? Mu', 'em.⟨⟩ Mu'), ('. ‘3 We m', '.’⟨⟩ We m'), ('ion. 4', 'ion.⟨⟩'), ('y. ^ A', 'y.⟨⟩ A')],
    189: [('says, ‘are our', 'says,⟨⟩ are our'), ('place. ‘“When', 'place.’⟨⟩ When')],
    190: [('his back. ‘Thus', 'his back.’⟨⟩ Thus'), ('else ‘^—^ the', 'else’⟨⟩—the'), ('itself. ^ *', 'itself.⟨⟩')],
    191: [('chapter ^', 'chapter⟨⟩'), ('difficulties. “', 'difficulties.⟨⟩'), ('Plato 3 says', 'Plato⟨⟩ says')],
    193: [('on, ‘th', 'on,⟨⟩ ‘th'), ('ly.? Wh', 'ly.⟨⟩ Wh')],
    194: [('it; but', 'it;⟨⟩ but')],
    195: [('s. 1 T', 's.⟨⟩ T'), ('.’ 2 O', '.’⟨⟩ O'), ('n.’ “It', 'n.’⟨⟩ “It')],
    199: [('he says ‘that the', 'he says⟨⟩ that the'), ('valuation.?', 'valuation.⟨⟩')],
    203: [('ds; but', 'ds;⟨⟩ but')],
    205: [('t’; it ', 't’;⟨⟩ it '), ('f. 2 T', 'f.⟨⟩ T')],
    209: [('e,’ a m', 'e,’⟨⟩ a m'), ('ys 2 t', 'ys⟨⟩ t'), ('les is ', 'les⟨⟩ is ')],
    211: [('will begin. Thus', 'will begin.⟨⟩ Thus'), ('accomplished.? There', 'accomplished.⟨⟩ There')],
    213: [('on. Pli', 'on.⟨⟩ Pli'), ('ng.’ 2', 'ng.’⟨⟩'), ('les. 3', 'les.⟨⟩'), ('e. * I', 'e.⟨⟩ I')],
    221: [('‘yonder.’ 1 All', '‘yonder.’⟨⟩ All'), ('come?’ ^ ‘Spirit', 'come?’⟨⟩ ‘Spirit'), ('being.’s', 'being.’⟨⟩')],
    222: [('‘Life,’ 1 may', '‘Life,’⟨⟩ may'), ('force. ‘“They', 'force.’⟨⟩ They'), ('Aristotle’s 3', 'Aristotle’s⟨⟩'), ('horrible discord. *', 'horrible discord.⟨⟩')],
    225: [(',’ ^ a', ',’⟨⟩ a'), ('lf.? Th', 'lf.⟨⟩ Th'), ('.’ 3 T', '.’⟨⟩ T'), ('rld *; a', 'rld⟨⟩; a'), ('h. * T', 'h.⟨⟩ T'), ('ure. ®', 'ure.⟨⟩'), ('. “\nIn ', '.’⟨⟩\nIn ')],
    226: [('of Spirit, which, having', 'of Spirit,⟨⟩ which, having'), ('by Spirit.? As', 'by Spirit.⟨⟩ As'), ('effluence, 3', 'effluence,⟨⟩'), ('lowest part. 4', 'lowest part.⟨⟩'), ('Spirit.’ 5 Soul', 'Spirit.’⟨⟩ Soul'), ('circle. ® Soul', 'circle.⟨⟩ Soul'), ('every part.’ ‘Individual', 'every part.’⟨⟩ Individual'), ('shapes. ‘8 Soul', 'shapes.’⟨⟩ Soul')],
    227: [('down, ‘and so', 'down,⟨⟩ and so'), ('sphere.?', 'sphere.⟨⟩'), ('Spirit. 3 The World', 'Spirit.⟨⟩ The World')],
    230: [('rit. “', 'rit.’⟨⟩'), ('.’ 2 T', '.’⟨⟩ T'), ('d. 3 B', 'd.⟨⟩ B')],
    231: [('ty; but', 'ty;⟨⟩ but'), ('e; 2 ‘', 'e;⟨⟩ ‘'), ('s. 3 T', 's.⟨⟩ T')],
    233: [('ms.’ ^', 'ms.’⟨⟩'), ('Mind-is', 'Mind⟨⟩ is'), ('s. 3 I', 's.⟨⟩ I')],
    235: [('it is love. ‘^', 'it is love.’⟨⟩'), ('of Spirits,?', 'of Spirits,⟨⟩'), ('is to say 3 that', 'is to say⟨⟩ that')],
    236: [('universal. 1 Each', 'universal.⟨⟩ Each'), ('range apart.’ ‘', 'range apart.’⟨⟩'), ('divided; it', 'divided;⟨⟩ it'), ('are one. ‘* The', 'are one.’⟨⟩ The'), ('himself, and', 'himself,⟨⟩ and'), ('cause, ‘* not', 'cause,’⟨⟩ not'), ('Universal Soul.? But', 'Universal Soul.⟨⟩ But')],
    238: [('ny. A m', 'ny.⟨⟩ A m'), ('od. ‘2', 'od.’⟨⟩'), ('le. 3’ ', 'le.⟨⟩ 3’ '), ('d; * a', 'd;⟨⟩ a'), ('ll ® i', 'll⟨⟩ i'), ('o. ‘* T', 'o.’⟨⟩ T')],
    239: [('remarkable passage he says', 'remarkable passage⟨⟩ he says'), ('a purpose.’-', 'a purpose.’⟨⟩')],
    240: [('le.! Bo', 'le.⟨⟩ Bo'), ('it. Plo', 'it.⟨⟩ Plo'), ('n. 3 T', 'n.⟨⟩ T'), ('f. 4 A', 'f.⟨⟩ A'), ('lf. Wha', 'lf.⟨⟩ Wha'), ('.’ ® T', '.’⟨⟩ T')],
    241: [('e; ^ e', 'e;⟨⟩ e'), ('.’-So', '.’⟨⟩ So'), ('ge 3 i', 'ge⟨⟩ i'), ('s. * T', 's.⟨⟩ T'), ('d it: 5', 'd it:⟨⟩')],
    243: [('fe. Bel', 'fe.⟨⟩ Bel'), ('ng,? an', 'ng,⟨⟩ an'), ('y, 3 i', 'y,⟨⟩ i'), ('e. * E', 'e.⟨⟩ E'), ('ή) 5 h', 'ή)⟨⟩ h')],
    245: [('er. ‘We', 'er.⟨⟩ ‘We'), ('es.? Fr', 'es.⟨⟩ Fr'), (',’ 3 w', ',’⟨⟩ w'), ('s. 4 B', 's.⟨⟩ B'), ('son. 5', 'son.⟨⟩'), ('), 6 s', '),⟨⟩ s'), ('es.? Th', 'es.⟨⟩ Th'), ('ul. Or ', 'ul.⟨⟩ Or '), ('rit. ®', 'rit.⟨⟩')],
    247: [('em. i T', 'em.⟨⟩ T'), ('nt; the', 'nt;⟨⟩ the'), ('a.’ ‘An', 'a.’⟨⟩ ‘An')],
    248: [('closely connected, belong', 'closely connected,⟨⟩ belong'), ('no longer; 2 the', 'no longer;⟨⟩ the'), ('presented. ^ Memory', 'presented.⟨⟩ Memory'), ('the picture,’ 4', 'the picture,’⟨⟩')],
    249: [('y. ^ E', 'y.⟨⟩ E'), ('l, 2 s', 'l,⟨⟩ s'), ('ψυχῆς. 3', 'ψυχῆς.⟨⟩'), ('s. * T', 's.⟨⟩ T'), ('o.” Aft', 'o.⟨⟩ Aft'), ('r. ® B', 'r.⟨⟩ B'), ('es.? Th', 'es.⟨⟩ Th')],
    250: [('image. 1 We', 'image.⟨⟩ We'), ('the Soul. 2 There', 'the Soul.⟨⟩ There'), ('Memory. 3', 'Memory.⟨⟩'), ('Paulsen. * ‘The', 'Paulsen.⟨⟩ ‘The'), ('form of images.', 'form of images.⟨⟩')],
    252: [('ul. The', 'ul.⟨⟩ The'), ('h. ^ T', 'h.⟨⟩ T'), ('ad 3 h', 'ad⟨⟩ h')],
    253: [('d, ^ w', 'd,⟨⟩ w'), ('a. * T', 'a.⟨⟩ T'), ('r. ^ T', 'r.⟨⟩ T')],
    254: [('es. ‘Ev', 'es.⟨⟩ ‘Ev'), ('.’ ^ A', '.’⟨⟩ A'), ('th 3 h', 'th⟨⟩ h')],
    255: [('irp ‘an', 'irp⟨⟩ ‘an')],
    258: [('ace he ', 'ace⟨⟩ he '), ('another. ‘2', 'another.’⟨⟩'), ('us ^ i', 'us⟨⟩ i')],
    260: [('own existence. Plotinus', 'own existence.⟨⟩ Plotinus'), ('of thought.?', 'of thought.⟨⟩'), ('parts; 3 (2)', 'parts;⟨⟩ (2)'), ('itself; * Soul', 'itself;⟨⟩ Soul'), ('another’s.’ ^ The', 'another’s.’⟨⟩ The'), ('itself.’ “Discursive', 'itself.’⟨⟩ Discursive')],
    261: [('.’ ^ S', '.’⟨⟩ S'), ('m.’ Sou', 'm.’⟨⟩ Sou'), ('ied wit', 'ied⟨⟩ wit'), ('’; * i', '’;⟨⟩ i'), ('s.’ “Th', 's.’⟨⟩ Th'), ('.’ ^ A', '.’⟨⟩ A'), ('re.? Bu', 're.⟨⟩ Bu')],
    263: [('ind. “', 'ind.’⟨⟩')],
    266: [('rs. The', 'rs.⟨⟩ The'), ('s. ^ ‘', 's.⟨⟩ ‘')],
    267: [('ion. 1', 'ion.⟨⟩'), ('ce.? ‘S', 'ce.⟨⟩ ‘S'), ('nus. a', 'nus.⟨⟩ a')],
    270: [('gs; our', 'gs;⟨⟩ our'), ('’; 2 a', '’;⟨⟩ a'), ('le.’ 3', 'le.’⟨⟩')],
    272: [('ns. ‘Pe', 'ns.⟨⟩ ‘Pe'), ('an.? Or', 'an.⟨⟩ Or')],
    275: [('elf. 1', 'elf.⟨⟩'), ('nt. & T', 'nt.⟨⟩ & T')],
    282: [('the Platonists, puts', 'the Platonists,⟨⟩ puts'), ('love.? Nor', 'love.⟨⟩ Nor'), ('Father,’ 3 does', 'Father,’⟨⟩ does'), ('of Spirit. 4 It', 'of Spirit.⟨⟩ It'), ('of Matter, 5 and', 'of Matter,⟨⟩ and')],
    285: [('et, ‘th', 'et,⟨⟩ ‘th'), ('dy.? Bu', 'dy.⟨⟩ Bu')],
    1017: [('of the Soul 1', 'of the Soul⟨⟩')],
    1027: [('s.’ As ', 's.’⟨⟩ As '), ('n. 2 M', 'n.⟨⟩ M'), ('.’ 3 F', '.’⟨⟩ F'), ('s, 4 w', 's,⟨⟩ w')],
    1028: [('.’ 1 S', '.’⟨⟩ S'), ('e; 2 b', 'e;⟨⟩ b'), ('y. 3 B', 'y.⟨⟩ B')],
    1029: [('y. 1 P', 'y.⟨⟩ P'), ('ks? Plu', 'ks?⟨⟩ Plu')],
    1031: [('y.’ Sou', 'y.’⟨⟩ Sou')],
    1032: [('ay. Thi', 'ay.⟨⟩ Thi'), ('.’ 2 A', '.’⟨⟩ A')],
    1033: [('d.’ We ', 'd.’⟨⟩ We '), ('h.’ The', 'h.’⟨⟩ The')],
    1042: [('is’ How', 'is’⟨⟩ How')],
    1049: [('instance. ‘1', 'instance.’⟨⟩'), ('another passage 2', 'another passage⟨⟩'), ('your eyes.’ 3', 'your eyes.’⟨⟩'), ('Souls; 4 sometimes', 'Souls;⟨⟩ sometimes')],
    1050: [('y. 1 T', 'y.⟨⟩ T'), ('ys? of ', 'ys?⟨⟩ of ')],
    1057: [('uth all', 'uth⟨⟩ all'), ('.’ 2 Y', '.’⟨⟩ Y'), ('.’ 3 T', '.’⟨⟩ T'), ('e. 4 T', 'e.⟨⟩ T'), ('s. 5 ‘', 's.⟨⟩ ‘'), ('.’ ® ‘', '.’⟨⟩ ‘')],
    1059: [('ys.’ 1', 'ys.’⟨⟩'), ('d, 2 w', 'd,⟨⟩ w')],
    1081: [('i) 1 o', 'i)⟨⟩ o'), ('st? he ', 'st⟨⟩ he '), ('ey? as ', 'ey⟨⟩ as '), ('); 4 b', ');⟨⟩ b'), ('t. 5 ‘', 't.⟨⟩ ‘'), ('.’ 6 I', '.’⟨⟩ I')],
    1082: [('.’ 1 M', '.’⟨⟩ M'), ('d. ‘2 M', 'd.’⟨⟩ M'), ('es 3 t', 'es⟨⟩ t')],
    1083: [('ll, but', 'll,⟨⟩ but'), ('). 2 W', ').⟨⟩ W'), ('s, 3 t', 's,⟨⟩ t'), ('.’ 4 H', '.’⟨⟩ H')],
    1089: [('es. ‘1', 'es.’⟨⟩'), ('re. ‘2', 're.’⟨⟩')],
    1091: [('t?! If ', 't?⟨⟩ If '), ('e. 2 B', 'e.⟨⟩ B'), ('es.’ 3', 'es.’⟨⟩')],
    1101: [('s. 1 I', 's.⟨⟩ I'), ('t; 2 b', 't;⟨⟩ b'), ('s, 3 ‘', 's,⟨⟩ ‘'), ('.’ 4 ‘', '.’⟨⟩ ‘'), ('e. ‘5 ‘', 'e.’⟨⟩ ‘'), ('.’ 6 ‘', '.’⟨⟩ ‘'), ('on. “In', 'on.’⟨⟩ In'), ('e, ® o', 'e,⟨⟩ o')],
    1103: [('s. ‘1 A', 's.’⟨⟩ A')],
    1104: [('wn. ‘1', 'wn.’⟨⟩'), ('g. 2 N', 'g.⟨⟩ N'), ('s. 3 I', 's.⟨⟩ I'), ('m; 4 S', 'm;⟨⟩ S'), ('α). 5’ ', 'α).⟨⟩ ‘'), ('.’ 6 I', '.’⟨⟩ I')],
    1106: [('en. ‘1', 'en.’⟨⟩'), ('ul. 2’ ', 'ul.⟨⟩ ‘'), ('t. ‘3 N', 't.’⟨⟩ N'), ('t. 4 S', 't.⟨⟩ S'), ('ul.’ 5', 'ul.’⟨⟩'), ('.’ ® S', '.’⟨⟩ S'), ('ts.? Or', 'ts.⟨⟩ Or')],
    1107: [('spiritual?’ 1 But', 'spiritual?’⟨⟩ But'), ('Spirit. 2 As', 'Spirit.⟨⟩ As'), ('use. ‘3', 'use.’⟨⟩'), ('world. 4 Spirit', 'world.⟨⟩ Spirit')],
    1108: [('e;’ all', 'e;’⟨⟩ all'), ('ng. ‘2', 'ng.’⟨⟩'), ('l? 3 I', 'l?⟨⟩ I'), ('y. 4 A', 'y.⟨⟩ A')],
    1110: [('es? If ', 'es?⟨⟩ If ')],
    1112: [('ry.’ 1', 'ry.’⟨⟩')],
    1114: [('n.! 1 T', 'n.⟨⟩ T'), ('nity.’', 'nity.’⟨⟩')],
    1129: [('νόησις. 1 It', 'νόησις.⟨⟩ It'), ('.’ 2 W', '.’⟨⟩ W'), ('y, 3 o', 'y,⟨⟩ o'), ('y; 4 s', 'y;⟨⟩ s'), ('ἐνέργεια; 5', 'ἐνέργεια;⟨⟩'), ('y, ® b', 'y,⟨⟩ b'), ('e. 7 I', 'e.⟨⟩ I'), ('e. 8 W', 'e.⟨⟩ W'), ('nt. But', 'nt.⟨⟩ But'), ('r. 1 °', 'r.⟨⟩'), ('). 11 H', ').⟨⟩ H')],
    1136: [('e.’! I', 'e.’⟨⟩ I'), ('his is ', 'his⟨⟩ is '), ('l. 3 W', 'l.⟨⟩ W'), ('r. 4 ‘', 'r.⟨⟩ ‘'), ('.’ 5 T', '.’⟨⟩ T'), ('? 6 The', '?⟨⟩ The'), ('e. 7 I', 'e.⟨⟩ I'), ('f. 8 A', 'f.⟨⟩ A'), ('), ° w', '),⟨⟩ w'), ('t.’ 10', 't.’⟨⟩')],
    1139: [('l.’! I', 'l.’⟨⟩ I'), ('’; 2 b', '’;⟨⟩ b'), ('.’ 3 I', '.’⟨⟩ I'), ('’; * a', '’;⟨⟩ a'), ('o, 5 f', 'o,⟨⟩ f')],
    1141: [('Good.”’ 1 Three', 'Good.”’⟨⟩ Three')],
    1142: [('on. In ', 'on.⟨⟩ In '), ('ic 2 h', 'ic⟨⟩ h')],
    1143: [('Good?! In', 'Good?⟨⟩ In'), ('a Good.’ 2', 'a Good.’⟨⟩'), ('Rothe 3 says', 'Rothe⟨⟩ says'), ('desire. * This', 'desire.⟨⟩ This'), ('universal. 5 The', 'universal.⟨⟩ The')],
    1144: [('g.’ It ', 'g.’⟨⟩ It '), ('s. 2 ‘', 's.⟨⟩ ‘'), ('.’ 3 I', '.’⟨⟩ I'), ('s, 4 ‘', 's,⟨⟩ ‘'), ('e; 5 a', 'e;⟨⟩ a')],
    1146: [('it.’ 1', 'it.’⟨⟩'), ('y? 2 W', 'y?⟨⟩ W')],
    1149: [('od, ‘he', 'od,⟨⟩ ‘he'), ('ng.’ 2', 'ng.’⟨⟩')],
    1151: [('it. ‘1', 'it.’⟨⟩'), ('ed? bec', 'ed?⟨⟩ bec')],
    1159: [('ten ‘ri', 'ten⟨⟩ ‘ri')],
    1165: [('ye.! St', 'ye.⟨⟩ St'), ('on. ‘“P', 'on.’⟨⟩ P'), ('ely. 3', 'ely.⟨⟩')],
    1179: [('advantage.’; l and', 'advantage.’;⟨⟩ and'), ('ons. 2', 'ons.⟨⟩')],
    1180: [('s’; his', 's’;⟨⟩ his'), ('t, 2 b', 't,⟨⟩ b'), ('s. 3 H', 's.⟨⟩ H')],
    1187: [('od. ‘1', 'od.’⟨⟩'), ('f. ‘2 T', 'f.’⟨⟩ T'), ('ima he ', 'ima⟨⟩ he '), ('). 4 T', ').⟨⟩ T')],
    1188: [('t. ‘1 T', 't.’⟨⟩ T'), ('ἀναμάρτητος. 2', 'ἀναμάρτητος.⟨⟩'), ('ys 3 t', 'ys⟨⟩ t')],
    1191: [('t. ‘1 I', 't.’⟨⟩ I')],
    1192: [('an; mor', 'an;⟨⟩ mor')],
    1196: [('ed. But', 'ed.⟨⟩ But'), ('.’ 2 I', '.’⟨⟩ I')],
    1197: [('k. 1 ‘', 'k.⟨⟩ ‘'), ('tion.?', 'tion.⟨⟩'), ('d. 3 T', 'd.⟨⟩ T'), ('? 4 We ', '?⟨⟩ We ')],
    1198: [('s. 1 A', 's.⟨⟩ A'), ('le.? It', 'le.⟨⟩ It'), ('.’ 3 T', '.’⟨⟩ T'), ('.’ 4 W', '.’⟨⟩ W'), ('se; it ', 'se;⟨⟩ it ')],
    1202: [('s. ‘1 T', 's.’⟨⟩ T'), ('.’ 2 T', '.’⟨⟩ T'), ('y. 3 T', 'y.⟨⟩ T'), ('s. 4 S', 's.⟨⟩ S')],
    1204: [('r. 1 T', 'r.⟨⟩ T'), ('im’ “He', 'im’⟨⟩ “He'), ('e. 3 ‘', 'e.⟨⟩ ‘')],
    1206: [('rs. ‘1', 'rs.’⟨⟩'), ('l.’? T', 'l.’⟨⟩ T')],
    1209: [('n.’! A', 'n.’⟨⟩ A'), ('an. His', 'an.⟨⟩ His'), ('y. 3 T', 'y.⟨⟩ T'), ('m. * H', 'm.⟨⟩ H'), ('s, 5 ‘', 's,⟨⟩ ‘'), ('re 6 h', 're⟨⟩ h')],
    1212: [('l.’ A s', 'l.’⟨⟩ A s'), ('rs.? Th', 'rs.⟨⟩ Th'), ('.’ 3 T', '.’⟨⟩ T'), ('s; 4 a', 's;⟨⟩ a'), ('s. 5 B', 's.⟨⟩ B'), ('t. ® T', 't.⟨⟩ T'), ('gy.? Th', 'gy.⟨⟩ Th'), ('m. ® B', 'm.⟨⟩ B'), ('d. 9 ‘', 'd.⟨⟩ ‘')],
    1214: [('s. 1 E', 's.⟨⟩ E'), ('n. ‘2 I', 'n.’⟨⟩ I'), ('ons. 3', 'ons.⟨⟩'), ('et?’ 4', 'et?’⟨⟩'), ('Quodque caput.’ 5', 'Quodque caput.’⟨⟩'), ('r. ‘6 B', 'r.’⟨⟩ B')],
    1217: [('es.’ 1', 'es.’⟨⟩'), ('s.’ Thi', 's.’⟨⟩ Thi'), ('s; 3 h', 's;⟨⟩ h')],
    1223: [('d. 1 B', 'd.⟨⟩ B'), ('re. ‘2', 're.’⟨⟩'), ('y. 3 W', 'y.⟨⟩ W')],
    1227: [('ur. If ', 'ur.⟨⟩ If '), ('s. 2 B', 's.⟨⟩ B')],
    1231: [('l’s ‘op', 'l’s⟨⟩ ‘op')],
    1248: [('e.’! W', 'e.’⟨⟩ W')],
}
# Quotation marks and the like, read on the scan, in the text with its marks: (as read, as printed); each once.
FIXES = []


# A note on a note: PDF page -> (text in the note before, with ⟨⟩ where the last note's mark stands).
NOTE_IN_NOTE = {}

# A second mark of a note already marked on the page (the Analysis cites its one note twice): PDF page ->
# [(text as read, text with ⟨⟩ at the mark, which of the page's notes, from 0)]
SAME_NOTE = {}


def candidates(body, numbers):
    """(start, end) of each likely mark in a page's text, in order."""
    found = []
    for m in re.finditer(rf"(?<=[\w.,;:’”)\]]) ?(\d\s?{SYMBOL}|{SYMBOL}(?: ?{SYMBOL})?|(?<=[.,;:’”)]){PUNCT_SYMBOL}|\d{{1,2}})"
                         rf"(?=[\s.,;:’”)—]|$)", body):
        tok = m.group(1)
        if tok == "*" and not m.group(0).startswith(" "):
            continue        # the asterisk of an italic phrase
        if re.fullmatch(r"\d{1,2}", tok) and (m.start() == 0 or body[m.start() - 1] == "\n" or m.group(0)[0] == "\n"):
            continue        # the figure of a numbered paragraph
        if re.fullmatch(rf"\d\s?{SYMBOL}", tok) and int(tok[0] + "0") // 10 not in {n // 10 for n in numbers if n >= 10}:
            continue
        if re.fullmatch(r"\d{1,2}", tok):
            if int(tok) not in numbers:
                continue
            before = body[max(0, m.start() - 12):m.start()]
            # a figure in a reference (Part I, 52; Ch. II, 15) or a date is not a mark
            if re.search(r"(?:Part|Ch|Sect|Bk|Book|[IVX]+|\d)[.,]?\s?$", before):
                continue
        found.append((m.start(), m.end()))
    return found


def stray_quotes(body):
    """(start, end) of each closing quotation mark with no opening one before it on the page: the readings often take
    a superior figure for one ("justification.’ Difficult"). An apostrophe within or ending a word is not one."""
    out, open_ = [], {"’": 0, "”": 0}
    for m in re.finditer(r"[‘“’”]", body):
        c = m.group(0)
        if c in "‘“":
            if c == "‘" and m.start() and body[m.start() - 1].isalpha():
                continue
            open_["’" if c == "‘" else "”"] += 1
            continue
        if c == "’" and m.end() < len(body) and body[m.end()].isalpha():
            continue                                    # don’t, Bergson’s
        if c == "’" and re.search(r"(?:s|in)$", body[max(0, m.start() - 3):m.start()]) and \
                re.match(r" [a-z]", body[m.end():m.end() + 2]) and not open_["’"]:
            pass                                        # a plural possessive (the senses’ data) is also stray
        if open_[c]:
            open_[c] -= 1
            continue
        if m.start() and re.match(r"[\w.,;:)]", body[m.start() - 1]) and re.match(r"\s|$", body[m.end():m.end() + 1]):
            out.append((m.start(), m.end()))
    return out


def stray_openers(para):
    """An opening quotation mark just after a note's mark, which nothing in the paragraph closes, is the figure read
    twice."""
    for m in reversed(list(re.finditer(r"(?<=\]) ([‘“])(?=\w)", para))):
        a, b = ("‘", "’") if m.group(1) == "‘" else ("“", "”")
        rest = para[m.end():]
        if len(re.findall(rf"{b}(?!\w)", rest)) <= rest.count(a):
            para = para[:m.start()] + " " + para[m.end():]
    return para


def printed_style(s):
    """As the book sets them: ellipses spaced (". . .", after a sentence ". . . .")."""
    s = re.sub(r"(?<=\w)\.\.\.\.", ". . . .", s)
    s = re.sub(r"“\s?\.\.\.\s?", "“. . . ", s)
    s = re.sub(r"\s?\.\.\.(?=\S)(?![”’.])", " . . . ", s)
    s = re.sub(r"\s?\.\.\.", " . . .", s)
    return s


def side_by_side(lines):
    """Short notes are set side by side on one line (1 5. 3. 10. 2 3. 9. 1.). A note's line, or the line that
    carries one on, is split before the figure that comes next, standing after a stop with a space after it: the
    figures of a reference are followed by a point (5. 3. 10.), never by a space."""
    out, last = [], 0
    for l in lines:
        if re.match(r"<!-- Page ", l):
            last = 0
        m = re.match(r"\[(\d{1,2})\] ", l)
        if m:
            last = int(m.group(1))
        if m or (l.startswith("[+] ") and last):
            while True:
                nxt = last + 1
                s = None
                for c in re.finditer(rf"(?:(?<=[.;:)’”\]])|(?<=\d)) {nxt} (?=[^\s(])", l):
                    before, after = l[:c.start()], l[c.end():]
                    if before[-1].isdigit() and not re.search(r"\d\. \d{1,3}\. \d{1,3}$", before):
                        continue        # a reference set without its last point (5. 3. 5 4 5. 3. 12) only
                    if re.search(r"(?<![\d.]) \d{1,2}\. \d{1,3}\.$", " " + before[-12:]) and not after[:1].isdigit():
                        continue        # the last figure of a reference (in 5. 5. 2 ἀλήθεια), not a note's
                    s = c
                    break
                if not s:
                    break
                out.append(l[:s.start()])
                l, last = f"[{nxt}] " + l[s.end():], nxt
        out.append(l)
    return out


def main():
    lines = side_by_side(TEXT.read_text(encoding="utf-8").split("\n"))
    # pass 1: number the notes
    seq, on_page, chapter, page = 0, 0, "Preface", None
    notes = {}        # line index -> (page, number, chapter, text)
    report = []
    last = None       # the line index of the last note, which a "[+]" line carries on
    for i, l in enumerate(lines):
        m = re.match(r"<!-- Page (\d+)", l)
        if m:
            page, on_page = int(m.group(1)), 0
        elif re.match(r"#{1,2} ", l):
            chapter = l.lstrip("# ")
        elif l.startswith("[+] "):
            if last is None:
                sys.exit(f"page {page}: a note carried on with no note before it")
            if notes[last][0] in NOTE_IN_NOTE:      # the note on a note is whole; the note it belongs to carries on
                last = sorted(notes)[-2]
            p0, n0, ch0, b0 = notes[last]
            notes[last] = (p0, n0, ch0, (b0[:-1] + l[4:]) if b0.endswith("-") else b0 + " " + l[4:])
            lines[i] = None
        elif re.match(r"\[(?:\d{1,2}|[*°®•†‡§¶])\] ", l):
            seq += 1
            on_page += 1
            mark, body = re.match(r"\[(\d{1,2}|[*°®•†‡§¶])\] (.*)", l).groups()
            body = re.sub(rf"^(?:{SYMBOL}\s?)+", "", body)   # a mark read twice ("1 ° Cf.")
            if mark.isdigit() and int(mark) != on_page and not (page in NOTE_IN_NOTE and int(mark) == 1):
                report.append(f"| {page} | {chapter} | note {on_page} on the page | figure read as {mark} |")
            notes[i] = (page, seq, chapter, body)
            last = i
    # pass 2: the marks, page by page
    by_page = {}
    for i, (p, n, ch, _) in notes.items():
        by_page.setdefault(p, []).append(n)
    out, page, cur_chapter = [], None, "Preface"
    unmatched = 0
    page_lines = []

    def emit_page():
        nonlocal unmatched
        if page is None:
            return
        nums = by_page.get(page, [])
        inner = None
        if page in NOTE_IN_NOTE:
            inner, nums = nums[-1], nums[:-1]
            old, new = NOTE_IN_NOTE[page]
            k = next(k for k, l in enumerate(page_lines) if l.startswith(f"[^{nums[-1]}]: "))
            if page_lines[k].count(old) != 1:
                sys.exit(f"NOTE_IN_NOTE[{page}]: {old!r} not in note {nums[-1]}")
            page_lines[k] = page_lines[k].replace(old, new.replace("⟨⟩", f"[^{inner}]"))
        # a mark settled in MARKS may stand in a heading (Appendix X's title)
        body_idx = [j for j, l in enumerate(page_lines)
                    if l and (not l.startswith(("<!--", "[^", "{")) or l.startswith("{html}")
                              or (page in MARKS and l.startswith("{signature}")))   # a mark after a signature
                    and (page in MARKS or not l.startswith("#"))]
        joined = "\n".join(page_lines[j] for j in body_idx)
        if page in MARKS:
            fixes = MARKS[page]
            if len(fixes) != len(nums):
                sys.exit(f"MARKS[{page}]: {len(fixes)} marks for notes {nums}")
            for (old, new), n in zip(fixes, nums):
                if joined.count(old) != 1:
                    sys.exit(f"MARKS[{page}]: {old!r} occurs {joined.count(old)} times")
                joined = joined.replace(old, new.replace("⟨⟩", f"[^{n}]"))
            for old, new, k in SAME_NOTE.get(page, []):
                if joined.count(old) != 1:
                    sys.exit(f"SAME_NOTE[{page}]: {old!r} occurs {joined.count(old)} times")
                joined = joined.replace(old, new.replace("⟨⟩", f"[^{nums[k]}]"))
            spans = []
        else:
            spans = candidates(joined, set(range(1, len(nums) + 1))) if nums else []   # figures as printed: per page
            if nums and len(spans) < len(nums):
                more = sorted(set(spans) | set(stray_quotes(joined)))
                if len(more) == len(nums):
                    spans = more
            elif nums and len(spans) > len(nums):
                # a caret or the like beside a figure of the text: the figure is no mark
                marks = [(a, b) for a, b in spans if not re.fullmatch(r"\s?\d{1,2}", joined[a:b])]
                if len(marks) == len(nums):
                    spans = marks
        if nums and page not in MARKS and len(spans) != len(nums):
            unmatched += 1
            report.append(f"| {page} | {cur_chapter} | notes {', '.join(map(str, nums))} | "
                          f"{len(spans)} marks found: {'; '.join(repr(joined[max(0, a - 15):b]) for a, b in spans)} |")
            spans = []
        for (a, b), n in sorted(zip(spans, nums), reverse=True):
            joined = joined[:a] + f"[^{n}]" + joined[b:]
        new = joined.split("\n") if body_idx else []
        for j, k in enumerate(body_idx):
            page_lines[k] = new[j]
        out.extend(page_lines)

    for i, l in enumerate(lines):
        if l is None:
            continue
        if l.startswith("<!-- Page"):
            emit_page()
            page = int(re.match(r"<!-- Page (\d+)", l).group(1))
            page_lines = [l]
            continue
        if re.match(r"#{1,2} ", l):
            cur_chapter = l.lstrip("# ")
        if i in notes:
            _, n, _, body = notes[i]
            l = f"[^{n}]: {body}"
        page_lines.append(l)
    emit_page()
    text = "\n".join(l for l in out if l is not None)
    for old, new in FIXES:
        if text.count(old) != 1:
            sys.exit(f"FIXES: {old!r} occurs {text.count(old)} times")
        text = text.replace(old, new)
    text = text.replace("•.. ", ". . . ").replace("•..", ". . .")      # an ellipsis
    # a gathering's signature (VOL. I. 2 M) at a page's foot that the layout took for text
    text = re.sub(r"(?m)^(?:> )?(?:VOL|vol|Vol)\.?\.? ?[iIl1nu]{1,2}\.? ?[0-9]? ?[A-Za-z0-9]{0,2}\n", "", text)
    text = re.sub(r":-(?=\]?$)", ":—", text, flags=re.M)               # the book's colon and dash
    text = text.replace("1 : 000 $ 000", "1:000$000")                     # Brazilian reis, as printed
    text = re.sub(r"\$ (?=\d)", "$", text)                                # dollars
    text = "\n".join(stray_openers(l) for l in text.split("\n"))
    # the book's own asterisks (the Glossary's mark of a word Myers coined; a row of stars) are set as ∗, so that
    # the asterisks of the italics are not confused with them
    text = re.sub(r"(?<![\w*])\* (?=[A-Za-z])", "∗", text)
    text = re.sub(r"(?m)^(?:\* ){5}\*", "∗ ∗ ∗ ∗ ∗ ∗", text)
    OUT.write_text(printed_style(text), encoding="utf-8")
    REPORT.write_text("# Notes to check on the scan\n\n| PDF | chapter | notes | problem |\n|---|---|---|---|\n"
                      + "\n".join(report) + "\n", encoding="utf-8")
    print(f"{len(notes)} notes; {unmatched} pages with marks to settle; {len(report)} lines in {REPORT.name}")


if __name__ == "__main__":
    main()
