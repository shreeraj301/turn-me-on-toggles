const fs=require('node:fs');
const {Resvg}=require('@resvg/resvg-js')
const root='Turn-Me-On-Kinetic-Serif/';
function save(file,data){fs.mkdirSync(root+file.substring(0,file.lastIndexOf('/')),{recursive:true});fs.writeFileSync(root+file,data)}
function png(file,svg,width){save(file,new Resvg(svg,{fitTo:{mode:'width',value:width}}).render().asPng())}
const colors={ink:'#100F0E',red:'#EF190E',paper:'#F8F4EB',pearl:'#FFFAF1',coral:'#FF6955',black:'#000000',white:'#FFFFFF'}
const variants={primary:['ink','red'],reverse:['pearl','coral'],black:['black','black'],white:['white','white']}
const d={
T:'M68 41C95 41 112 46 188 46C245 46 283 41 304 41C333 41 344 63 344 92C344 124 330 141 308 141C259 141 277 78 251 78C235 78 229 119 229 192C229 274 236 315 274 343C282 349 279 358 269 358H94C83 358 82 349 90 343C127 316 136 275 136 190C136 115 132 77 115 77C90 77 103 156 56 156C33 156 27 135 27 105C27 64 40 41 68 41Z',
u:'M251 160C251 154 255 152 263 153C326 161 346 136 364 136C372 136 375 141 372 153C363 189 361 213 361 247C361 289 364 310 386 310C408 310 413 286 413 247V221C413 177 401 175 401 166C401 161 404 158 410 156C439 149 478 131 493 131C504 131 505 139 503 149C495 188 494 210 494 248C494 285 495 308 505 317C511 324 506 333 493 341C474 353 453 363 432 363C419 363 414 359 414 349V312C402 344 376 365 340 365C297 365 277 343 278 298L279 235C280 177 251 175 251 160Z',
r:'M508 175C508 168 514 164 528 156C549 144 578 131 593 131C603 131 607 136 607 147V178C619 135 642 114 670 114C700 114 720 137 720 167C720 197 698 220 670 220C641 220 631 202 625 182C624 177 622 176 619 178C609 185 609 208 609 246C609 294 615 325 636 342C645 349 642 358 633 358H508C499 358 496 350 504 343C524 327 527 300 527 250C527 208 525 190 512 181C509 179 508 178 508 175Z',
n:'M728 152C745 142 770 130 783 130C792 130 796 135 796 145V181C813 146 835 129 868 129C903 129 921 150 921 189V252C921 298 922 326 937 344C943 351 940 358 932 358H829C820 358 818 352 824 344C836 328 839 299 839 250V230C839 198 836 183 818 183C801 183 795 202 795 230V252C795 300 796 326 809 344C815 352 812 358 804 358H698C690 358 687 351 694 344C710 326 712 296 712 252V214C725 199 733 178 728 152Z',
M:'M959 46H1075C1081 46 1085 48 1088 56L1144 191Q1147.5 201 1151 191L1201 56C1204 48 1208 46 1215 46H1318C1329 46 1330 55 1321 61C1290 83 1286 120 1286 199C1286 283 1288 320 1321 344C1329 350 1325 358 1317 358H1165C1155 358 1152 350 1161 343C1193 320 1196 283 1196 199V149Q1196 141 1193 149L1119 352C1116 360 1105 360 1102 352L1023 149Q1020 141 1020 149V217C1020 282 1028 319 1063 343C1071 349 1069 358 1060 358H957C948 358 945 350 954 343C989 318 994 274 994 200C994 122 990 84 956 61C947 55 949 46 959 46Z',
e:'M1385 235C1387 272 1405 301 1447 301C1477 301 1494 286 1501 261C1504 249 1516 252 1515 263C1510 323 1460 366 1405 366C1337 366 1295 319 1295 246C1295 177 1344 127 1408 127C1466 127 1501 158 1501 199C1501 235 1477 256 1443 256C1418 256 1400 245 1385 235ZM1384 228C1418 214 1437 190 1437 165C1437 153 1431 146 1421 146C1396 146 1383 186 1384 228Z',
O:'M1537 249C1537 145 1640 33 1764 33C1845 33 1900 81 1900 156C1900 262 1791 374 1671 374C1587 374 1537 325 1537 249Z',
italic:'M1905 166C1905 152 1956 128 1988 128C2012 128 2017 141 2009 167L2004 185C2033 146 2064 125 2098 125C2131 125 2148 146 2140 181C2134 210 2101 275 2101 299C2101 314 2116 316 2129 298C2136 289 2146 294 2140 305C2121 342 2081 367 2045 367C2011 367 1996 350 2005 313C2012 283 2044 220 2044 199C2044 189 2040 183 2032 183C2013 183 1998 206 1981 251C1966 294 1960 329 1968 344C1972 353 1967 358 1956 358H1848C1840 358 1840 350 1846 345C1868 329 1878 305 1895 255C1911 206 1923 181 1908 172C1906 171 1905 169 1905 166Z'
};
function svg(box,tag,content){return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="'+box+'" role="img" aria-label="'+tag+'">\n<title>'+tag+'</title>\n'+content+'\n</svg>\n'}
function path(id,name,x=0,other=''){return '<path id="'+id+'" '+(x?'transform="translate('+x+' 0)" ':'')+'fill-rule="evenodd" d="'+d[name]+other+'"/>\n'}
const settings={
 display:[1592,1846,146,262,42],
 header:[1585,1853,137,271,44],
 micro:[1573,1865,124,284,43]
};
function switchO(t,standalone=false){
 let [x,x2,y,y2,r]=settings[t],cy=(y+y2)/2,rx=(y2-y)/2;
 let neg=' M'+(x+rx)+' '+y+'H'+(x2-rx)+'A'+rx+' '+rx+' 0 0 1 '+(x2-rx)+' '+y2+'H'+(x+rx)+'A'+rx+' '+rx+' 0 0 1 '+(x+rx)+' '+y+'Z';
 let cx=x2-rx;
 return path('O','O',0,neg)+'<circle id="slider" cx="'+cx+'" cy="204" r="'+r+'"/>\n'
}
function onPair(type){
 let small=type==='micro',kern=small?34:14
 return switchO(small?'micro':'header')+path('n-italic','italic',kern)
}
function logo(type,variant){
 let [a,c]=variants[variant].map(i=>colors[i]);
 let full=type==='wordmark'||type==='header',micro=type==='micro',solo=type==='symbol'||micro;
 if(solo){
  let center=micro?1856:1846;
  return svg('0 0 660 660','Turn Me On — On icon','<g id="On" fill="'+c+'" transform="translate(330 330)"><g transform="scale(1 '+(micro?'1.19':'1')+')"><g transform="translate(-'+center+' -204)">'+onPair(type)+'</g></g></g>')
 }
 let header=type==='header';
 let start=header?75:52,last=header?140:95,space=header?12:8;
 let black=full?'<g id="Turn" fill="'+a+'">\n'+path('T','T')+path('u','u',2)+path('r','r',4)+path('n','n',6)+'</g>\n<g id="Me" transform="translate('+start+' 0)" fill="'+a+'">\n'+path('M','M')+path('e','e',3)+'</g>\n':'';
 let red='<g id="On" fill="'+c+'" transform="translate('+(full?last:0)+' 0)">\n'+switchO(header?'header':'display')+path('n-italic','italic',space)+'</g>';
 return svg(full?'22 28 '+(2125+last+space)+' 351':'1531 28 626 351',full?'Turn Me On':'On',black+red)
}
for(let t of ['wordmark','header','compact','symbol','micro'])for(let v in variants){
 let s=logo(t,v),name=t+'-'+v;
 save('01-Vector/'+name+'.svg',s);
 png('02-Transparent/'+name+'.png',s,{wordmark:3200,header:1280,compact:1400,symbol:1024,micro:192}[t])
}
module.exports={save,root,png,colors,logo,svg,switchO,onPair}
