import json, re

html = open('index.html').read()

# ---- 1. fix Cornus classification in embedded data ----
m = re.search(r'const PLANTS = (\[.*?\]);\n', html, re.S)
data = json.loads(m.group(1))
for p in data:
    g = p['s'].split()[0]
    if g == 'Cornus' and p['s'] != 'Cornus canadensis':
        p['t'] = 'Broadleaf Trees' if p['s'].split()[1] in ('alternifolia','florida') else 'Shrubs'
html = html.replace(m.group(1), json.dumps(data, separators=(',',':'), ensure_ascii=False))

# ---- 2. CSS ----
css = '''
  .info-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(255px, 1fr)); gap: 0.9rem; margin: 1.1rem 0 0.5rem; }
  .info-box { background: var(--card); border: 1px solid var(--border); border-top: 4px solid var(--green); border-radius: 12px; padding: 1.05rem 1.15rem; }
  .info-box h4 { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.14em; color: var(--ink-soft); margin-bottom: 0.5rem; }
  .info-box p { font-size: 0.9rem; color: var(--ink); }
  .info-box ul { list-style: none; }
  .info-box li { margin: 0.55rem 0; font-size: 0.9rem; }
  .info-box li a { color: var(--green-dark); }
  .info-box li a:hover { color: var(--green); }
  .info-box li .note { color: var(--ink-soft); }

  footer {'''
assert '\n  footer {' in html
html = html.replace('\n  footer {', css, 1)

# ---- 3. panel div after category cards ----
anchor = '<div class="cards" id="cards"></div>'
assert anchor in html
html = html.replace(anchor, anchor + '\n\n  <div class="info-grid" id="catInfo" style="display:none"></div>', 1)

# ---- 4. content ----
info = {
 'Broadleaf Trees': {
  'why': "Maples, oaks, birches and hickories anchor the county's forests and food webs: oaks alone host hundreds of caterpillar species that feed nesting songbirds, and local sugarbushes turn maple sap into syrup every March. The fall color on the Taconic foothills is these trees at work.",
  'grow': "Most are easy in zone 4b/5a: red maple, red oak and shagbark hickory tolerate a wide range of soils. Acorns, nuts and buds feed deer, wild turkeys and woodpeckers; a single mature oak supports more wildlife than an entire lawn.",
  'spots': [[25,'Sugar maple','New York’s state tree and the source of local syrup'],[6303,'Northern red oak','fast-growing keystone wildlife tree'],[1517,'American beech','smooth gray bark; beechnuts feed bears and turkeys']]},
 'Conifers': {
  'why': "Evergreens are the county's winter infrastructure: deer yard under hemlocks, and owls, kinglets and finches shelter in dense conifer cover. Hemlocks shade the Battenkill's feeder brooks, keeping the water cold enough for its famous trout.",
  'grow': "White pine grows fast and easily here; hemlock thrives in cool, moist shade (keep an eye out for hemlock woolly adelgid). Winter cover for songbirds and owls; crossbills and squirrels work the cones for seed.",
  'spots': [[2087,'White pine','the tallest tree in the Northeast woods'],[2085,'Eastern hemlock','shades and cools trout streams'],[2080,'Tamarack','a conifer that drops its needles, glowing gold each fall']]},
 'Shrubs': {
  'why': "Shrubs are the county's hedgerows and streambanks: they hold soil along the Battenkill, buffer pastures, and produce the berry crop that fuels fall songbird migration.",
  'grow': "Among the easiest natives for a 4b/5a garden: elderberry, red-osier dogwood and viburnums establish quickly in ordinary soil (blueberries want it acid). Spring flowers feed native bees; fruit draws thrushes, waxwings and grouse.",
  'spots': [[6470,'Common lowbush blueberry','wild crop of sandy clearings; superb fall color'],[891,'Red-osier dogwood','scarlet winter stems; holds streambanks together'],[2841,'Buttonbush','globe-shaped blooms that pollinators swarm']]},
 'Wildflowers': {
  'why': "The biggest group by far: from spring ephemerals that bloom on the forest floor before the maples leaf out, to the goldenrods and asters that carry pollinators into October. They are the backbone of the county's pollinator food supply.",
  'grow': "Many are garden-ready in 4b/5a with little care: columbine, Joe Pye weed, goldenrods and asters. Milkweeds host monarch caterpillars, goldenrods support over 100 insect species, and hummingbirds work columbine in May.",
  'spots': [[2063,'Bloodroot','spring ephemeral whose seeds are planted by ants'],[153,'Common milkweed','the monarch butterfly’s host plant'],[2583,'Wild columbine','blooms timed to returning hummingbirds']]},
 'Grasses, Sedges & Rushes': {
  'why': "The county's largest plant family group: the sedge family alone tops 140 species here, carpeting forests, fens and wet meadows. Their roots knit streambank and pasture soil together, and seed heads feed sparrows and waterfowl all winter.",
  'grow': "Little bluestem and bottlebrush grass are tough, drought-proof garden grasses; Pennsylvania sedge makes a soft no-mow lawn substitute under trees. Grasses host skipper butterfly caterpillars and shelter ground-nesting birds.",
  'spots': [[2187,'Little bluestem','copper winter color in the poorest, driest soil'],[999,'Pennsylvania sedge','a no-mow groundcover for dry shade'],[2304,'Bottlebrush grass','seed heads like bottle brushes; takes part shade']]},
 'Ferns & Allies': {
  'why': "An ancient lineage, older than flowering plants by some 200 million years: ferns, horsetails, clubmosses and quillworts green the county's ravines and north slopes. Ostrich-fern fiddleheads from river floodplains are a local spring delicacy.",
  'grow': "Unbeatable for deep shade where little else grows, and deer mostly leave them alone. Ostrich and cinnamon fern fill damp shade fast; maidenhair graces rich woodland soil. Fronds shelter toads, salamanders and ground birds.",
  'spots': [[1282,'Ostrich fern','the edible fiddlehead of spring'],[2051,'Cinnamon fern','rusty spore fronds rising from wet shade'],[2546,'Maidenhair fern','fans of leaflets on glossy black stems']]},
 'Orchids': {
  'why': "Thirty-one wild orchid species is a quiet local treasure. Orchids need specific soil fungi just to germinate, so every one you find is a living indicator of intact woods and fens; a number of them are vulnerable or rare in New York.",
  'grow': "Best admired where they grow: transplanted orchids almost always die without their fungal partners, and collecting has erased local populations. Look for them in rich May–June woods; bumblebees pollinate the lady’s slippers.",
  'spots': [[2021,'Pink lady’s slipper','moccasin flower of acid pine woods'],[2000,'Showy orchid','purple-and-white blooms in rich May woods'],[6659,'Lesser purple fringed orchid','fringed midsummer spikes in wet meadows']]},
 'Aquatic Plants': {
  'why': "Pondweeds, water lilies and cattails do the unglamorous work of clean water in the Battenkill watershed: oxygenating ponds, filtering farm runoff, and feeding everything from black ducks to muskrats.",
  'grow': "For a farm pond or wet corner: pickerel weed and cattails establish fast at the margins; white water lily needs still, open water. These beds are nurseries where dragonflies, frogs and fish breed among the stems.",
  'spots': [[1937,'Fragrant white water lily','morning-opening blooms on still water'],[2482,'Pickerel weed','blue summer spikes that bumblebees love'],[3043,'Wide-leaved cattail','a one-plant wetland: food, cover and nest sites']]},
 'Vines': {
  'why': "Vines stitch the county's forest edges and hedgerows together. Grape tangles are prime nesting cover for catbirds and thrashers, and late-season fruit fuels the fall migration.",
  'grow': "Virginia creeper and virgin's bower cover a fence fast in nearly any soil: just give them room. Groundnut, a historic staple wild food, twines through damp thickets. Fruit and dense cover for catbirds, mockingbirds and thrushes.",
  'spots': [[1398,'Groundnut','protein-rich edible tubers; a historic staple food'],[2559,'Virgin’s bower','foamy white August bloom along fences'],[3123,'River grape','bird-planted tangles; fruit for 30+ bird species']]}
}
js = '''const CAT_INFO = ''' + json.dumps(info, ensure_ascii=False) + ''';

const infoEl = document.getElementById('catInfo');
function renderInfo() {
  if (!activeCat) { infoEl.style.display = 'none'; infoEl.innerHTML = ''; return; }
  const d = CAT_INFO[activeCat], col = CATS[activeCat].color;
  const spots = d.spots.map(s =>
    `<li><a href="https://newyork.plantatlas.usf.edu/Plant.aspx?id=${s[0]}" target="_blank" rel="noopener">${s[1]}</a> <span class="note">— ${s[2]}</span></li>`).join('');
  infoEl.innerHTML = `
    <div class="info-box" style="border-top-color:${col}"><h4>Why it matters here</h4><p>${d.why}</p></div>
    <div class="info-box" style="border-top-color:${col}"><h4>In a Shushan garden</h4><p>${d.grow}</p></div>
    <div class="info-box" style="border-top-color:${col}"><h4>Spotlight species</h4><ul>${spots}</ul></div>`;
  infoEl.style.display = 'grid';
}

function setCategory(cat) {'''
old_setcat = '''function setCategory(cat) {'''
assert old_setcat in html
html = html.replace(old_setcat, js, 1)

# call renderInfo from render()
anchor2 = "document.querySelectorAll('.card').forEach(c => c.classList.toggle('active', c.dataset.cat === activeCat));"
assert anchor2 in html
html = html.replace(anchor2, anchor2 + '\n  renderInfo();', 1)

# scroll to the info panel instead of the search box
old_scroll = "if (cat) document.getElementById('search').scrollIntoView({ behavior: 'smooth', block: 'center' });"
assert old_scroll in html
html = html.replace(old_scroll, "if (cat) infoEl.scrollIntoView({ behavior: 'smooth', block: 'center' });", 1)

open('index.html','w').write(html)
print('panels added')
