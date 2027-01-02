const fire = ['D4-S-K6','D4-S-K3','D4-R-K6','D4-R-K3','D7-S-K6','D7-S-K3','D7-R-K6','D7-R-K3']
const archive = ['K3-70','K3-80','K6-70','K6-80','A-70','A-80','B-70','B-80','I1-70','I1-80','I1N-70','I1N-80']
const d7 = ['D7-A-K3','D7-A-K6']
const windowLayouts = ['L3-A','L3-C','L3-D','L6-A','L6-C','L6-D']
const lighting = ['den','vecer']
const seriesL = windowLayouts.flatMap(id=>lighting.map(light=>id+'-'+light))
const bases = [...fire,...d7,'A-65',...archive,'A2-65','A2-70','A2-80',...windowLayouts]
const baseId = id => id.replace(/-(?:den|vecer)$/, '')
const lit = (id,mode) => baseId(id)+(mode==='vecer' ? '-vecer' : id.startsWith('L') ? '-den' : '')
const livingVariants = bases.flatMap(id=>lighting.map(mode=>lit(id,mode)))
const layouts = {}
for (const v of bases) (layouts[v[0]] ??= []).push(v)
const families = Object.keys(layouts).sort()
const angles = ['sofa','vstup','kuchyna','sporak','drez','celok','jedalen','terasa']
const kitchenViews = ['sporak','drez']
function extras(v) {
  if (archive.includes(v)) return ['salon','chodba','hala','stol','roh','navrat',...(v.startsWith('K6-')?[]:['pevna'])]
  if (d7.includes(v)) return ['hlbka']
  if (seriesL.includes(v)) return ['okno','krb']
  return []
}
function available(v) { return [...angles,...extras(v),"podorys"] }
const studies = {"linka":{"name":"Kuchynská linka","views":{"kitchen-v2":["Od jedálne","png"],"kitchen":["Prvá verzia","png"],"kuchyna":["Štúdia linky","png"],"k2":["Pracovná doska","jpg"],"kv":["Pohľad spredu","jpg"],"terrace-angle-v":["Od terasy","jpg"],"kuchyna-nacrt":["Náčrt linky","png"],"kuchyna-polostrov":["Polostrov","png"],"kuchyna-jedalen":["Kuchyňa a jedáleň","png"],"clearances":["Odstupy","png"],"podorys":["Pôdorys","png"]}},"dub":{"name":"Dubová lavica","views":{"oak-dining-final":["Od vstupu","png"],"oak-kitchen-final":["Z kuchyne","png"],"living-room-wide-v":["Širší záber","jpg"],"quick":["Celá zostava","jpg"],"bench-study":["Rozmery","png"],"b2":["Alternatíva","jpg"],"podorys":["Pôdorys","png"]}},"stol":{"name":"Stôl a stoličky","views":{"six-chairs-view":["Šesť stoličiek","png"],"dining-v2":["Stôl pri stene","png"],"dining":["Pôvodný stôl","jpg"],"six-seat-plans":["Porovnanie","png"],"sp":["Možnosti sedenia","jpg"],"spreview":["Prehľad návrhov","jpg"],"podorys":["Pôdorys","png"]}},"lavica":{"name":"Lavica do L","views":{"full-l-view":["Dlhá lavica","png"],"from-kitchen-view":["Z kuchyne","png"],"terrace-l-view":["Od terasy","png"],"bench":["Krátka lavica","jpg"],"side":["Zboku","jpg"],"l-bench":["Verzia L","png"],"l-side":["Verzia L zboku","png"],"full-l-plan":["Dlhá lavica · plán","png"],"bench-plan":["Krátka lavica · plán","png"],"bp":["Rozmery I","jpg"],"bp2":["Rozmery II","jpg"],"podorys":["Pôdorys","png"]}},"priehlady":{"name":"Výhľady a priechody","views":{"view-hob-v":["Od sporáka","jpg"],"view-sink-v":["Od drezu","jpg"],"view-peninsula-v":["Od polostrova","jpg"],"view-entry-v":["Od vstupu","jpg"],"priechod":["Priechod","png"],"threshold-v2":["Prah","png"],"living-v2":["Pohľad na dvere","png"],"living":["Od stola","jpg"],"podorys":["Pôdorys","png"]}},"koncepty":{"name":"Úvodné koncepty","views":{"koncept-1":["Od stola","png"],"koncept-2":["Pozdĺž linky","png"],"koncept-3":["Od jedálne","png"],"podorys":["Pôdorys","png"]}},"podorysy":{"name":"Pracovné výkresy","views":{"check":["Priechod","png"],"fp":["Lavica I","jpg"],"pf":["Lavica II","jpg"],"prev":["Odstupy","png"],"test":["Štúdia","jpg"],"tail":["Detail","jpg"],"podorys":["Pôdorys","png"]}},"dub-test":{"name":"Dub a svetlo","views":{"oak-dining-bm":["Oak dining bm","jpg"],"oak-dining-bm-16":["Oak dining bm","png"],"oak-dining-clean":["Oak dining clean","png"],"oak-dining-final-18":["Oak dining final","jpg"],"oak-dining-nl":["Oak dining nl","jpg"],"oak-dining-nl-20":["Oak dining nl","png"],"oak-dining-preview":["Oak dining preview","jpg"],"oak-dining-render":["Oak dining render","png"],"oak-dining-v":["Oak dining v","jpg"],"oak-dining-view":["Oak dining view","png"],"oak-dining":["Oak dining","png"],"oak-kitchen-bm":["Oak kitchen bm","jpg"],"oak-kitchen-bm-28":["Oak kitchen bm","png"],"oak-kitchen-clean":["Oak kitchen clean","png"],"oak-kitchen-final-30":["Oak kitchen final","jpg"],"oak-kitchen-nl":["Oak kitchen nl","jpg"],"oak-kitchen-nl-32":["Oak kitchen nl","png"],"oak-kitchen-oak":["Oak kitchen oak","png"],"oak-kitchen-preview":["Oak kitchen preview","jpg"],"oak-kitchen-render":["Oak kitchen render","png"],"oak-kitchen-v":["Oak kitchen v","jpg"],"oak-kitchen-view":["Oak kitchen view","png"],"oak-kitchen":["Oak kitchen","png"],"podorys":["Pôdorys","png"]},"archive":true},"kamera-test":{"name":"Výhľady","views":{"terrace-angle-nl":["Terrace angle nl","png"],"terrace-angle-render":["Terrace angle render","png"],"terrace-angle":["Terrace angle","png"],"threshold":["Threshold","png"],"view-entry-nl":["View Entry nl","png"],"view-entry-render":["View Entry render","png"],"view-entry":["View Entry","png"],"view-hob-nl":["View Hob nl","png"],"view-hob-render":["View Hob render","png"],"view-hob":["View Hob","png"],"view-peninsula-nl":["View Peninsula nl","png"],"view-peninsula-render":["View Peninsula render","png"],"view-peninsula":["View Peninsula","png"],"view-sink-nl":["View Sink nl","png"],"view-sink-render":["View Sink render","png"],"view-sink":["View Sink","png"],"rev-counter":["rev Counter","png"],"rev-entry":["rev Entry","png"],"rev-hob":["rev Hob","png"],"rev-peninsula":["rev Peninsula","png"],"rev-sink":["rev Sink","png"],"podorys":["Pôdorys","png"]},"archive":true},"proces":{"name":"Ďalšie skúšky","views":{"bench-2":["Bench","png"],"dining-5":["Dining","png"],"from-kitchen":["From kitchen","jpg"],"from-kitchen-8":["From kitchen","png"],"full-l":["Full L","jpg"],"full-l-11":["Full L","png"],"side-41":["Side","png"],"six-chairs":["Six chairs","jpg"],"six-chairs-44":["Six chairs","png"],"terrace-l":["Terrace L","jpg"],"terrace-l-47":["Terrace L","png"],"living-101":["Living","png"],"living-room-wide-nl":["Living room wide nl","png"],"living-room-wide-render":["Living room wide render","png"],"living-room-wide":["Living room wide","png"],"testa":["testA","png"],"testb":["testB","png"],"testc":["testC","png"],"testd":["testD","png"],"teste":["testE","png"],"testf":["testF","png"],"podorys":["Pôdorys","png"]},"archive":true}}
const rooms = {
  detska: {name:'Detská izba', variants:['1','1B','1C','2A','2B','3'], views:['dvere','okno'], ext:'png'},
  technicka: {name:'Technická miestnosť', variants:['A','C','D'], views:['dvere','stred','bojler'], ext:'jpg'},
  kuchyna: { name:'Kuchyňa a jedáleň',variants:Object.keys(studies),views:['kitchen-v2'],ext:'jpg'},
  obyvacka: {
    name:'Obývačka',
    variants:livingVariants, views:angles, available, ext:'jpg'
  }
}
const labels = {podorys:'Pôdorys',
  sporak:'Od sporáka', drez:'Od drezu', krb:'Pri krbe', hlbka:'Z hĺbky kuchyne', kuchyna:'Z kuchyne', vstup:'Od vstupu', celok:'Celkový pohľad', jedalen:'K jedálni',
  salon:'Cez obývačku', chodba:'Z chodby', hala:'Z haly', stol:'Od stola',
  roh:'Z jedálenského kúta', navrat:'K chodbe', terasa:'Od terasy', pevna:'Pevná kamera K6',
  sofa:'Zo sedačky',dvere:'Od dverí',okno:'Od okna',stred:'Zo stredu',bojler:'K bojleru'}
const paths = {
  arrow:'M5 12h14m-7-7 7 7-7 7', back:'M19 12H5m7-7-7 7 7 7',
  grid:'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
  list:'M3 5h3m4 0h11M3 12h3m4 0h11M3 19h3m4 0h11',
  sofa:'M4 11V8q0-3 3-3h10q3 0 3 3v3M5 18v2m14-2v2M6 14h12v-2a2 2 0 0 1 4 0v4q0 2-2 2H4q-2 0-2-2v-4a2 2 0 0 1 4 0Z',
  share:'M8 12H3m9 3V3m-5 5 5-5 5 5M3 12v9h18v-9h-5',
  expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',
  close:'M5 5l14 14M19 5 5 19'
}
const icon = key => `<svg aria-hidden="true" viewBox="0 0 24 24"><path d="${paths[key]}"/></svg>`
const main = document.querySelector('main'), nav = document.querySelector('nav')
const dialog = document.querySelector('dialog')
const id = location.pathname.split('/').filter(p=>rooms[p]).pop()
const room = rooms[id]
const pill = (key,label) => `<button aria-label="${label}" title="${label}">${icon(key)}</button>`
if (!room) {
  const galleries = Object.values(rooms)
  const count = r => r===rooms.kuchyna ? Object.values(studies).reduce((n,g)=>n+Object.keys(g.views).length,0) : r.available ? r.variants.reduce((n,v)=>n+available(v).length,0)-bases.length : r.variants.reduce((n,v)=>n+(r.available ? r.available(v) : r.views).length,0)
  const total = galleries.reduce((sum,r)=>sum+count(r),0)
  nav.innerHTML = `<span class="dot"></span>${galleries.length} galérie &nbsp; / &nbsp; ${total} pohľadov`
  main.innerHTML = `<div class="heading"><div><small>Galéria interiéru</small><h1>Miestnosti</h1></div>
    <div class="switch">${pill('grid','Mriežka')}${pill('list','Zoznam')}</div></div>
    <div class="cards">${Object.entries(rooms).map(([key,r])=>`
      <a class="card" href="${key}/"><img src="${key}/preview/${r.variants[0]}-${r.views[0]}.jpg" alt="">
      <div><h2>${r.name}</h2><span>${r===rooms.kuchyna?'7 tém · 50 záberov a výkresov · 65 v archíve · 10 pôdorysov':r.available ? bases.length+' podvariantov · 8 pohľadov · deň a večer · 32 pôdorysov' : r.variants.length+' '+(r.variants.length===3?'varianty':'variantov')+' · '+count(r)+' pohľadov'}</span></div>
      <mark>${icon('arrow')}</mark></a>`).join('')}</div>`
  const buttons = main.querySelectorAll('button')
  function layout(i) {
    main.classList.toggle('rows',i===1)
    buttons.forEach((b,j)=>b.setAttribute('aria-pressed',j===i))
  }
  buttons.forEach((b,i)=>b.onclick=()=>layout(i))
  layout(0)
} else if(id==='kuchyna'){
  const groups = Object.keys(studies)
  const items = key=>Object.keys(studies[key].views)
  nav.innerHTML='<a href="../">'+icon('back')+' Miestnosti</a>'
  main.classList.add('open-room','cook')
  main.innerHTML=`<div class="heading"><h1>Kuchyňa a jedáleň</h1><button id="share">${icon('share')}<span>Zdieľať</span></button></div>
  <div class="viewer"><button class="photo" aria-label="Zväčšiť pohľad"><img><mark>${icon('expand')}</mark></button>
  <aside><small>Téma</small><div class="choices"></div>
  <details class="past"><summary>Archív pracovných verzií</summary><div class="choices"></div></details>
  <p id="details"></p><small>Pohľady</small><div class="views"></div>
  <a class="source" href="https://github.com/Luke-1988/achatova/tree/master/sources/kuchyna-obyvacka" target="_blank" rel="noopener">Zdrojové modely a výkresy ↗</a></aside>
  <a class="original" target="_blank" rel="noopener">Otvoriť originál ↗</a></div>`
  dialog.innerHTML=`<button class="zoom" aria-label="Skutočná veľkosť">1∶1</button><img><div>${pill('back','Predchádzajúci pohľad')}<span></span>${pill('arrow','Ďalší pohľad')}${pill('close','Zavrieť')}</div>`
  let current,view,timer
  const photo=main.querySelector('.photo'), full=main.querySelector('.original')
  const share=main.querySelector('#share')
  const remembered={}
  const urlFor=(v,c)=>'?variant='+v+'&view='+c
  function go(v,c){
    history.pushState(null,'',urlFor(v,c))
    draw()
  }
  function step(dir){
    const list=items(current)
    go(current,list[(list.indexOf(view)+dir+list.length)%list.length])
  }
  function draw(){
    const query=new URLSearchParams(location.search)
    current=groups.includes(query.get('variant')) ? query.get('variant') : groups[0]
    const entry=studies[current]
    const list=items(current)
    view=list.includes(query.get('view')) ? query.get('view') : list[0]
    remembered[current]=view
    const [label,ext]=entry.views[view]
    const title=entry.name+' · '+label+(view==='podorys'?' · referenčný návrh témy v mm':'')
    document.title=title+' | Achátová'
    full.href='renders/'+current+'-'+view+'.'+ext
    full.textContent='Otvoriť originál ↗'
    const img=photo.querySelector('img')
    img.onload=()=>{full.textContent='Otvoriť originál ↗　'+img.naturalWidth+' × '+img.naturalHeight}
    for(const i of [img,dialog.querySelector('img')]){i.src=full.href;i.alt=title}
    dialog.querySelector('span').textContent=title
    main.querySelector('#details').textContent=title
    main.querySelector('.past').open=!!entry.archive
    main.querySelectorAll('.choices').forEach((el,i)=>{
      const keys=groups.filter(k=>!!studies[k].archive===!!i)
      el.innerHTML=keys.map(k=>`<button aria-pressed="${current===k}">${studies[k].name}</button>`).join('')
      ;[...el.children].forEach((b,j)=>b.onclick=()=>go(keys[j],view==='podorys'?view:remembered[keys[j]]||items(keys[j])[0]))
    })
    const angles=main.querySelector('.views')
    angles.innerHTML=list.map(c=>`<button aria-pressed="${view===c}"><img loading="lazy" src="preview/${current}-${c}.jpg" alt=""><span>${entry.views[c][0]}</span></button>`).join('')
    ;[...angles.children].forEach((b,i)=>b.onclick=()=>go(current,list[i]))
    share.querySelector('span').textContent='Zdieľať'
  }
  share.onclick=async()=>{
    const url=new URL(urlFor(current,view),location.href).href
    try{await navigator.clipboard.writeText(url);share.querySelector('span').textContent='Skopírované'
      clearTimeout(timer);timer=setTimeout(()=>share.querySelector('span').textContent='Zdieľať',2200)
    }catch{prompt('Odkaz na pohľad',url)}
  }
  photo.onclick=()=>dialog.showModal()
  const [prev,next,close]=dialog.querySelectorAll('div button')
  prev.onclick=()=>step(-1)
  next.onclick=()=>step(1)
  close.onclick=()=>dialog.close()
  const zoom=dialog.querySelector('.zoom')
  zoom.onclick=()=>{zoom.textContent=dialog.classList.toggle('actual')?'Prispôsobiť':'1∶1'}
  dialog.onclose=()=>{dialog.classList.remove('actual');zoom.textContent='1∶1'}
  window.onkeydown=e=>{
    if(e.altKey||e.ctrlKey||e.metaKey)return
    if(e.key==='ArrowRight')step(1)
    if(e.key==='ArrowLeft')step(-1)
  }
  window.onpopstate=draw
  draw()
} else {
  const {name,variants,ext} = room
  const living = Boolean(room.available)
  let views=room.views
  nav.innerHTML = `<a href="../">${icon('back')} Miestnosti</a>`
  main.innerHTML = `<div class="heading"><h1>${name}</h1><button id="share">${icon('share')}<span>Zdieľať</span></button></div>
    <div class="viewer"><button class="photo" aria-label="Zväčšiť pohľad"><img><mark>${icon('expand')}</mark></button>
    <aside><small>Variant</small><div class="choices"></div><small>Pohľad</small><div class="views"></div></aside></div>`
  dialog.innerHTML = `<img><div>${pill('back','Predchádzajúci variant')}<span></span>${pill('arrow','Ďalší variant')}${pill('close','Zavrieť')}</div>`
  const choices = main.querySelector('.choices'), cameras = main.querySelector('.views')
  if (living) {
    main.classList.add('open-room')
    choices.closest('aside').querySelector('small').textContent='Dispozícia'
    choices.insertAdjacentHTML('beforebegin','<div class="groups" role="group" aria-label="Dispozícia"></div><small>Podvariant</small>')
    choices.setAttribute('role','group')
    choices.setAttribute('aria-label','Podvariant')
    choices.insertAdjacentHTML('afterend','<div class="diagonal" role="group" aria-label="Uhlopriečka TV" hidden></div><div class="lighting" role="group" aria-label="Osvetlenie" hidden></div><p id="details" aria-live="polite"></p>')
    main.querySelector('.photo').insertAdjacentHTML('afterend','<a class="original" target="_blank" rel="noopener"></a>')
    dialog.insertAdjacentHTML('afterbegin','<button class="zoom" aria-label="Skutočná veľkosť">1∶1</button>')
    dialog.querySelector('.zoom').onclick=()=>{
      const active=dialog.classList.toggle('actual')
      dialog.querySelector('.zoom').textContent=active?'Prispôsobiť':'1∶1'
      if(active){
        dialog.scrollLeft=(dialog.scrollWidth-dialog.clientWidth)/2
        dialog.scrollTop=(dialog.scrollHeight-dialog.clientHeight)/2
      }
    }
    dialog.onclose=()=>{dialog.classList.remove('actual');dialog.querySelector('.zoom').textContent='1∶1'}
  }
  if(living) cameras.insertAdjacentHTML('afterend','<details class="past"><summary>Archív</summary><div class="views"></div></details>')
  const past=main.querySelector('.past')
  const share = document.querySelector('#share')
  let variant,view,timer
  const lastVariant = {}
  function select(v,c) {
    if(living && !available(v).includes(c)) c='sofa'
    history.pushState(null,'','?variant='+v+'&view='+c)
    render()
  }
  function step(n) {
    const list=living && variant[0]==='A' ? ['A','A2'].map(key=>lit(key+'-'+variant.split('-')[1],variant.endsWith('-vecer')?'vecer':'den')) : living ? layouts[variant[0]].map(id=>lit(id,variant.endsWith('-vecer')?'vecer':'den')) : variants
    select(list[(list.indexOf(variant)+n+list.length)%list.length],view)
  }
  function render() {
    const params = new URLSearchParams(location.search)
    const requested=(params.get('variant')||'').replace(/^A1-/, 'A-')
    variant = variants.includes(requested) ? requested : living && windowLayouts.includes(requested) ? requested+'-den' : variants[0]
    if(living) views=available(variant)
    view = views.includes(params.get('view')) ? params.get('view') : views[0]
    const id=living?baseId(variant):variant
    const isFire=fire.includes(id)
    const isL=seriesL.includes(variant)
    const light=variant.endsWith('-vecer')?'vecer':'den'
    const isA=living && id.startsWith('A')
    const diagonal=id.split('-')[1]
    const group=isA ? ['A','A2'].map(key=>lit(key+'-'+diagonal,light)) : living ? layouts[id[0]].map(v=>lit(v,light)) : variants
    const viewLabel=c=>labels[c]
    if(living){
      const groups=main.querySelector('.groups')
      lastVariant[id[0]]=id
      groups.innerHTML=families.map(letter=>
        `<button aria-pressed="${letter===variant[0]}" aria-label="Dispozícia ${letter}">${letter}</button>`
      ).join('')
      ;[...groups.children].forEach((button,i)=>{
        const family=families[i]
        button.onclick=()=>select(lit(lastVariant[family]||layouts[family][0],light),view)
      })
      const size=main.querySelector('.diagonal')
      size.hidden=!isA
      size.replaceChildren()
      if(isA)for(const d of ['65','70','80']){
        const btn=document.createElement('button')
        btn.textContent='TV '+d+'″'
        btn.setAttribute('aria-pressed',String(d===diagonal))
        btn.onclick=()=>select(lit(id.split('-')[0]+'-'+d,light),view)
        size.append(btn)
      }
      const switcher=main.querySelector('.lighting')
      switcher.hidden=false
      switcher.innerHTML=lighting.map(mode=>
        `<button aria-pressed="${mode===light}">${mode==='den'?'Deň':'Večer'}</button>`
      ).join('')
      ;[...switcher.children].forEach((button,i)=>{
        button.onclick=()=>select(lit(id,lighting[i]),view)
      })
      const [side,model,sofa]=variant.split('-')
      const stove=model==='S'?'Stovax Riva2 40':'Rizzoli X 50 V'
      const position=side==='D4'?'vpravo pri komíne':'vľavo pri kuchyni'
      const seat=sofa==='K6'?'Dve leňošky':'Jedna leňoška'
      const detail=document.querySelector('#details')
      detail.textContent=isFire
        ? seat+' · '+stove+' '+position+' · TV 70″'+(id.startsWith('D4-R')?' · Kolízia s dverami pri otvorení na 90°.':'')
        : isL ? (side==='L3'?'Jedna leňoška':'Dve leňošky')+' · TV 70″'+(id.endsWith('-D')?' · Biela knižnica 25 cm po strop · dubový obklad pri okne':'')
        : d7.includes(id) ? seat+' · Stred TV '+(sofa==='K3'?'38,1':'50,6')+' cm vpravo'
        : isA ? (side==='A'?'A1 · TV na skrinke':'A2 · Dubové lamely po strop')+' · '+model+'″ · 2,50 m od TV'+(model==='65'?' · odporúčaná veľkosť':'')
        : side+' · TV '+model+'″'
      const note=document.createElement('span')
      note.className='sightline'
      note.textContent=(view==='podorys'?'Kóty modelu v mm · pred výrobou zamerať':!angles.includes(view)?'Archív':kitchenViews.includes(view)?'Oči 157 cm · záber 90° · smer do obývačky':'')
      if((isL || id.startsWith('D')) && !(light==='den' && (isFire && view==='sofa' || d7.includes(id) && ['sofa','vstup','kuchyna','hlbka'].includes(view)))) note.textContent+=(note.textContent?' · ':'')+'Rekonštrukcia podľa návrhu'
      if(note.textContent)detail.append(note)
      const link=main.querySelector('.original')
      link.href=view==='podorys'?'renders/'+id+'-podorys.png':'renders/'+variant+'-'+view+'.'+ext
      link.textContent='Otvoriť originál ↗'
      const photo=main.querySelector('.photo img')
      photo.onload=()=>{
        if(photo.src===link.href)link.textContent='Otvoriť originál ↗　'+(photo.naturalWidth>=3840?'4K · ':'')+photo.naturalWidth+' × '+photo.naturalHeight
      }
      cameras.previousElementSibling.textContent='Pohľady · '+angles.length+' + pôdorys'
    }
    const caption = (living ? id.replace(/^A-/,'A1-')+(light==='den'?' · Deň':' · Večer') : variant)+' · '+viewLabel(view)
    document.title = name+' · '+caption+' | Achátová'
    for(const img of document.querySelectorAll('img:not(.views img)')){
      img.src = view==='podorys'?'renders/'+id+'-podorys.png':'renders/'+variant+'-'+view+'.'+ext
      img.alt = name+' · '+caption
    }
    dialog.querySelector('span').textContent=caption
    choices.innerHTML = group.map(v=>`<button aria-pressed="${v===variant}">${isA?(v.startsWith('A2-')?'A2':'A1'):living?baseId(v):v}</button>`).join('')
    function thumbnails(container,items) {
      container.innerHTML=items.map(c=>`<button aria-pressed="${c===view}"><img alt="" loading="lazy" src="preview/${c==='podorys'?id:variant}-${c}.jpg">${viewLabel(c)}</button>`).join('')
      ;[...container.children].forEach((b,i)=>b.onclick=()=>select(variant,items[i]))
    }
    thumbnails(cameras,living?[...angles,'podorys']:views)
    if(living){
      const other=extras(variant)
      past.hidden=!other.length
      past.open=other.includes(view)
      past.querySelector('summary').textContent='Archív · '+other.length
      thumbnails(past.querySelector('.views'),other)
    }
    ;[...choices.children].forEach((b,i)=>b.onclick=()=>select(group[i],view))
    share.querySelector('span').textContent='Zdieľať'
  }
  main.querySelector('.photo').onclick=()=>dialog.showModal()
  const [prev,next,closeBtn]=dialog.querySelectorAll('div button')
  prev.onclick=()=>step(-1)
  next.onclick=()=>step(1)
  closeBtn.onclick=()=>dialog.close()
  window.onkeydown=e=>{
    if(e.altKey||e.ctrlKey||e.metaKey)return
    if(e.key==='ArrowRight')step(1)
    if(e.key==='ArrowLeft')step(-1)
  }
  window.onpopstate=render
  share.onclick=async()=>{
    const url=new URL(location.href)
    url.search='?variant='+variant+'&view='+view
    try {
      await navigator.clipboard.writeText(url.href)
      share.querySelector('span').textContent='Skopírované'
      clearTimeout(timer)
      timer=setTimeout(()=>share.querySelector('span').textContent='Zdieľať',2200)
    } catch {prompt('Odkaz na pohľad',url.href)}
  }
  render()
}
