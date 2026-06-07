import json
plants = json.load(open('plants_raw.json'))

FERN_FAMS = {'Aspleniaceae','Athyriaceae','Blechnaceae','Cystopteridaceae','Dennstaedtiaceae',
'Diplaziopsidaceae','Dryopteridaceae','Equisetaceae','Isoetaceae','Lycopodiaceae','Onocleaceae',
'Ophioglossaceae','Osmundaceae','Polypodiaceae','Pteridaceae','Selaginellaceae','Thelypteridaceae','Woodsiaceae'}
CONIFER_FAMS = {'Pinaceae','Cupressaceae','Taxaceae'}
GRAM_FAMS = {'Poaceae','Cyperaceae','Juncaceae'}
AQUATIC_FAMS = {'Potamogetonaceae','Haloragaceae','Hydrocharitaceae','Ceratophyllaceae','Nymphaeaceae',
'Cabombaceae','Alismataceae','Pontederiaceae','Typhaceae','Lentibulariaceae','Eriocaulaceae','Elatinaceae','Menyanthaceae'}

TREE_GEN = {'Acer','Betula','Carpinus','Ostrya','Castanea','Fagus','Quercus','Carya','Juglans',
'Fraxinus','Liriodendron','Nyssa','Platanus','Populus','Tilia','Ulmus','Prunus','Amelanchier',
'Crataegus','Malus','Sassafras'}
SHRUB_GEN = {'Alnus','Corylus','Salix','Rhus','Ilex','Aronia','Rosa','Rubus','Spiraea','Dasiphora',
'Ribes','Hamamelis','Lindera','Dirca','Comptonia','Myrica','Cephalanthus','Ceanothus','Rhamnus',
'Zanthoxylum','Staphylea','Sambucus','Viburnum','Diervilla','Lonicera','Kalmia','Rhododendron',
'Vaccinium','Gaylussacia','Andromeda','Chamaedaphne','Arctostaphylos','Lyonia','Toxicodendron',
'Epigaea','Gaultheria','Decodon'}
VINE_GEN = {'Celastrus','Menispermum','Humulus','Vitis','Parthenocissus','Smilax','Clematis',
'Apios','Amphicarpaea','Calystegia','Cuscuta','Echinocystis','Sicyos','Adlumia'}
AQUATIC_GEN = {'Lemna','Spirodela','Wolffia','Calla','Callitriche','Hippuris','Subularia'}

# species-level overrides
OVERRIDE = {
 'Toxicodendron radicans':'Vines','Lonicera dioica':'Vines','Lonicera hirsuta':'Vines',
 'Fallopia scandens':'Vines','Fallopia cilinodis':'Vines',
 'Salix nigra':'Trees','Salix amygdaloides':'Trees','Prunus pumila':'Shrubs','Prunus susquehanae':'Shrubs',
 'Betula pumila':'Shrubs','Zizania aquatica':'Aquatic Plants','Zizania palustris':'Aquatic Plants',
}

def classify(p):
    sci, fam = p['sci'], p['family']
    gen = sci.split()[0]
    if sci in OVERRIDE: return OVERRIDE[sci]
    if fam in FERN_FAMS: return 'Ferns & Allies'
    if fam in CONIFER_FAMS: return 'Conifers'
    if fam == 'Orchidaceae': return 'Orchids'
    if gen in VINE_GEN: return 'Vines'
    if gen in AQUATIC_GEN or fam in AQUATIC_FAMS: return 'Aquatic Plants'
    if fam in GRAM_FAMS: return 'Grasses, Sedges & Rushes'
    if gen in TREE_GEN: return 'Trees'
    if gen in SHRUB_GEN: return 'Shrubs'
    return 'Wildflowers'

from collections import Counter
out = []
for p in plants:
    t = classify(p)
    pid = p['url'].split('id=')[-1] if 'id=' in p['url'] else ''
    out.append({'s': p['sci'], 'c': p['common'], 'f': p['family'], 't': t, 'i': pid})
cnt = Counter(o['t'] for o in out)
for k,v in cnt.most_common(): print(k, v)
print('total', len(out))
json.dump(out, open('plants_classified.json','w'), separators=(',',':'))
