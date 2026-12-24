// One line, deterministic at 30 fps. Text comes from speech, NEVER from caption.
// Seek-safe, whole Vietnamese graphemes. Never take the CapCut-only font file from its cache.
const segment=new Intl.Segmenter('vi',{granularity:'grapheme'});
const glyphs=s=>Array.from(segment.segment(s.normalize('NFC')),g=>g.segment);
let face='Manrope',weight=460;
const opt=document.querySelector('meta[name="mmv-than"]')?.content;
const sources=opt?[ 'url("'+new URL(opt,document.baseURI).href+'")' ]:['local("Than Medium")','local("Than-Medium")'];
for(const src of sources){
 try{
  const ff=await new FontFace('MMV ThanMD',src,{weight:'500'}).load();
  document.fonts.add(ff);face='MMV ThanMD';weight=500;break;
 }catch{}
}
if(opt&&face==='Manrope')throw Error('Cannot load the licensed Than Medium file');
if(face==='Manrope'){
 const backup=await new FontFace('MMV Manrope', 'url("'+new URL('fonts/Manrope.ttf',document.baseURI).href+'")',{weight:'200 800'}).load();
 document.fonts.add(backup);face='MMV Manrope';
}
const normalize=t=>t.normalize('NFC').replace(/\s+/g,' ').trim();
const endStop=/[.!?…]["'”’)]*$/u;
const sticky=/^(cái|các|những|của|mỗi|một|cả|là|với|từ|tới|rất|đang|vừa|tại|về|như|chỉ|đến|được|cho|số|phải|vẫn|cứ|thì|đã|cũng|mà|trên|không|chưa)$/iu;
const units=/^(tỷ|triệu|ngàn|nghìn|phút|giây|giờ|đồng|cá|ngày|tháng|năm|%)$/iu;
const pairs=new Set(['nói chuyện','gọi điện','người thật','đọc hết','xôn xao','bắt nhịp','phát triển','nhắn tin','thông tin','tài khoản','đăng nhập','điện thoại','vĩnh viễn','tình yêu','gói số','số ba','sáu mươi','giữa chừng','ngắt lời','tính năng','thử ngay','thực tế','chi tiết','tham khảo','muse realtime','realtime voice','tô ken','dân tình','lý do','hướng dẫn','vọc vạch','trò chuyện','bấm vào','hiểu lầm','giống hệt','đổi nền']);
const plain=s=>s.toLowerCase().replace(/[^\p{L}\p{N}]/gu,'');
export function subtitles6(parent,cues){
 if(!parent||!cues.length||parent.querySelector('.mgv-subtitles6'))throw Error('One subtitle layer required');
 const root=document.createElement('div'),span=document.createElement('span');
 root.className='mgv-caption mgv-subtitles6';root.dataset.mgvCaption='vi';root.dataset.mgvEdge='bottom';
 root.dataset.subtitleFont=face==='MMV ThanMD'?'ThanMD':'Manrope preview';
 root.style.setProperty('font-family','"'+face+'"','important');root.style.setProperty('font-weight',String(weight),'important');
 root.style.fontSynthesis='none';root.style.setProperty('font-size',face==='MMV ThanMD'?'58px':'54px','important');
 span.className='spoken';root.append(span);parent.append(root);root.style.visibility='hidden';
 const pages=[],seen=new Set();let last=0;
 function layout(){
  pages.length=0;seen.clear();last=0;
  span.style.width='auto';span.style.textAlign='center';
  const width=root.clientWidth-24;
  if(width<100)throw Error('Missing subtitle CSS or parent size');
  for(const c of cues){
   const w=c.subtitle_words;
   if(!w?.length||!c.speech||seen.has(c.id))throw Error('Rerun aligned voice.py for '+c.id+'; no summary fallback');
   seen.add(c.id);
   if(normalize(w.flatMap(t=>t.source).join(' ')).replace(/\s/g,'')!==normalize(c.speech).replace(/\s/g,''))throw Error('Incomplete transcript '+c.id);
   const end=Math.round(c.end*30),n=w.length;
   for(let i=0;i<n;i++){
    const t=w[i];
    if(!t.text||/\s/.test(t.text)||!Number.isInteger(t.at)||t.at<last||t.at>=end)throw Error('Bad onset '+c.id+'/'+i);
    last=t.at+1;
   }
   last=end;
   const best=Array(n+1).fill(Infinity),choice=[];best[n]=0;
   for(let i=n-1;i>=0;i--){
    for(let j=i+1;j<=Math.min(n,i+5);j++){
     const block=w.slice(i,j),a=w[j-1],b=w[j],len=j-i;
     span.textContent=block.map(t=>t.text).join(' ');
     const px=span.offsetWidth+3;
     if(px>width)break;
     const stop=endStop.test(a.text),comma=/[,;:]$/u.test(a.text);
     const gap=b?b.start-a.end:0,hard=stop||gap>.32;
     let cost=(5-len)**2*.65+2+(len===1?12:0);
     if(b&&!hard){
      if(sticky.test(plain(a.text)))cost+=8;
      if(units.test(plain(b.text))||pairs.has(plain(a.text)+' '+plain(b.text)))cost+=14;
      if(comma||gap>.155)cost-=4;
      if(b.at-a.at<3)cost+=5;
     }
     if((b?b.at:end)-w[i].at<9&&!hard)cost+=6;
     if(cost+best[j]<best[i]){best[i]=cost+best[j];choice[i]={j,px}}
     if(hard)break;
    }
   }
   for(let i=0;i<n;){
    if(!choice[i])throw Error('Long word exceeds one line: '+c.id+' '+w[i].text);
    const {j,px}=choice[i],words=w.slice(i,j);
    const out=j<n?Math.min(w[j].at,Math.max(w[j-1].at+1,Math.round(w[j-1].end*30)+7)):end;
    for(let k=i;k<j;k++){
     const t=w[k],g=glyphs(t.text),next=k+1<j?w[k+1].at:out;
     const available=Math.max(1,Math.min(next-t.at,Math.round(t.end*30)-t.at));
     const steps=Math.max(1,Math.min(g.length,5,available-1,Math.ceil(available*.68)));
     t.typed=Array.from({length:steps},(_,u)=>g.slice(0,Math.ceil((u+1)*g.length/steps)).join(''));
    }
    pages.push({id:c.id+'-'+i,words,at:w[i].at,out,px});i=j;
   }
  }
  span.textContent='';root.style.visibility='hidden';
 }
 layout();
 let prior='';
 function draw(tf){
  const f=Math.floor(tf),p=pages.find(p=>p.at<=f&&f<p.out);
  if(!p){root.style.visibility='hidden';span.textContent='';prior='';return}
  const active=p.words.filter(w=>w.at<=f),t=active.at(-1),i=Math.min(t.typed.length-1,f-t.at),key=p.id+':'+active.length+':'+i;
  if(key!==prior){
   span.dataset.sfxId='subtitle-'+p.id;
   span.textContent=[...active.slice(0,-1).map(w=>w.text),t.typed[i]].join(' ');
   root.style.visibility='visible';prior=key;
   if(span.scrollWidth>p.px+1||span.offsetHeight>Math.ceil(parseFloat(getComputedStyle(span).lineHeight))+2)throw Error('Subtitle overflow '+p.id);
  }
 }
 draw.pages=pages;window.__mmvPages=pages;
 // The subtitle face already loaded before measurement. No late relayout during seek.
 return draw;
}
