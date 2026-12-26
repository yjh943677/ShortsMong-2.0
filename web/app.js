'use strict';
const media = name => (window.SHORTSMONG_MEDIA && window.SHORTSMONG_MEDIA[name]) || 'media/'+name+(/(?:date20|family40)\.(?:mp4|png)$/.test(name)?'?v=seven-scenes':'');
const photos = document.querySelector('#photos'), upload = document.querySelector('#upload');
const dialog = document.querySelector('#photoDialog'), full = document.querySelector('#fullPhoto');
const originals = ['1.webp','2.webp','3.jpg','4.jpg','5.webp','6.webp','7.webp','8.webp','9.webp','10.webp','11.webp'].map((f,i)=>({file:f,src:media(f),alt:['파스타','피자','피자·스테이크·리소토','창가 좌석','건물 외관','샐러드와 빵','실내','두 가지 파스타','메뉴판','계절 장식 외관','매장 내부 전경'][i]}));
let usedFiles=new Set();
let added = [];
function render(){
  photos.replaceChildren();
  for(const item of [...originals,...added]){
    const b=document.createElement('button'); b.type='button'; b.className='photo'+(usedFiles.has(item.file)?' is-used':''); b.setAttribute('aria-label', item.alt+(usedFiles.has(item.file)?' (영상에 사용됨)':'')+' 확대');
    const i=document.createElement('img'); i.src=item.src; i.alt=item.alt; b.append(i); if(usedFiles.has(item.file)){const mark=document.createElement('span');mark.className='photo-used';mark.textContent=String([...usedFiles].indexOf(item.file)+1)+'번';b.append(mark);}
    b.addEventListener('click',()=>{full.src=item.src;full.alt=item.alt;dialog.showModal()});photos.append(b)
  }
  const add=document.createElement('button');add.type='button';add.className='photo add';add.textContent='+';add.setAttribute('aria-label','사진 추가');add.addEventListener('click',()=>upload.click());photos.append(add);
  document.querySelector('#count').textContent=(originals.length+added.length)+'장';
}
upload.addEventListener('change',()=>{let n=0;for(const f of upload.files){if(f.type.startsWith('image/')){added.push({src:URL.createObjectURL(f),alt:f.name});n++}}render();document.querySelector('#uploadNote').textContent=n?'사진 '+n+'장 추가됨. 이 사진은 브라우저에서만 미리 볼 수 있으며, 시연 영상에는 반영되지 않습니다.':'이미지 파일을 선택해 주세요.';upload.value=''});
document.querySelector('#closeDialog').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
document.querySelector('#search').addEventListener('submit',e=>{e.preventDefault();const q=document.querySelector('#query').value.replace(/\s/g,'').toLowerCase(),status=document.querySelector('#searchStatus');if(q.includes('얼티튜드')||q.includes('altitude')){status.textContent='';status.hidden=true}else{status.hidden=false;status.textContent='현재 등록된 매장은 얼티튜드 1곳입니다. 실시간 매장 검색은 미연동입니다.'}});
render();

const targetInfo = {
  date: {desc:'2인 식사 고객', title:'행궁동 데이트 편', heading:'데이트 장소를 찾는다면?', question:'데이트하기 괜찮은 분위기일까?', evidence:'공개 방문 리뷰 페이지의 데이트 태그(8건)를 참고하고 <b>창가·우드톤 사진</b>을 보여줍니다.'},
  friends: {desc:'친구와 메뉴를 나눠 먹는 고객', title:'친구 모임 편', heading:'친구와 식사할 곳을 찾는다면?', question:'친구와 함께 가기 좋은 공간일까?', evidence:'<b>창가와 실내 사진</b>으로 친구 모임 시 확인하고 싶은 공간의 분위기를 전달합니다.'},
  family: {desc:'가족과 함께 식사할 곳을 찾는 고객', title:'가족 식사 편', heading:'가족과 식사할 곳을 찾는다면?', question:'가족과 식사할 공간은 어떤 분위기일까?', evidence:'<b>실제 좌석 및 실내 사진</b>으로 방문 전에 공간을 확인할 수 있게 합니다.'},
  travel: {desc:'여행이나 나들이 중 식사할 곳을 찾는 고객', title:'행궁동 나들이 편', heading:'행궁동을 둘러보는 중이라면?', question:'행궁동의 매장 분위기는 어떨까?', evidence:'<b>창가·우드톤 사진</b>으로 나들이 중 방문할 식당의 분위기를 보여줍니다.'}
};
const select = document.querySelector('#targetSelect'), ageSelect=document.querySelector('#ageSelect');
const tailored = {
 date20: {photos:['11.webp','8.webp','2.webp','6.webp','3.jpg','9.webp','5.webp'],desc:'20대 데이트 · 분위기, 함께 먹는 메뉴, 가격, 위치',title:'데이트 · 20대',heading:'데이트 코스를 고민하는 20대',question:'둘만의 식사 분위기는?',evidence:'첫 장면에 <b>창가와 우드톤 실내 전경</b>을 배치해 데이트 장소의 분위기를 먼저 보여줍니다.',menuQ:'둘이 먹기 좋은 메뉴는?',menuE:'<b>두 가지 파스타·피자·샐러드</b>와 스테이크·리소토 한 상을 보여줍니다.',priceQ:'함께 즐기는 메뉴 가격은?',priceE:'메뉴판 사진에 기재된 <b>피자 16,000~18,000원</b>을 안내합니다.',locQ:'데이트 코스에 넣으려면?',locE:'<b>매장 외관·도로명 주소·2층 위치</b>와 저장 메시지로 마무리합니다.'},
 family40:{photos:['3.jpg','9.webp','2.webp','8.webp','6.webp','11.webp','5.webp'],desc:'40대 가족 모임 · 메뉴 다양성, 가격, 식사 공간, 위치',title:'가족 모임 · 40대',heading:'가족 외식 장소를 고르는 40대',question:'가족과 식사할 공간은?',evidence:'실제 실내 사진을 보여주지만 <b>단체석·주차·예약 여부</b>는 확인되지 않아 영상에 넣지 않았습니다.',menuQ:'가족 각자의 취향을 맞출 수 있을까?',menuE:'피자·스테이크·리소토 한 상을 먼저 보여주고 <b>피자·파스타·샐러드·빵</b>을 소개합니다.',priceQ:'외식 예산을 계획하려면?',priceE:'초반 메뉴판 장면에 <b>피자 16,000~18,000원, 스테이크 25,000~29,000원</b>을 안내합니다.',locQ:'가족과 방문할 때 위치는?',locE:'마지막에 <b>건물 2층·도로명 주소</b>를 명확히 안내합니다.'}
};
const defaultFields={menuQ:'어떤 음식을 먹을 수 있을까?',menuE:'파스타, 피자, 스테이크 등 실제 음식 사진으로 <b>메뉴 선택</b>을 돕습니다.',priceQ:'가격대가 어떨까?',priceE:'<b>라구모짜 피자 18,000원</b>을 공개 메뉴의 가격 예시로 제시합니다.',locQ:'어디에 있는 매장일까?',locE:'실제 외관과 <b>2층 위치·도로명 주소</b>를 마지막 장면에 안내합니다.'};
const video = document.querySelector('#promoVideo'), shell = document.querySelector('#videoShell');
const dl = document.querySelector('#downloadVideo'), open = document.querySelector('#openVideo');
const videoDialog = document.querySelector('#videoDialog');
let currentBlob = null, generation = 0;
let planRequest = 0;
async function setTarget(){
  const request = ++planRequest;
  const purpose=select.value, age=ageSelect.value, candidate=purpose+age;
  const custom=tailored[candidate];
  // Python 서버에서 타깃 구성 규칙을 가져온다. HTML 직접 실행 시 기존 사례로 동작한다.
  let plan=null;
  if(location.protocol.startsWith('http')){
    try {
      const response=await fetch('/api/plan?'+new URLSearchParams({purpose,age}));
      if(response.ok) plan=await response.json();
    }catch(_){}
  }
  if(request!==planRequest)return;
  const key=plan?.key||(custom?candidate:purpose);
  const info=custom||targetInfo[purpose]; if(!info)return;
  const fields={...defaultFields,...info};
  try{sessionStorage.setItem('shortsmong-age',age);sessionStorage.setItem('shortsmong-purpose',purpose)}catch(e){}
  usedFiles=new Set(plan?.photos||(custom?info.photos:originals.slice(0,7).map(i=>i.file))); render();
  document.querySelector('#videoNote').textContent='전체 '+originals.length+'장 중 '+usedFiles.size+'장 사용 · '+(custom?'원본 비율 유지':'연령 공통 영상');
  for(const [id,value] of [['menuQuestion',fields.menuQ],['priceQuestion',fields.priceQ],['locationQuestion',fields.locQ]])document.querySelector('#'+id).textContent=value;
  for(const [id,value] of [['menuEvidence',fields.menuE],['priceEvidence',fields.priceE],['locationEvidence',fields.locE]])document.querySelector('#'+id).innerHTML=value;
  const gen=++generation;
  document.querySelector('#targetDescription').textContent=info.desc;
  document.querySelector('#videoTitle').textContent='얼티튜드 — '+info.title+(custom?'':' (연령 공통)');
  document.querySelector('#insightTitle').textContent=info.heading;
  document.querySelector('#contextQuestion').textContent=info.question;
  document.querySelector('#contextEvidence').innerHTML=info.evidence;
  const src=media(key+'.mp4'); video.pause(); video.poster=media('poster-'+key+'.png'); video.src=src; video.load();
  video.setAttribute('aria-label','얼티튜드 '+info.title+' 홍보 영상');
  if(currentBlob){URL.revokeObjectURL(currentBlob); currentBlob=null;}
  dl.href=src;dl.download='얼티튜드_'+info.title.replaceAll(' ','_')+'.mp4';open.href=src;
  fetch(src).then(r=>{if(!r.ok)throw Error('video');return r.blob()}).then(blob=>{
    if(gen!==generation)return; currentBlob=URL.createObjectURL(new Blob([blob],{type:'video/mp4'}));dl.href=currentBlob;open.href=currentBlob;
  }).catch(()=>{});
}
select.addEventListener('change',setTarget);
ageSelect.addEventListener('change',setTarget);
document.querySelector('#expandVideo').addEventListener('click',()=>{
  if(videoDialog.open)return;document.querySelector('#expandedVideo').append(video);videoDialog.showModal();
});
document.querySelector('#closeVideo').addEventListener('click',()=>videoDialog.close());
videoDialog.addEventListener('close',()=>{shell.append(video)});
try{
 const saved= sessionStorage.getItem('shortsmong-purpose');
 const savedAge=sessionStorage.getItem('shortsmong-age');
 if([...select.options].some(o=>o.value===saved))select.value=saved;
 if([...ageSelect.options].some(o=>o.value===savedAge))ageSelect.value=savedAge;
}catch(e){}
setTarget();
