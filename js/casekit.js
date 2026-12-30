// 사건 글을 쓸 때 함께 쓰는 것: 표와 진술
export const T=(head,rows,c='')=>`<table class="${c}">${head?`<tr>${head.map(x=>`<th>${x}</th>`).join('')}</tr>`:''}${rows.map(r=>`<tr>${r.map((x,i)=>!head&&!i?`<th>${x}</th>`:`<td>${x}</td>`).join('')}</tr>`).join('')}</table>`;
export const QA=(f,n,info,l)=>`<section class="who"><img src="img/${f}.webp" alt="${n} 증명사진"><div><h4>${n} <small>${info}</small></h4>${l.map(([q,a])=>`<p class="qq">문 ${q}</p><p class="aa">답 ${a}</p>`).join('')}</div></section>`;
