// Contoh implementasi JavaScript yang mengikuti fitur.py dan parameter hasil latih.py.
function ekstrak(data,w,h) {
  const n=160, jumlah=Array(8).fill(0), kuadrat=Array(8).fill(0), hist=Array(13).fill(0);
  const abu=new Float64Array(n*n);
  function catat(i,x) {jumlah[i]+=x; kuadrat[i]+=x*x;}
  for (let j=0;j<n;j++) for(let i=0;i<n;i++){
    const x=Math.floor((i+.5)/n*w), y=Math.floor((j+.5)/n*h);
    const p=4*(y*w+x),r=data[p],g=data[p+1],b=data[p+2],k=j*n+i;
    const v=Math.max(r,g,b),d=v-Math.min(r,g,b),s=d/Math.max(v,1),a=Math.max(r+g+b,1);
    const rona=(r===v?(g-b)/Math.max(1,d):g===v?2+(b-r)/d:4+(r-g)/d);
    hist[(s<0.12||v<25)?12:Math.floor((rona<0?rona+6:rona)*2)]++;
    [r,g,b,s,v,g/a,r/a].forEach((angka,l)=>catat(l,angka));
    abu[k]=(299*r+587*g+114*b)/1000;
    if(i) catat(7,Math.abs(abu[k]-abu[k-1]));
    if(j) catat(7,Math.abs(abu[k]-abu[k-n]));
  }
  const fitur=[];
  for(let i=0;i<8;i++){
    const total=i===7?2*n*(n-1):n*n, rata=jumlah[i]/total;
    fitur.push(rata,Math.sqrt(Math.max(0,kuadrat[i]/total-rata*rata)));
  }
  return fitur.concat(hist.map(x=>x/(n*n)));
}
function klasifikasi(fitur,model){
  const z=fitur.map((x,i)=>(x-model.mean[i])/model.scale[i]);
  function terbesar(x){return x.indexOf(Math.max(...x));}
  const skor=model.prior.map((prior,c)=>z.reduce((nilai,x,j)=>{
    const v=model.var[c][j];
    return nilai-0.5*(Math.log(2*Math.PI*v)+(x-model.mu[c][j])**2/v);
  },Math.log(prior)));
  const jarak=model.x.map((baris,i)=>{
    let d=0;
    for(let j=0;j<baris.length;j++) d+=(baris[j]-z[j])**2;
    return {kelas:model.y[i],d:Math.sqrt(d)};
  });
  jarak.sort((a,b)=>a.d-b.d);
  const tetangga=jarak.slice(0,model.info.k);
  const suara=model.prior.map(()=>0);
  for(const t of tetangga) suara[t.kelas]++;
  return {nb:terbesar(skor),knn:terbesar(suara),suara,tetangga,skor};
}
