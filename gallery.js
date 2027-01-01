const fire = ['D4-S-K6','D4-S-K3','D4-R-K6','D4-R-K3','D7-S-K6','D7-S-K3','D7-R-K6','D7-R-K3']
const archive = ['K3-70','K3-80','K6-70','K6-80','A-70','A-80','B-70','B-80','I1-70','I1-80','I1N-70','I1N-80']
const d7 = ['D7-A-K3','D7-A-K6']
const windowLayouts = ['L3-A','L3-C','L6-A','L6-C']
const lighting = ['den','vecer']
const seriesL = windowLayouts.flatMap(id=>lighting.map(light=>id+'-'+light))
const livingVariants = [...fire,...d7,...archive,...seriesL]
const layouts = {}
for (const v of livingVariants) (layouts[v[0]] ??= []).push(v)
const families = Object.keys(layouts).sort()
const angles = ['sofa','kuchyna','vstup','celok','jedalen','salon','chodba','hala','stol','roh','navrat','terasa','pevna']
const kitchenViews = ['sporak','drez']
function available(v) {
  const [first,...rest]=originalViews(v)
  return [first,...kitchenViews,...rest]
}
function originalViews(v) {
  if (fire.includes(v)) return ['sofa']
  if (d7.includes(v)) return ['sofa','vstup','kuchyna','hlbka']
  if (seriesL.includes(v)) return ['sofa','vstup','kuchyna','okno','krb','terasa']
  // In K6 the fixed and seated cameras coincide.
  return v.startsWith('K6-') ? angles.slice(0,-1) : angles
}
const rooms = {
  detska: {name:'Detská izba', variants:['1','1B','1C','2A','2B','3'], views:['dvere','okno'], ext:'png'},
  technicka: {name:'Technická miestnosť', variants:['A','C','D'], views:['dvere','stred','bojler'], ext:'jpg'},
  'kuchyna-obyvacka': {
    name:'Kuchyňa & obývačka',
    variants:livingVariants, views:angles, available, ext:'jpg'
  }
}
const labels = {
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
  const count = r => r.variants.reduce((n,v)=>n+(r.available ? r.available(v) : r.views).length,0)
  const total = galleries.reduce((sum,r)=>sum+count(r),0)
  nav.innerHTML = `<span class="dot"></span>${galleries.length} galérie &nbsp; / &nbsp; ${total} pohľadov`
  main.innerHTML = `<div class="heading"><div><small>Galéria interiéru</small><h1>Miestnosti</h1></div>
    <div class="switch">${pill('grid','Mriežka')}${pill('list','Zoznam')}</div></div>
    <div class="cards">${Object.entries(rooms).map(([key,r])=>`
      <a class="card" href="${key}/"><img src="${key}/preview/${r.variants[0]}-${r.views[0]}.jpg" alt="">
      <div><h2>${r.name}</h2><span>${r.variants.length} ${r.variants.length===3?'varianty':'variantov'} · ${count(r)} pohľadov</span></div>
      <mark>${icon('arrow')}</mark></a>`).join('')}</div>`
  const buttons = main.querySelectorAll('button')
  function layout(i) {
    main.classList.toggle('rows',i===1)
    buttons.forEach((b,j)=>b.setAttribute('aria-pressed',j===i))
  }
  buttons.forEach((b,i)=>b.onclick=()=>layout(i))
  layout(0)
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
    choices.insertAdjacentHTML('afterend','<div class="lighting" role="group" aria-label="Osvetlenie" hidden></div><p id="details" aria-live="polite"></p>')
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
  const share = document.querySelector('#share')
  let variant,view,timer
  const lastVariant = {}
  function select(v,c) {
    if(living && !available(v).includes(c)) c='sofa'
    history.pushState(null,'','?variant='+v+'&view='+c)
    render()
  }
  function step(n) {
    const list=living ? layouts[variant[0]] : variants
    select(list[(list.indexOf(variant)+n+list.length)%list.length],view)
  }
  function render() {
    const params = new URLSearchParams(location.search)
    const requested=params.get('variant')
    variant = variants.includes(requested) ? requested : living && windowLayouts.includes(requested) ? requested+'-den' : variants[0]
    if(living) views=available(variant)
    view = views.includes(params.get('view')) ? params.get('view') : views[0]
    const isFire=fire.includes(variant)
    const isL=seriesL.includes(variant)
    const light=variant.split('-').at(-1)
    const group=isL ? windowLayouts.map(id=>id+'-'+light) : living ? layouts[variant[0]] : variants
    const viewLabel=c=>isL && c==='terasa' ? 'Z terasy' : labels[c]
    if(living){
      const groups=main.querySelector('.groups')
      lastVariant[variant[0]]=variant
      groups.innerHTML=families.map(letter=>
        `<button aria-pressed="${letter===variant[0]}" aria-label="Dispozícia ${letter}">${letter}</button>`
      ).join('')
      ;[...groups.children].forEach((button,i)=>{
        const family=families[i]
        button.onclick=()=>select(lastVariant[family]||layouts[family][0],view)
      })
      const switcher=main.querySelector('.lighting')
      switcher.hidden=!isL
      switcher.innerHTML=isL ? lighting.map(mode=>
        `<button aria-pressed="${mode===light}">${mode==='den'?'Deň':'Večer'}</button>`
      ).join('') : ''
      ;[...switcher.children].forEach((button,i)=>{
        button.onclick=()=>select(variant.slice(0,4)+'-'+lighting[i],view)
      })
      const [side,model,sofa]=variant.split('-')
      const stove=model==='S'?'Stovax Riva2 40':'Rizzoli X 50 V'
      const position=side==='D4'?'vpravo pri komíne':'vľavo pri kuchyni'
      const seat=sofa==='K6'?'Dve leňošky':'Jedna leňoška'
      const detail=document.querySelector('#details')
      detail.textContent=isFire
        ? seat+' · '+stove+' '+position+' · TV 70″'+(variant.startsWith('D4-R')?' · Kolízia s dverami pri otvorení na 90°.':'')
        : isL ? (side==='L3'?'Jedna leňoška':'Dve leňošky')+' · '+(light==='den'?'Deň':'Večer')+' · '+views.length+' pohľadov'
        : d7.includes(variant) ? seat+' · Stred TV '+(sofa==='K3'?'38,1':'50,6')+' cm vpravo · '+views.length+' pohľadov'
        : 'Archív · '+side+' · TV '+model+'″ · '+views.length+' pohľadov'
      const kitchen=kitchenViews.includes(view)
      if (kitchen) {
        const note=document.createElement('span')
        note.className='sightline'
        note.textContent='Oči 157 cm · záber 90° · smer do obývačky'
        if(!archive.includes(variant)) note.textContent+=' · rekonštrukcia podľa návrhu'
        detail.append(note)
      }
      const link=main.querySelector('.original')
      link.href='renders/'+variant+'-'+view+'.'+ext
      link.textContent='Otvoriť originál ↗　'+(kitchen?'1536 × 960':isFire?'4K · 3840 × 2400':'1152 × 720')
      main.querySelector('aside small:last-of-type').textContent='Pohľady'
    }
    const caption = (isL ? variant.slice(0,4)+(light==='den'?' · Deň':' · Večer') : variant)+' · '+viewLabel(view)
    document.title = name+' · '+caption+' | Achátová'
    for(const img of document.querySelectorAll('img:not(.views img)')){
      img.src = 'renders/'+variant+'-'+view+'.'+ext
      img.alt = name+' · '+caption
    }
    dialog.querySelector('span').textContent=caption
    choices.innerHTML = group.map(v=>`<button aria-pressed="${v===variant}">${isL?v.slice(0,4):v}</button>`).join('')
    cameras.innerHTML = views.map(c=>`<button aria-pressed="${c===view}"><img alt="" loading="lazy" src="preview/${variant}-${c}.jpg">${viewLabel(c)}</button>`).join('')
    ;[...choices.children].forEach((b,i)=>b.onclick=()=>select(group[i],view))
    ;[...cameras.children].forEach((b,i)=>b.onclick=()=>select(variant,views[i]))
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
