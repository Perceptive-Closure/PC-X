#let ink = rgb("#183247")
#let text-ink = rgb("#1b2c39")
#let muted = rgb("#506575")
#let sea = rgb("#006965")
#let sea-faint = rgb("#ecf6f4")
#let copper = rgb("#9c4e2f")
#let linen = rgb("#fcf4ed")
#let light = rgb("#d7e3e4")
#let sans = ("Segoe UI", "Arial")
#let mono = ("DejaVu Sans Mono","Consolas")
#let book = ("Libertinus Serif","New Computer Modern","Cambria Math","Segoe UI Symbol")
#set document(title: "PC-X  /  Control under partial observation", author: "Saif Malik",
  description: "Ten mathematical investigations, eleven experiments and the complete PC-X research archive.", date: datetime(year: 2026,month: 12,day: 20))
#set text(font: book, size: 11.2pt, fill: text-ink, lang: "en", hyphenate: auto, fallback: true)
#set par(leading: 0.60em, spacing: 0.95em, justify: true)
#set list(indent: 5pt, body-indent: 6pt, marker: text(fill: sea)[•], spacing: 0.5em)
#set enum(indent: 1pt,body-indent: 5pt,spacing: 0.5em)
#show strong: set text(fill: ink,weight: "bold")
#show math.equation: set text(font: ("New Computer Modern Math", "Cambria Math"))
#show link: set text(fill: sea)
#show heading: set par(justify:false,leading:0.43em)
#show heading: set text(hyphenate:false)
#show heading.where(level:1): it => block(above: 6pt,below: 11pt,sticky:true)[
  #text(font: book, size: 25pt,weight:"bold",fill:ink)[#it.body]
]
#show heading.where(level:2): it => block(above: 17pt,below: 6pt,sticky:true)[
  #line(length:100%,stroke:0.46pt + light)
  #v(1pt)
  #text(font:sans,weight:"bold",size:14.1pt,fill:sea)[#it.body]
]
#show heading.where(level:3): it => block(above: 14pt,below: 6.5pt,sticky:true)[
  #text(font:sans,weight:"bold",size:11.4pt,fill:ink)[#it.body]
]
#show heading.where(level:4): it => block(above: 11pt,below: 5.5pt,sticky:true)[
  #text(font:sans,weight:"bold",size:10.25pt,fill:sea)[#it.body]
]
#let folio-head(part, name, num) = context {
  set text(font:sans, size:8pt, fill:muted, hyphenate:false)
  set par(justify:false)
  grid(columns: (auto,1fr,auto),align:horizon,
      text(weight:"bold", fill:ink, tracking:0.6pt)[PC-X],
      align(center,text(tracking:0.5pt)[#upper(part)]),
      align(right,text(weight:"bold",fill:sea)[#num #h(3pt) / #h(3pt) #name]))
  v(5pt)
  line(length:100%,stroke: 0.55pt + light)
}
#let bottom = context {
  set text(font:sans, size:8.2pt, fill:muted)
  set par(justify:false)
  line(length:100%,stroke: 0.5pt + light)
  v(4pt)
  grid(columns:(1fr,auto,1fr),align:horizon,
       [Saif Malik],
       align(center, text(tracking:0.25pt)[Perceptive Closure X]),
       align(right,text(fill:ink,weight:"bold",size:9pt)[#counter(page).display()] ))
}
#set page(paper:"a4",margin:(left:58pt,right:56pt,top:62pt,bottom:59pt),header-ascent:35%,footer-descent:32%,footer:bottom)
#let eyebrow(body) = block(sticky:true,above:0pt,below:7pt)[
  #text(font:sans,size:9pt,fill:copper,weight:"bold",tracking:1.0pt)[#upper(body)]
]
#let standfirst(body) = block(above:2pt,below:7pt,sticky:true)[
  #set par(justify:false,leading:0.51em)
  #text(size:12.1pt,fill:muted,style:"italic")[#body]
]
#let src(body,target) = block(sticky:true,above:0pt,below:6pt)[
  #set par(justify:false,leading:4pt)
  #text(font:sans,size:8.3pt,fill:muted)[#link(target)[Source record] #h(2pt) / #h(2pt) #body]
]
#let cross(body)=block(above:4pt,below:5pt,fill:sea-faint,radius:2pt,width:100%,inset:(x:10pt,y:7pt),sticky:true)[
  #set par(justify:false,leading:0.58em)
  #text(font:sans,size:9.0pt,weight:"semibold",fill:sea)[#body]
]
#let callout(body)=block(width:100%,above:5pt,below:7pt,stroke:(left:2pt+copper),inset:(x:11pt,y:8pt),fill:linen,breakable:true)[
  #set par(justify:false,leading:0.52em)
  #text(font:sans,size:9.4pt,fill:ink)[#text(weight:"bold",fill:copper)[Editorial note.] #body]
]
#let ref(target,word)=context {
  link(target)[#word #sym.space.nobreak #counter(page).at(target).first()]
}
#let coded(body)=text(font:mono,size:0.84em,fill:rgb("#295067"),hyphenate:false,body)
#let literal(body)=block(width:100%,fill:rgb("#f1f5f6"),inset:(x:10pt,y:8pt),above:5pt,below:6pt,breakable:true)[
  #set par(justify:false,leading:0.55em)
  #text(size:7.6pt,font:mono,hyphenate:false,fill:ink)[#body]
]
#let extract(body)=block(width:100%,inset:(left:13pt,top:4pt,bottom:4pt),stroke:(left:1.8pt+sea),above:6pt,below:8pt)[
  #set par(justify:false)
  #text(style:"italic",size:11.9pt,fill:ink)[#body]
]
#let disp(body)=block(width:100%,above:4pt,below:6pt,inset:(x:7pt,y:7pt),breakable:false)[
  #set align(center)
  #set text(fill:ink)
  #layout(size => {
    let w = measure(box(body)).width
    if w > size.width {scale(x: 100% * (size.width / w), y: 100% * (size.width / w), reflow:true, box(body))} else {body}
  })
]
#let tblock(w,sz,header,..cells)=block(width:100%,above:6pt,below:8pt,breakable:true)[
  #set par(justify:false,leading:0.47em,spacing:0.45em)
  #set text(size:sz,font:("Segoe UI","Arial","Cambria Math","Segoe UI Symbol"),fill:ink,hyphenate:false)
  #let pad=if w.len() < 6 {5.5pt} else if w.len() < 10 {3.7pt} else {2.3pt}
  #table(
    columns:w,align:(x,y)=>left+top,
    inset:(x:pad,y:4.4pt),
    stroke:(x,y)=>(bottom:0.35pt+light),
    fill:(x,y)=>if y==0 {rgb("#d8ebea")} else if calc.even(y){rgb("#f4f7f8")} else {white},
    table.header(repeat:true, ..header.map(it=>text(weight:"bold",fill:ink,it))), ..cells.pos()
  )
]
