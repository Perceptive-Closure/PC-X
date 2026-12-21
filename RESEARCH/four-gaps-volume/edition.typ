#let metaentry(body)=block(above:1pt,below:6pt,sticky:true)[
 #set par(justify:false,leading:0.4em)
 #text(font:sans,fill:muted,size:8.25pt,hyphenate:false)[#body]
]
#let smallref(body)=block(above:1pt,below:4pt,sticky:true)[
 #text(font:sans,size:9pt,fill:sea)[#body]
]
#let ruling(id,summary,prior,refs)=block(width:100%,breakable:false,above:9pt,below:7pt)[
 #set par(justify:false,leading:0.42em,spacing:0.5em)
 #line(length:100%,stroke:0.4pt + light)
 #v(3pt)
 #text(font:sans,size:9pt,weight:"bold",tracking:0.55pt,fill:copper)[#id]
 #v(3pt)
 #text(size:11pt,fill:ink)[#summary]
 #v(2pt)
 #text(size:10pt,style:"italic",fill:muted)[#prior]
 #v(3pt)
 #text(font:sans,size:8.6pt,weight:"semibold")[#refs]
]
