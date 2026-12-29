"""While he's listening. A desk score and a check in plain Python 3.10+.
Run normally, with assertions on. The book is While the play is off.
An address records the answers on the way to a question. Empty = 1382.
A guest can leave each question unanswered (_), at Yes (y), or at No (n).
"""
from collections import Counter
from itertools import product

questions = {''} | set("""
n nn nnn nnnn nnnnn nnnnnn nnnnnnn nnnnnnny nnnnnny nnnnnnyn
nnnnnnyy nnnnny nnnnnyn nnnnnyny nnnnnyy nnnnnyyn nnnny nnnnyn nnnnynn nnnnyny
nnnnynyn nnnnyy nnnnyyn nnnnyyny nnnnyyy nnny nnnyn nnnynn nnnynny nnnynnyn
nnnyny nnnynyy nnnynyyn nnnyy nnnyyn nnnyynn nnnyynny nnnyyy nnnyyyn nnnyyyny
nny nnyn nnynn nnynnn nnynnnn nnynny nnynnyn nnyny nnynyn nnynynn
nnynyy nnynyyn nnyy nnyyn nnyynn nnyynny nnyyny nnyynyy nnyyy nnyyyn
nnyyyny nnyyyy nnyyyyy ny nyn nynn nynnn nynnnn nynnny nynny
nynnyn nynnyy nyny nynyn nynynn nynyny nynyy nynyyn nynyyy nyy
nyyn nyynn nyynnn nyynny nyyny nyynyn nyynyy nyyy nyyyn nyyynn
nyyyny nyyyy nyyyyn nyyyyy y yn ynn ynnn ynnnn ynnny
ynny ynnyn ynnyy yny ynyn ynynn ynyny ynyy ynyyn ynyyy
yy yyn yynn yynnn yynny yyny yynyn yynyy yyy yyyn
yyynn yyyny yyyy yyyyn yyyyy
""".split())
last = {s for s in questions if all(s+c not in questions for c in 'yn')}

# Each piece lists the upper slips in use, the questions we may touch
# here, any last questions to read, the sound, and the fingerings.
# Digits count from 0. Upper slips first, then the questions listed.
# The table gives all starts. We check he never needs the hidden part
# of one to know where to put his finger.
parts = {}

# gather y
parts['gather y'] = (
    'y', ['', 'y', 'n', 'ny'], [], 'yynyynn',
    {'____': '0010031',
     '___n': '0010031',
     '___y': '0010031',
     '__n_': '0010031',
     '__nn': '0010031',
     '__ny': '0010031',
     '__y_': '0010041',
     '__yn': '0010041',
     '__yy': '0014331',
     '_n__': '0010031',
     '_n_n': '0010031',
     '_n_y': '0010031',
     '_nn_': '0010031',
     '_nnn': '0010031',
     '_nny': '0010031',
     '_ny_': '0010041',
     '_nyn': '0010041',
     '_nyy': '0014331',
     '_y__': '0010031',
     '_y_n': '0010031',
     '_y_y': '0010031',
     '_yn_': '0010031',
     '_ynn': '0010031',
     '_yny': '0010031',
     '_yy_': '0010041',
     '_yyn': '0010041',
     '_yyy': '0014331',
     'n___': '0010011',
     'n__n': '0010011',
     'n__y': '0010011',
     'n_n_': '0010011',
     'n_nn': '0010011',
     'n_ny': '0010011',
     'n_y_': '0010011',
     'n_yn': '0010011',
     'n_yy': '0010011',
     'nn__': '0010011',
     'nn_n': '0010011',
     'nn_y': '0010011',
     'nnn_': '0010011',
     'nnnn': '0010011',
     'nnny': '0010011',
     'nny_': '0010011',
     'nnyn': '0010011',
     'nnyy': '0010011',
     'ny__': '0010011',
     'ny_n': '0010011',
     'ny_y': '0010011',
     'nyn_': '0010011',
     'nynn': '0010011',
     'nyny': '0010011',
     'nyy_': '0010011',
     'nyyn': '0010011',
     'nyyy': '0010011',
     'y___': '2110031',
     'y__n': '2110031',
     'y__y': '2110031',
     'y_n_': '2110031',
     'y_nn': '2110031',
     'y_ny': '2110031',
     'y_y_': '2110041',
     'y_yn': '2110041',
     'y_yy': '2114331',
     'yn__': '0022111',
     'yn_n': '0022111',
     'yn_y': '0022111',
     'ynn_': '0022111',
     'ynnn': '0022111',
     'ynny': '0022111',
     'yny_': '0022111',
     'ynyn': '0022111',
     'ynyy': '0022111',
     'yy__': '2110031',
     'yy_n': '2110031',
     'yy_y': '2110031',
     'yyn_': '2110031',
     'yynn': '2110031',
     'yyny': '2110031',
     'yyy_': '2110041',
     'yyyn': '2110041',
     'yyyy': '2114331'})

# yy nn,ny,yn,yy
parts['yy nn,ny,yn,yy'] = (
    'yy', ['', 'n', 'y'], ['nn', 'ny', 'yn', 'yy'], 'yynyynyyynyynynynnynyynyynynny',
    {'___': '211001144400422000030033320000',
     '__n': '211001001444422000030033320000',
     '__y': '244004421100112000030033320000',
     '_n_': '211001144400422000033330020000',
     '_nn': '211001001444422000033330020000',
     '_ny': '244004421100112000033330020000',
     '_y_': '211001144400422333110011320000',
     '_yn': '211001001444422333110011320000',
     '_yy': '244004421100112333110011320000',
     'n__': '003002244400411000011220033223',
     'n_n': '003002200444411000011220033223',
     'n_y': '003002241100114000044220033223',
     'nn_': '003002244400411000011223330000',
     'nnn': '003002200444411000011223330000',
     'nny': '003002241100114000044223330000',
     'ny_': '002222003300224000044440042233',
     'nyn': '002222003300211000011244442233',
     'nyy': '002244001100114000040044223333',
     'y__': '422003001100113322322440040000',
     'y_n': '004422001100113000033322440000',
     'y_y': '211001124400422000030033322444',
     'yn_': '422002242200332244110011223322',
     'ynn': '004422001100113322330022440000',
     'yny': '211001124400422000033330022444',
     'yy_': '422002001100112333322440040000',
     'yyn': '004422003300311000011322440000',
     'yyy': '211001124400422333110011322444'})

# yn nn,ny,yn,yy
parts['yn nn,ny,yn,yy'] = (
    'yn', ['', 'n', 'y'], ['nn', 'ny', 'yn', 'yy'], 'ynnynnynyynynynnynynnynyyn',
    {'___': '21141144004220000300003332',
     '__n': '21100004444220000300003332',
     '__y': '21144441001220000300003332',
     '_n_': '21141144004220000331133002',
     '_nn': '21100004444220000331133002',
     '_ny': '21144441001220000331133002',
     '_y_': '21141144004223333100001002',
     '_yn': '21100004444223333100001002',
     '_yy': '21144441001223333100001002',
     'n__': '31133221001410000144422003',
     'n_n': '31133224444210000100002003',
     'n_y': '31133221001440000441122003',
     'nn_': '00003221001410000144422333',
     'nnn': '00003224444210000100002333',
     'nny': '00003221001440000441122333',
     'ny_': '33221122003322444100001422',
     'nyn': '33221121001244114422331001',
     'nyy': '33221122003322114400004422',
     'y__': '22300003332210000141144004',
     'y_n': '22300003002244112231132244',
     'y_y': '22300003332210000144441001',
     'yn_': '22331133002210000141144004',
     'ynn': '22100001003310000133224444',
     'yny': '22331133002210000144441001',
     'yy_': '22221141001223333221144004',
     'yyn': '22100001002244112233332244',
     'yyy': '22221141001223333224441001'})

# gather n
parts['gather n'] = (
    'n', ['', 'n', 'y', 'yn'], [], 'nnynnyy',
    {'____': '0010031',
     '___n': '0010031',
     '___y': '0010031',
     '__n_': '0010041',
     '__nn': '0014331',
     '__ny': '0010041',
     '__y_': '0010031',
     '__yn': '0010031',
     '__yy': '0010031',
     '_n__': '0010031',
     '_n_n': '0010031',
     '_n_y': '0010031',
     '_nn_': '0010041',
     '_nnn': '0014331',
     '_nny': '0010041',
     '_ny_': '0010031',
     '_nyn': '0010031',
     '_nyy': '0010031',
     '_y__': '0010031',
     '_y_n': '0010031',
     '_y_y': '0010031',
     '_yn_': '0010041',
     '_ynn': '0014331',
     '_yny': '0010041',
     '_yy_': '0010031',
     '_yyn': '0010031',
     '_yyy': '0010031',
     'n___': '2110031',
     'n__n': '2110031',
     'n__y': '2110031',
     'n_n_': '2110041',
     'n_nn': '2114331',
     'n_ny': '2110041',
     'n_y_': '2110031',
     'n_yn': '2110031',
     'n_yy': '2110031',
     'nn__': '2110031',
     'nn_n': '2110031',
     'nn_y': '2110031',
     'nnn_': '2110041',
     'nnnn': '2114331',
     'nnny': '2110041',
     'nny_': '2110031',
     'nnyn': '2110031',
     'nnyy': '2110031',
     'ny__': '0022111',
     'ny_n': '0022111',
     'ny_y': '0022111',
     'nyn_': '0022111',
     'nynn': '0022111',
     'nyny': '0022111',
     'nyy_': '0022111',
     'nyyn': '0022111',
     'nyyy': '0022111',
     'y___': '0010011',
     'y__n': '0010011',
     'y__y': '0010011',
     'y_n_': '0010011',
     'y_nn': '0010011',
     'y_ny': '0010011',
     'y_y_': '0010011',
     'y_yn': '0010011',
     'y_yy': '0010011',
     'yn__': '0010011',
     'yn_n': '0010011',
     'yn_y': '0010011',
     'ynn_': '0010011',
     'ynnn': '0010011',
     'ynny': '0010011',
     'yny_': '0010011',
     'ynyn': '0010011',
     'ynyy': '0010011',
     'yy__': '0010011',
     'yy_n': '0010011',
     'yy_y': '0010011',
     'yyn_': '0010011',
     'yynn': '0010011',
     'yyny': '0010011',
     'yyy_': '0010011',
     'yyyn': '0010011',
     'yyyy': '0010011'})

# ny nn,ny,yn,yy
parts['ny nn,ny,yn,yy'] = (
    'ny', ['', 'n', 'y'], ['nn', 'ny', 'yn', 'yy'], 'nyynyynynnynynyynynyynynny',
    {'___': '21131133003220000400004442',
     '__n': '21131133003224444100001002',
     '__y': '21131133003220000441144002',
     '_n_': '21133331001220000400004442',
     '_nn': '21133331001224444100001002',
     '_ny': '21133331001220000441144002',
     '_y_': '21100003333220000400004442',
     '_yn': '21100003333224444100001002',
     '_yy': '21100003333220000441144002',
     'n__': '22400004442210000131133003',
     'n_n': '22221131001224444221133003',
     'n_y': '22441144002210000131133003',
     'nn_': '22400004442210000133331001',
     'nnn': '22221131001224444223331001',
     'nny': '22441144002210000133331001',
     'ny_': '22400004002233112241142233',
     'nyn': '22100001002233112244442233',
     'nyy': '22100001004410000144223333',
     'y__': '41144221001310000133322004',
     'y_n': '44221122004422333100001322',
     'y_y': '00004221001310000133322444',
     'yn_': '41144221001330000331122004',
     'ynn': '44221122004422113300003322',
     'yny': '00004221001330000331122444',
     'yy_': '41144223333210000100002004',
     'yyn': '44221121001233113322441001',
     'yyy': '00004223333210000100002444'})

# ny ny,yy
parts['ny ny,yy'] = (
    'ny', ['', 'n', 'y'], ['ny', 'yy'], 'ynnynyynyynnynyynynyyn',
    {'___': '2004000042221000012332',
     '__n': '2002211000022444422332',
     '__y': '2001000012221000012332',
     '_n_': '2004000042233000033112',
     '_nn': '2002211333322444420000',
     '_ny': '2001000012233000033112',
     '_y_': '2004000042221000010000',
     '_yn': '2002211000022444420000',
     '_yy': '2001000012221000010000',
     'n__': '3003311224004000022113',
     'n_n': '3003311221001444422113',
     'n_y': '3003311221001000022113',
     'nn_': '1001311224004000022333',
     'nnn': '1001311221001444422333',
     'nny': '1001311221001000022333',
     'ny_': '3322000044002211330000',
     'nyn': '3322444000042211330000',
     'nyy': '3322000011002211330000',
     'y__': '4002211224002233220000',
     'y_n': '2221000011001233224444',
     'y_y': '2221000011001233220000',
     'yn_': '4002211333322000040000',
     'ynn': '2231000013003311224444',
     'yny': '2231000013003311220000',
     'yy_': '4002211000022000040000',
     'yyn': '2221000011001000024444',
     'yyy': '2221000011001000020000'})

# yn ny,yy
parts['yn ny,yy'] = (
    'yn', ['', 'n', 'y'], ['ny', 'yy'], 'yynyynynnynyynynyynynn',
    {'___': '2410014112233221001211',
     '__n': '2220010000133224444211',
     '__y': '2210010000233221001211',
     '_n_': '2410014112200331001332',
     '_nn': '2220033113300224444211',
     '_ny': '2210010000200331001332',
     '_y_': '2410014112200221001211',
     '_yn': '2220010000100224444211',
     '_yy': '2210010000200221001211',
     'n__': '0022410000142231001311',
     'n_n': '0022223113300224444223',
     'n_y': '0022210000100231001311',
     'nn_': '0033322114100141001223',
     'nnn': '0033322112100124444223',
     'nny': '0033322112100121001223',
     'ny_': '0022410000142231001311',
     'nyn': '0022223322444422003311',
     'nyy': '0022210000100231001311',
     'y__': '4220010000133221001411',
     'y_n': '0044442222100122332211',
     'y_y': '0010012222100122332211',
     'yn_': '4220033113300221001411',
     'ynn': '0044442233100133002211',
     'yny': '0010012233100133002211',
     'yy_': '4220010000100221001411',
     'yyn': '0044442222100121001211',
     'yyy': '0010012222100121001211'})

# yn nn,yn
parts['yn nn,yn'] = (
    'yn', ['', 'n', 'y'], ['nn', 'yn'], 'yynyynyynynnynynnynyyn',
    {'___': '2220030022442200003002',
     '__n': '2210010020000300003002',
     '__y': '2440044220000300003002',
     '_n_': '2220010010000224421001',
     '_nn': '2210010020000100001002',
     '_ny': '2440044220000100001002',
     '_y_': '2220010013333224421001',
     '_yn': '2210010023333100001002',
     '_yy': '2440044223333100001002',
     'n__': '0022210012442200003003',
     'n_n': '0022210010000200003003',
     'n_y': '0022440044112200003003',
     'nn_': '0010010022442100001002',
     'nnn': '0010010022112100001002',
     'nny': '0010010022114400004422',
     'ny_': '0022210012442233331001',
     'nyn': '0022210010000233331001',
     'nyy': '0022440044112233331001',
     'y__': '4220030030000221144004',
     'y_n': '0044220030000300002244',
     'y_y': '4220030030000224441001',
     'yn_': '4220010010000221144004',
     'ynn': '0044220010000100002244',
     'yny': '4220010010000224441001',
     'yy_': '4220010013333221144004',
     'yyn': '0044220010000133332244',
     'yyy': '4220010013333224441001'})

# ny ny
parts['ny ny'] = (
    'ny', ['', 'n'], ['ny'], 'ynyynynyynynnynn',
    {'__': '1000012332100100',
     '_n': '1000012113300332',
     '_y': '1000012112100100',
     'n_': '1000010000300300',
     'nn': '1000013332100123',
     'ny': '1000010000100100',
     'y_': '2233210000100200',
     'yn': '2211330000332200',
     'yy': '2211210000100200'})

# yn ny
parts['yn ny'] = (
    'yn', ['', 'n'], ['ny'], 'ynnynyynynyynynn',
    {'__': '0000233221001211',
     '_n': '0000200331001332',
     '_y': '0000200221001211',
     'n_': '0000100131001311',
     'nn': '0000333221001223',
     'ny': '0000100131001311',
     'y_': '2222100122332211',
     'yn': '2233100133002211',
     'yy': '2222100121001211'})

# yn yn
parts['yn yn'] = (
    'yn', ['', 'y'], ['yn'], 'yynyynynnynynnyn',
    {'__': '2210012332100001',
     '_n': '2210010000100001',
     '_y': '2330033112100001',
     'n_': '0022210000123322',
     'nn': '0022210000100002',
     'ny': '0022330000331122',
     'y_': '0010010000300003',
     'yn': '0010010000100001',
     'yy': '0010013333100001'})

# ny y,ny
parts['ny y,ny'] = (
    'ny', ['', 'n'], ['y', 'ny'], 'ynyynynyynynnynn',
    {'__': '2000022332100100',
     '_n': '2000022113300332',
     '_y': '2000022112100100',
     'n_': '1000012222300300',
     'nn': '1000013332200223',
     'ny': '1000012222100100',
     'y_': '2233210000100200',
     'yn': '2211330000332200',
     'yy': '2211210000100200'})

# yn n,yn
parts['yn n,yn'] = (
    'yn', ['', 'y'], ['n', 'yn'], 'yynyynynnynynnyn',
    {'__': '2210012332200002',
     '_n': '2210010000200002',
     '_y': '2330033112200002',
     'n_': '0022210000123322',
     'nn': '0022210000100002',
     'ny': '0022330000331122',
     'y_': '0010010000322223',
     'yn': '0010010000322223',
     'yy': '3220022333100001'})

# ny ny,yn
parts['ny ny,yn'] = (
    'ny', ['', 'n', 'y'], ['ny', 'yn'], 'ynnynnynnynyynyynyyn',
    {'___': '20010014422110000332',
     '__n': '20010010022110000332',
     '__y': '20044440022110000332',
     '_n_': '20010014422113333112',
     '_nn': '20010010022113333112',
     '_ny': '20044440022113333112',
     '_y_': '20010014422110000112',
     '_yn': '20010010022110000112',
     '_yy': '20044440022110000112',
     'n__': '30033224410000122113',
     'n_n': '30033220010000122113',
     'n_y': '30033220044114422113',
     'nn_': '10013224410000122333',
     'nnn': '10013220010000122333',
     'nny': '10013220044114422333',
     'ny_': '33224422310000130000',
     'nyn': '33220022310000130000',
     'nyy': '33220022332244114422',
     'y__': '22220040022332244114',
     'y_n': '22210010024422332244',
     'y_y': '44422210012332240000',
     'yn_': '22330033210000124114',
     'ynn': '22330033210000120000',
     'yny': '44422330033112240000',
     'yy_': '22210010010000124114',
     'yyn': '22210010010000120000',
     'yyy': '44422210010000240000'})

# nn ny,yn,yy
parts['nn ny,yn,yy'] = (
    'nn', ['', 'n', 'y'], ['ny', 'yn', 'yy'], 'nnynnynyynynyynnnynnynnynn',
    {'___': '21100113322000000400444200',
     '__n': '21100113322444001100114200',
     '__y': '21100113322000000444400200',
     '_n_': '22200400004000044223300332',
     '_nn': '22200200002444004223300332',
     '_ny': '22200442244000000223300332',
     '_y_': '21100113322000000400444200',
     '_yn': '21100113322444001100114200',
     '_yy': '21100113322000000444400200',
     'n__': '32200400004000044223300300',
     'n_n': '32200200002444004223300300',
     'n_y': '32200442244000000223300300',
     'nn_': '31100113322000000400444223',
     'nnn': '31100113322444001100114223',
     'nny': '31100113322000000444400223',
     'ny_': '00332200004000000444223300',
     'nyn': '00332244411000000114223300',
     'nyy': '00332200004000044400223300',
     'y__': '00221100001133002200400444',
     'y_n': '00222244442233001100112200',
     'y_y': '00221100001133002200444400',
     'yn_': '00223300003000032200400444',
     'ynn': '00222244442000023300332200',
     'yny': '00223300003000032200444400',
     'yy_': '00221100001000012200400444',
     'yyn': '00222244411000000100100114',
     'yyy': '00221100001000012200444400'})

# The part to play on reaching each little set of pages.
bring = {'n': 'gather n',
 'nn': 'gather n',
 'nnn': 'gather n',
 'nnnn': 'gather n',
 'nnnnn': 'gather n',
 'nnnnnn': 'nn ny,yn,yy',
 'nnnnny': 'ny ny,yn',
 'nnnny': 'gather y',
 'nnnnyn': 'yn n,yn',
 'nnnnyy': 'ny y,ny',
 'nnny': 'gather y',
 'nnnyn': 'gather y',
 'nnnynn': 'yn yn',
 'nnnyny': 'yn yn',
 'nnnyy': 'gather n',
 'nnnyyn': 'yn ny',
 'nnnyyy': 'ny ny',
 'nny': 'gather y',
 'nnyn': 'gather y',
 'nnynn': 'yn nn,yn',
 'nnyny': 'yn nn,yn',
 'nnyy': 'gather y',
 'nnyyn': 'yn ny,yy',
 'nnyyy': 'ny ny,yy',
 'ny': 'gather y',
 'nyn': 'gather y',
 'nynn': 'yn nn,ny,yn,yy',
 'nyny': 'yn nn,ny,yn,yy',
 'nyy': 'gather y',
 'nyyn': 'yn nn,ny,yn,yy',
 'nyyy': 'ny nn,ny,yn,yy',
 'y': 'gather y',
 'yn': 'gather y',
 'ynn': 'yn nn,ny,yn,yy',
 'yny': 'yn nn,ny,yn,yy',
 'yy': 'gather y',
 'yyn': 'yn nn,ny,yn,yy',
 'yyy': 'yy nn,ny,yn,yy'}


def conduct(piece):
    upper, local, ends, notes, rows = piece
    # Collapse untouched stretches of the open path. Each upper slip
    # is already open to its assigned side. Its other side is usable
    # as a detour, where we needn't read or touch anything further.
    touched = [upper[:i] for i in range(len(upper))] + [upper+p for p in local]
    targets = [upper+p for p in ends]
    assert len(touched) == len(set(touched))
    assert set(rows) == {''.join(v) for v in product('_yn', repeat=len(local))}
    decision = {}
    for start, moves in rows.items():
        assert len(moves) == len(notes)
        desk = dict(zip(touched, upper+start))
        saved = desk.copy()
        history, seen, undo = [], set(), []
        def exposed(p):
            return all(desk[p[:j]] == c for j, c in enumerate(p))
        for j, (letter, digit) in enumerate(zip(notes, moves)):
            here = tuple(desk[p] if exposed(p) else '.' for p in touched)
            history.append(here)
            # Same observations to date must always give the same action.
            assert decision.setdefault(tuple(history), digit) == digit
            seen.update(p for p in targets if exposed(p))
            p = touched[int(digit)]
            assert exposed(p) and desk[p] in ('_',letter)
            desk[p] = letter if desk[p] == '_' else '_'
            undo.append((p,letter))
        seen.update(p for p in targets if exposed(p))
        assert seen == set(targets)
        if not ends:
            # In the middle, when we set out for the two child visits.
            assert all(desk[upper[:i]] == c for i,c in enumerate(upper))
            assert desk[upper] == '_'
            # The visits will each put everything back. Rewind our own
            # actual choices of numbered slip in reverse order.
            for p,letter in reversed(undo):
                assert exposed(p) and desk[p] in ('_',letter)
                desk[p] = letter if desk[p] == '_' else '_'
        assert desk == saved
    return len(rows)


def tour(s, used, read):
    # Return the one word heard from outside. Read on first exposure.
    read.add(s)
    if s:
        used.add(s)
        upper, local, ends, notes, _ = parts[bring[s]]
        # Find these upper slips in order, ignoring the rest.
        k = 0
        for c in upper:
            k = s.index(c,k) + 1
        assert all(s+t in questions-last for t in local)
        if ends:
            # Every permitted local question is a prefix of an end.
            assert all(any(p.startswith(t) for p in ends) for t in local)
            assert all(s+p in last for p in ends)
            read.update(s+t for t in local+ends)
            return notes
    else:
        notes = ''
    # At the junction it is always the same blank question.
    # Touching a slip to borrow it would also have exposed its previous
    # answer. The reader records the first one, ignoring later changes.
    assert s+'y' in questions and s+'n' in questions
    high = tour(s+'y', used, read)
    low = tour(s+'n', used, read)
    return notes+'y'+high+'yn'+low+'n'+notes[::-1]


def bill():
    count = Counter(''.join(c for c in 'yn' if p+c in questions) for p in questions)
    assert count['yn'] == 52 and count[''] == 53 and count['y']+count['n'] == 21
    counts = [1]
    for _ in range(21):
        counts = [sum(counts[k-i] for i in range(3) if 0 <= k-i < len(counts))
                  for k in range(len(counts)+2)]
    assert sum(counts)*3**104 == 3**125
    print('Shortest rounds in taps, even totals from', 208, 'through', 292)
    assert sum(all(p+c in last for c in 'yn') for p in questions) == 17
    print('Ways to make 250', counts[21], 'times three to the 104')


# A complete reading through the exposed slips, using the checked score.
# The optional change gives a second register at a specified break.
def walk(given, change=None):
    book = given.copy()
    assert set(book) == questions and book[''] == '_'
    score, record, looks = [], {}, []

    def see():
        exposed = {}
        q = ''
        while q in book:
            a = book[q]
            exposed[q] = a
            record.setdefault(q, a)
            if a == '_':
                break
            q += a
        if 'nn' in exposed and len(score) <= 333:
            looks.append((len(score), exposed['nn']))
        return exposed

    view = see()

    def press(p, c):
        nonlocal book, view
        if change and len(score) == change[0]:
            assert book == change[1]
            book = change[2].copy()
            assert all(book[s] == v for s, v in view.items())
        assert p in view and view[p] in ('_', c)
        assert p not in last
        score.append((c, '+' if view[p] == '_' else '-', p))
        book[p] = c if book[p] == '_' else '_'
        view = see()

    def visit(p):
        moves = []
        if p:
            upper, local, ends, notes, rows = parts[bring[p]]
            index, path = 0, []
            for c in upper:
                index = p.index(c, index)
                path.append(p[:index])
                index += 1
            where = [p+t for t in local]
            path.extend(where)
            known = {}
            for i, c in enumerate(notes):
                for j, q in enumerate(where):
                    if q in view:
                        known.setdefault(j, view[q])
                # Only consult the columns we've been able to read.
                digit, = {row[i] for key, row in rows.items()
                          if all(key[j] == x for j, x in known.items())}
                target = path[int(digit)]
                moves.append((target, c))
                press(target, c)
            if ends:
                return
        assert view[p] == '_'
        for c in 'yn':
            press(p, c)
            visit(p+c)
            press(p, c)
        for q, c in reversed(moves):
            press(q, c)

    visit('')
    assert len(score) == 770 and len(record) == 126
    assert ''.join(v[0] for v in score) == tour('', set(), set())
    if not change:
        assert record == given == book
    return score, looks, record, book


def hotel(note, next_page='_'):
    book = dict.fromkeys(questions, '_')
    for guest in ('yynnnn', 'nyynnnn'):
        for i in range(1, len(guest)):
            book[guest[:i]] = guest[i]
    book['nn'], book['nnn'] = note, next_page
    return book


def exchange():
    given = [hotel(a) for a in 'yn']
    a, b = [walk(x)[0] for x in given]
    assert a[:333] == b[:333]
    assert a[333] == ('n', '-', '') and b[333] == ('n', '+', 'nnn')
    assert sum(x[1] != y[1] for x, y in zip(a, b)) == 50
    assert [next(i+1 for i,v in enumerate(s) if v[2] == 'nn')
            for s in (a, b)] == [336, 335]
    at = [x.copy() for x in given]
    possible = []
    for i, (c, _, p) in enumerate(a[:333], 1):
        for x in at:
            x[p] = c if x[p] == '_' else '_'
        if i > 232 and (at[0][''] != 'n' or at[0]['n'] != 'n'):
            possible.append(i)
        if i != 305:
            continue
        assert all(x[''] == 'n' and x['n'] == '_' for x in at)
        for j in (0, 1):
            score, looks, first, final = walk(given[j], (305, at[j], at[1-j]))
            assert first == given[j] and final == given[1-j]
            assert score == (b, a)[j]
            assert looks[:-1] == [(k, first['nn']) for k in (232, 276, 281, 304)]
            assert looks[-1] == (333, final['nn'])
    assert len(possible) == 97 and possible[0] == 233 and possible[-1] == 332
    print(len(possible), 'places for the half turn. Checked both porters at 305.')


def check():
    if not __debug__: raise SystemExit('Please run with assertions on.')
    assert len(questions) == 126 and len(last) == 53
    assert all(s[:-1] in questions for s in questions)
    assert set(bring.values()) == set(parts)
    total = sum(map(conduct,parts.values()))
    used, read = set(), set()
    heard = tour('',used,read)
    assert used == set(bring) and read == questions
    assert len(heard) == 770
    bill()
    exchange()
    print(len(parts), 'pieces,',total,'local starts checked')
    print(len(read)-1,'hidden questions read,',len(last),'last questions untouched')
    print(len(heard),'taps,',heard.count('y'),'high and',heard.count('n'),'low')
    print('\n'.join(heard[k:k+70] for k in range(0,len(heard),70)))
    return heard


if __name__ == '__main__':
    check()
