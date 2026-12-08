const items=[
  ['지르텍정','세티리진염산염','200610765','https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetailCache?cacheSeq=200610765aupdateTs2025-08-17+10%3A09%3A23.0b'],
  ['타이레놀정500밀리그람','아세트아미노펜','202106092','https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetailCache?cacheSeq=202106092aupdateTs2026-09-17+01%3A52%3A58.0b'],
  ['타이레놀8시간이알서방정','아세트아미노펜','202200407','https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetailCache?cacheSeq=202200407aupdateTs2023-08-30+00%3A41%3A13.161684b'],
  ['타세놀정500밀리그램','아세트아미노펜','201504877','https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetailCache?cacheSeq=201504877aupdateTs2026-09-16+20%3A48%3A53.0b']
];
const input=document.querySelector('#query');
const results=document.querySelector('#results');
const count=document.querySelector('#count');
const normalize=text=>text.normalize('NFKC').toLowerCase().replace(/\s+/g,'');
function render(){
  const query=normalize(input.value);
  const matches=items.filter(item=>item.slice(0,3).some(field=>normalize(field).includes(query)));
  count.textContent=matches.length?'검색 결과 '+matches.length+'건':'일치하는 품목이 없어요. 아래 식약처 전체 검색을 이용해 보세요.';
  results.replaceChildren(...matches.map(([name,ingredient,code,url])=>{
    const row=document.createElement('li');
    const info=document.createElement('div');
    const title=document.createElement('strong');
    const meta=document.createElement('span');
    const link=document.createElement('a');
    title.textContent=name;
    meta.textContent=ingredient+' · '+code;
    link.href=url;
    link.textContent='식약처 원문';
    link.setAttribute('aria-label',name+' 식약처 원문');
    info.append(title,meta);
    row.append(info,link);
    return row;
  }));
}
document.querySelector('#lookup').addEventListener('submit',event=>{event.preventDefault();render()});
input.addEventListener('input',render);
render();
