function evaluate(age,days,h,opt={}){let due=[],check=[],future=[],complete=[],lost=[];const has=(k,i)=>!!h[k]?.[i],count=k=>(h[k]||[]).filter(Boolean).length;const add=(a,s)=>a.push(s);const gap=(k)=>{let a=h[k]||[];return a.some((v,i)=>v&&a.slice(0,i).some(x=>!x))};function seq(k,ages,max,intervals=[]){let name=groups[k][0],n=count(k);if(gap(k)){add(check,name+': conferir sequência registrada');return}if(n===ages.length){add(complete,name);return}if(age>=max){add(lost,name+' — '+groups[k][n+1]+': limite etário de rotina ultrapassado; conferir histórico e alternativas');return}let s=name+' — '+groups[k][n+1];if(age<ages[n]){add(future,s+' (agenda: '+ages[n]+' meses)');return}if(n){add(due,s+' — respeitar intervalo de '+(intervals[n-1]||'acordo com a normativa')+'.');}else add(due,s)}

seq('bcg',[0],60);if(!count('bcg')&&age<60)check.push('BCG: conferir peso mínimo de 2 kg, histórico e contraindicações.');if(count('hb'))complete.push('Hepatite B neonatal');else if(age===0)due.push('Hepatite B — dose neonatal');else if(age===1&&days===0)check.push('Hepatite B neonatal: confirmar data de nascimento e limite de 1 mês.');else lost.push('Hepatite B — dose neonatal: limite de 1 mês ultrapassado. Atualizar proteção com pentavalente conforme histórico (p. 7).');seq('penta',[2,4,6],84,['60 dias após D1 (mínimo de 30 dias em situações excepcionais)','60 dias após D2 (mínimo de 30 dias em situações excepcionais); garantir pelo menos 4 meses entre D1 e D3']);if(opt.vop)check.push('Poliomielite: conferir histórico VOP antes de definir doses.');else seq('vip',[2,4,6,15,48],60,['60 dias após D1','60 dias após D2','6 meses após D3','6 meses após R1']);if(gap('rota'))check.push('Rotavírus: conferir sequência.');else if(count('rota')===2)complete.push('Rotavírus');else if(!count('rota')&&age>=12)lost.push('Rotavírus — D1 e D2: limite para iniciar o esquema ultrapassado (11 meses e 29 dias; p. 17).');else if(age>=24)lost.push('Rotavírus — D2: limite de 23 meses e 29 dias ultrapassado (p. 17).');else if(((!count('rota')&&age===11)||(count('rota')===1&&age===23))&&days===30)check.push('Rotavírus: conferir limite etário pela data de nascimento.');else if(!count('rota')){if(age<2)future.push('Rotavírus — D1 (rotina aos 2 meses; idade mínima de 1 mês e 15 dias).');else due.push('Rotavírus — D1: administrar até a idade máxima de 11 meses e 29 dias.');}else if(age<4)future.push('Rotavírus — D2 (rotina aos 4 meses; idade mínima de 3 meses e 15 dias).');else due.push('Rotavírus — D2: respeitar o intervalo recomendado de 60 dias após D1 (mínimo de 30 dias em situações excepcionais). Administrar até a idade máxima de 23 meses e 29 dias.');

let pc=count('pc10')+count('pc20');if(pc>0&&age>=60){if(has('pc10',2)||has('pc20',2))complete.push('Pneumocócica — reforço registrado');else lost.push('Pneumocócica — faixa infantil encerrada; esquema completo não demonstrado.');}else if(pc>0)check.push('Pneumocócica: conferir idade e produto de cada dose; esquema misto ou histórico anterior requer avaliação (p. 19–22).');else if(age>=2&&age<60)due.push('Pneumocócica 20v — '+(age>=12?'dose única':'D1')+(age===11?' (agendar reforço após 60 dias)':''));else if(age<2)future.push('Pneumocócica 20v — 2 meses');else lost.push('Pneumocócica — esquema infantil de rotina: limite de 5 anos atingido.');

if(age<12){if(count('ac')||has('mc',2))check.push('Meningocócica: conferir idade das doses registradas.');else seq('mc',[3,5],12,['60 dias após D1']);}else if(age<60){if(count('ac')||has('mc',2))complete.push('Meningocócica — dose de reforço registrada');else if(count('mc'))check.push('Meningocócica ACWY — reforço; conferir intervalo após Men C.');else due.push('Meningocócica ACWY — dose única');}else if(!count('ac')&&!has('mc',2))lost.push('Meningocócica ACWY — dose infantil: limite de 5 anos atingido; indicações posteriores são distintas.');else complete.push('Meningocócica — dose de reforço registrada');

if(age>=72&&!count('flu'))check.push('Influenza: faixa infantil universal encerrada; avaliar outros grupos prioritários.');if(age>=60&&!count('cov'))check.push('COVID-19: faixa infantil universal encerrada; avaliar grupos prioritários.');if(age>=6&&age<72){if(gap('flu'))check.push('Influenza: conferir sequência.');else if(!count('flu'))due.push('Influenza — '+(opt.fluold?'dose anual':'D1 se primovacinação; conferir temporadas anteriores'));else if(!opt.fluold&&count('flu')===1)check.push('Influenza — D2 se primovacinação; intervalo de 30 dias.');else complete.push('Influenza — temporada atual (conferir histórico)');}if(age>=6&&age<60){if(!opt.covprod||opt.covprod==='mix')check.push('COVID-19: identificar fabricante e histórico para definir esquema.');else if(opt.covprod==='mod'&&count('cov')>2)check.push('COVID-19: conferir histórico.');else if(opt.covprod==='mod'){if(gap('cov'))check.push('COVID-19: conferir sequência.');else if(count('cov')===2)complete.push('COVID-19 Moderna');else if(count('cov')===1)check.push('COVID-19 Moderna — D2, conferir 4 semanas.');else due.push('COVID-19 Moderna — D1 (confirmar disponibilidade e apresentação).');}else seq('cov',[6,7,9],60,['4 semanas após D1','8 semanas após D2']);}

// Febre amarela: p. 30; após 5 anos depende da idade da primeira dose.
if(age>=60&&count('fa')===1){
  if(opt.faAge==='before')due.push('Febre Amarela — Reforço: respeitar intervalo mínimo de 30 dias após D1.');
  else if(opt.faAge==='after')complete.push('Febre Amarela — dose a partir de 5 anos');
  else check.push('Febre Amarela — informe se a D1 foi antes ou a partir dos 5 anos.');
}else if(age>=60&&!count('fa'))due.push('Febre Amarela — dose única de rotina');
else if(age>=48&&count('fa')===1&&has('fa',0))due.push('Febre Amarela — Reforço: aos 4 anos, respeitar intervalo mínimo de 30 dias após D1.');
else seq('fa',[9,48],84,['no mínimo 30 dias após D1']);

// Componentes SCR e varicela: p. 38 e 42–43. Tetraviral conta para ambos.
function combined(k,ages,interval){
  const name=groups[k][0], n=count(k)+count('tet');
  if(gap(k)&&!count('tet')){check.push(name+': conferir sequência registrada.');return;}
  
  if(n>=2){complete.push(name+' — duas doses registradas; confirmar validade e ausência de duplicidade.');return;}
  if(age<ages[n]){future.push(name+' — D'+(n+1)+' (agenda: '+ages[n]+' meses)');return;}
  if(k==='vz'&&opt.vzill){check.push('Varicela — história pregressa da doença informada; avaliar antes de indicar vacinação.');return;}
  const msg=name+' — D'+(n+1)+'; '+(n?'respeitar intervalo de '+interval+' após a dose anterior.':'confirmar critérios de vacinação.');
  due.push(msg+(k==='vz'?' Verificar história pregressa da doença.':''));

}
combined('scr',[12,15],'30 dias');
combined('vz',[15,48],'3 meses');

// DTP: p. 41; reforços após esquema básico, com intervalo de 6 meses.
if(count('penta')===3&&!gap('penta')){
  if(!count('dtp')&&age>=15){
    due.push('DTP — R1; confirmar intervalo de 6 meses após penta D3.');

    if(age>=78)check.push('DTP — se não houver tempo para R2 antes dos 7 anos, seguir orientação de dT 10 anos após R1 (p. 41).');
  }else seq('dtp',[15,48],84,['6 meses após R1']);
}else if(age>=15)check.push('DTP: conferir esquema básico antes dos reforços.');
seq('ha',[15],60);return {due,lost,check,future,complete};}

