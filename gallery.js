const rooms = {
  detska: {name:'Detská izba', variants:['1','1B','1C','2A','2B','3'], views:['dvere','okno'], ext:'png'},
  technicka: {name:'Technická miestnosť', variants:['A','C','D'], views:['dvere','stred','bojler'], ext:'jpg'},
  'kuchyna-obyvacka': {
    name:'Kuchyňa & obývačka',
    variants:['D4-S-K6','D4-S-K3','D4-R-K6','D4-R-K3','D7-S-K6','D7-S-K3','D7-R-K6','D7-R-K3'],
    views:['sofa'], ext:'jpg'
  }
}
const labels = {sofa:'Zo sedačky',dvere:'Od dverí',okno:'Od okna',stred:'Zo stredu',bojler:'K bojleru'}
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
  const count = r => r.variants.length * r.views.length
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
  const {name,variants,views,ext} = room
  nav.innerHTML = `<a href="../">${icon('back')} Miestnosti</a>`
  main.innerHTML = `<div class="heading"><h1>${name}</h1><button id="share">${icon('share')}<span>Zdieľať</span></button></div>
    <div class="viewer"><button class="photo" aria-label="Zväčšiť pohľad"><img><mark>${icon('expand')}</mark></button>
    <aside><small>Variant</small><div class="choices"></div><small>Pohľad</small><div class="views"></div></aside></div>`
  dialog.innerHTML = `<img><div>${pill('back','Predchádzajúci variant')}<span></span>${pill('arrow','Ďalší variant')}${pill('close','Zavrieť')}</div>`
  const choices = main.querySelector('.choices'), cameras = main.querySelector('.views')
  if (id==='kuchyna-obyvacka') {
    choices.classList.add('living')
    choices.insertAdjacentHTML('afterend','<p id="details" aria-live="polite"></p>')
  }
  const share = document.querySelector('#share')
  let variant,view,timer
  function select(v,c) {
    history.pushState(null,'','?variant='+v+'&view='+c)
    render()
  }
  function step(n) {select(variants[(variants.indexOf(variant)+n+variants.length)%variants.length],view)}
  function render() {
    const params = new URLSearchParams(location.search)
    variant = variants.includes(params.get('variant')) ? params.get('variant') : variants[0]
    view = views.includes(params.get('view')) ? params.get('view') : views[0]
    if (id==='kuchyna-obyvacka') {
      const [side,model,sofa]=variant.split('-')
      const stove=model==='S'?'Stovax Riva2 40':'Rizzoli X 50 V'
      const position=side==='D4'?'vpravo pri komíne':'vľavo pri kuchyni'
      const seat=sofa==='K6'?'Dve leňošky':'Jedna leňoška'
      document.querySelector('#details').textContent=seat+' · '+stove+' '+position
    }
    const caption = variant+' · '+labels[view]
    document.title = name+' · '+caption+' | Achátová'
    for(const img of document.querySelectorAll('img:not(.views img)')){
      img.src = 'renders/'+variant+'-'+view+'.'+ext
      img.alt = name+' · '+caption
    }
    dialog.querySelector('span').textContent=caption
    choices.innerHTML = variants.map(v=>`<button aria-pressed="${v===variant}">${v}</button>`).join('')
    cameras.innerHTML = views.map(c=>`<button aria-pressed="${c===view}"><img alt="" src="preview/${variant}-${c}.jpg">${labels[c]}</button>`).join('')
    ;[...choices.children].forEach((b,i)=>b.onclick=()=>select(variants[i],view))
    ;[...cameras.children].forEach((b,i)=>b.onclick=()=>select(variant,views[i]))
    share.querySelector('span').textContent='Zdieľať'
  }
  main.querySelector('.photo').onclick=()=>dialog.showModal()
  const [prev,next,closeBtn]=dialog.querySelectorAll('button')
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
