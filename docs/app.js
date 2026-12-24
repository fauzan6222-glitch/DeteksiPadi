"use strict";
const el=id=>document.getElementById(id), info=MODEL.info, kelas=info.kelas;
const angka=n=>n.toLocaleString('id-ID'), persen=n=>(n*100).toFixed(2).replace('.',',')+'%';
const tabel=rows=>rows.map((r,i)=>'<tr>'+r.map((v,j)=>i===0||j===0?'<th>'+v+'</th>':'<td>'+v+'</td>').join('')+'</tr>').join('');
function pindah(){
  const kode=['metode','evaluasi'].includes(location.hash.slice(1))?location.hash.slice(1):'analisis';
  document.querySelectorAll('main>section').forEach(s=>s.hidden=s.id!==kode);
  document.querySelectorAll('nav a').forEach(a=>a.hash==='#'+kode?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
  window.scrollTo(0,0);
}
window.addEventListener('hashchange',pindah);pindah();
el('data').innerHTML=tabel([['Kondisi','Terpilih','Unik','Latih','Uji'],...kelas.map((n,i)=>[n,...['asal','unik','kelasLatih','kelasUji'].map(k=>angka(info[k][i]))])]);
el('grup').textContent='Untuk mengurangi kebocoran data, gambar yang sangat mirip setelah diputar atau dicerminkan disatukan ke dalam '+info.grup+' kelompok visual. Setiap kelompok masuk ke data latih atau data uji saja. Jumlah kelompok ini tidak menjamin jumlah tanaman yang berbeda.';
el('ringkas').textContent='Hasil dari '+angka(info.uji)+' gambar uji dengan '+angka(info.latih)+' gambar latih. Baris matriks menunjukkan kelas asli dan kolom menunjukkan prediksi. Akurasi ini berlaku untuk data uji tersebut.';
for(const [nama,m] of Object.entries(info.hasil)){
  const sehat=kelas.indexOf('Sehat');
  const benar=m.matriks[sehat][sehat];
  const salah=m.matriks.reduce((total,baris,i)=>total+(i===sehat?0:baris[sehat]),0);
  const catatan='<p>Daun sehat dikenali: <b>'+benar+' dari '+info.kelasUji[sehat]+'</b>. Foto berpenyakit yang keliru dinilai sehat: <b>'+salah+' dari '+(info.uji-info.kelasUji[sehat])+'</b>.</p>';
  const kode=['BB','BL','BS','TU','SH'];
  el('nilai').innerHTML+='<article><h2>'+(nama==='KNN'?'KNN · K = '+info.k:'Gaussian Naive Bayes')+'</h2><div class="score">'+persen(m.akurasi)+'</div><span>'+m.benar+' dari '+info.uji+' foto benar · F1 makro '+persen(m.f1)+'</span><div class="scroll"><table>'+tabel([['Asli / Prediksi',...kode],...m.matriks.map((r,i)=>[kode[i],...r.map((x,j)=>i===j?'<strong>'+x+'</strong>':x)])])+'</table></div><small>BB = Bacterial Blight · BL = Blast · BS = Brown Spot · TU = Tungro · SH = Sehat</small>'+catatan+'</article>';
}
document.querySelectorAll('td strong').forEach(a=>a.parentNode.className='right');
for(const [nm,x] of Object.entries(info.cv)) if(nm.startsWith('KNN')){
  el('grafik').innerHTML+='<div class="bar '+(nm==='KNN '+info.k?'best':'')+'"><span>K = '+nm.split(' ')[1]+'</span><div><i style="width:'+x*100+'%"></i></div><b>'+persen(x)+'</b></div>';
}
el('pustaka').innerHTML=kelas.map(rincianKelas).join('');
let id=0, url='',rekap;
const drop=el('drop'), file=el('file');
function reset(){
  id++;
  if(url) URL.revokeObjectURL(url);
  url='';file.value='';el('foto').hidden=true;el('foto').removeAttribute('src');
  el('hasil').hidden=true;el('contoh').hidden=false;el('kosong').hidden=false;
  el('catatan').textContent='';el('pilih').textContent='Pilih foto';
}
function gagal(teks){reset();el('catatan').textContent=teks;}
async function analisis(sumber,nama,label=null){
  const sesi=++id;
  el('catatan').textContent='Memeriksa foto…';
  const im=new Image();im.src=sumber;
  try{
    await im.decode();
    if(id!==sesi)return;
    const w=im.naturalWidth,h=im.naturalHeight;
    if(w*h>25000000||Math.min(w,h)<40)return gagal('Gunakan foto minimal 40 × 40 dan maksimal 25 megapiksel.');
    const c=document.createElement('canvas');c.width=w;c.height=h;
    const ctx=c.getContext('2d');ctx.fillStyle='white';ctx.fillRect(0,0,w,h);ctx.drawImage(im,0,0);
    const fitur=ekstrak(ctx.getImageData(0,0,w,h).data,w,h);
    if(fitur[1]+fitur[3]+fitur[5]<5)return gagal('Foto terlalu seragam. Coba gambar daun yang lebih jelas.');
    const r=klasifikasi(fitur,MODEL);
    el('foto').src=sumber;el('foto').hidden=false;el('kosong').hidden=true;
    el('catatan').textContent=nama;el('pilih').textContent='Ganti foto';
    el('contoh').hidden=true;el('hasil').hidden=false;
    const asal=label===null?'':'Label asli contoh ini <b>'+label+'</b>. ';
    const beda=simpulan(kelas[r.nb],kelas[r.knn]);
    const kondisi=[...new Set([kelas[r.nb],kelas[r.knn]])];
    el('isi').innerHTML='<p>'+asal+beda+'</p><div class="result">Naive Bayes <b>'+kelas[r.nb]+'</b></div><div class="result">KNN (K = '+info.k+') <b>'+kelas[r.knn]+'</b></div><p>'+r.suara[r.knn]+' dari '+info.k+' tetangga memilih '+kelas[r.knn]+'.</p><details><summary>Lihat perhitungan</summary><div class="scroll"><table>'+tabel([['Kelas','Skor log NB','Suara KNN'],...kelas.map((n,i)=>[n,r.skor[i].toFixed(2),r.suara[i]])])+'</table></div><small>Skor log terbesar menentukan hasil Naive Bayes. Jumlah suara terbanyak menentukan hasil KNN. Keduanya tidak menyatakan kepastian diagnosis.</small></details>';
    el('isi').insertAdjacentHTML('beforeend',kondisi.map(rincianKelas).join(''));
    rekap={simpulan:beda,foto:nama,labelAsli:label,GaussianNB:kelas[r.nb],KNN:kelas[r.knn],k:info.k,kelas,suara:r.suara,skorLog:r.skor,fitur:Object.fromEntries(info.fitur.map((n,i)=>[n,fitur[i]]))};
    if(innerWidth<=760)el('hasil').scrollIntoView({block:'nearest'});
  }catch(e){if(sesi===id)gagal('Foto tidak dapat dibaca. Coba JPG, PNG atau WebP lain. Untuk contoh lokal, jalankan server Python sesuai panduan.');}
}
function unggah(f){
  if(!f)return;
  reset();
  if(!['image/jpeg','image/png','image/webp'].includes(f.type)||f.size>10*1024*1024)return gagal('Periksa format foto dan batas 10 MB.');
  url=URL.createObjectURL(f);analisis(url,f.name);
}
kelas.forEach((n,i)=>{
  const b=document.createElement('button');b.className='sample';
  b.innerHTML='<img src="contoh/'+i+'.jpg?v=5" alt=""><span>'+n+'</span>';
  b.onclick=()=>{reset();analisis('contoh/'+i+'.jpg?v=5',info.contoh[i],n);};el('galeri').append(b);
});
el('pilih').onclick=()=>file.click();file.onchange=()=>unggah(file.files[0]);
drop.ondragover=e=>{e.preventDefault();drop.classList.add('over');};
drop.ondragleave=()=>drop.classList.remove('over');
drop.ondrop=e=>{e.preventDefault();drop.classList.remove('over');unggah(e.dataTransfer.files[0]);};
el('ulang').onclick=()=>{reset();el('pilih').focus();};
el('unduh').onclick=()=>{
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob([JSON.stringify(rekap,null,2)],{type:'application/json'}));
  a.download='hasil-deteksipadi.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500);
};
