<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>تطبيق مكالمة مزيفة — نسخة ويب</title>
  <style>
    :root{--bg:#0b1220;--panel:#0f1724;--accent:#00e676;--muted:#9aa4b2}
    *{box-sizing:border-box;font-family:Inter, system-ui, Arial, sans-serif}
    body{margin:0;min-height:100vh;background:linear-gradient(180deg,#041022 0%,#071428 100%);color:#e6eef6;display:flex;align-items:center;justify-content:center;padding:24px}
    .card{width:100%;max-width:820px;background:linear-gradient(180deg, rgba(255,255,255,0.02), rgba(0,0,0,0.04));border-radius:12px;padding:20px;box-shadow:0 8px 30px rgba(2,6,23,0.6)}
    h1{margin:0 0 10px;font-size:20px;color:var(--accent)}
    p{margin:0 0 16px;color:var(--muted)}

    .grid{display:grid;grid-template-columns:1fr 340px;gap:18px}
    .field{margin-bottom:12px}
    label{display:block;font-size:13px;color:var(--muted);margin-bottom:6px}
    input[type=text], select, input[type=number]{width:100%;padding:10px;border-radius:8px;border:1px solid rgba(255,255,255,0.06);background:transparent;color:inherit}
    input[type=file]{color:var(--muted)}
    .controls{display:flex;gap:10px}
    button{padding:10px 14px;border-radius:10px;border:0;background:var(--accent);color:#021018;font-weight:600;cursor:pointer}
    button.ghost{background:transparent;border:1px solid rgba(255,255,255,0.06);color:var(--muted)}

    .preview{background:linear-gradient(180deg,#071323,#06101f);padding:14px;border-radius:10px;border:1px solid rgba(255,255,255,0.03)}
    .phone{width:100%;height:520px;border-radius:12px;background:linear-gradient(180deg,#08121d,#021018);display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding:18px;gap:12px}

    .caller-photo{width:120px;height:120px;border-radius:999px;overflow:hidden;border:3px solid rgba(255,255,255,0.04);background:linear-gradient(90deg,#09263a,#002130);display:flex;align-items:center;justify-content:center}
    .caller-photo img{width:100%;height:100%;object-fit:cover}
    .caller-name{font-size:20px;margin-top:6px}
    .caller-num{color:var(--muted);font-size:13px}
    .ringing{margin-top:8px;padding:6px 10px;border-radius:999px;background:rgba(0,0,0,0.18);color:#9fecc9;font-weight:600}

    /* Incoming call overlay */
    .overlay{position:fixed;inset:0;display:none;align-items:center;justify-content:center;backdrop-filter:blur(4px);z-index:999}
    .incoming{width:360px;background:linear-gradient(180deg,#071428,#021018);border-radius:14px;padding:18px;border:1px solid rgba(255,255,255,0.04);display:flex;flex-direction:column;align-items:center;gap:12px}
    .big-photo{width:110px;height:110px;border-radius:999px;overflow:hidden;border:3px solid rgba(255,255,255,0.06)}
    .action-row{display:flex;gap:18px;margin-top:6px}
    .action{width:110px;padding:10px 12px;border-radius:10px;text-align:center;cursor:pointer;font-weight:700}
    .accept{background:#16a34a}
    .reject{background:#ef4444}

    .small{font-size:12px;color:var(--muted)}

    footer{margin-top:14px;font-size:12px;color:var(--muted);display:flex;justify-content:space-between}

    @media (max-width:880px){.grid{grid-template-columns:1fr;}.phone{height:440px}}
  </style>
</head>
<body>
  <div class="card">
    <h1>توليد مكالمة مزيفة — نسخة ويب</h1>
    <p>هذه صفحة HTML واحدة تُشغَّل محليًا. يمكنك تخصيص اسم المتصل، الصورة، النغمة، وموعد المكالمة ثم بدء المحاكاة.</p>

    <div class="grid">
      <div>
        <div class="field">
          <label>اسم المتصل</label>
          <input id="callerName" type="text" value="محمد أحمد" />
        </div>
        <div class="field">
          <label>رقم المتصل</label>
          <input id="callerNumber" type="text" value="+20 10 1234 5678" />
        </div>
        <div class="field">
          <label>صورة المتصل (اختياري)</label>
          <input id="callerPhotoInput" type="file" accept="image/*" />
        </div>
        <div class="field">
          <label>نغمة الرنين</label>
          <select id="ringtoneSelect">
            <option value="default">نغمة افتراضية</option>
            <option value="beep">Beep</option>
            <option value="phone">Classic phone</option>
            <option value="none">بدون صوت (اهتزاز فقط)</option>
          </select>
        </div>
        <div class="field">
          <label>جدولة المكالمة (ثواني) — اترك 0 للبدء فورًا</label>
          <input id="delay" type="number" min="0" value="0" />
        </div>

        <div class="controls">
          <button id="startNow">ابدأ المحاكاة</button>
          <button id="previewBtn" class="ghost">معاينة الهاتف</button>
          <button id="vibrateTest" class="ghost">اختبار اهتزاز</button>
        </div>

        <footer>
          <span class="small">شغّل الملف كـ HTML (مثلاً: افتح في المتصفح)</span>
          <span class="small">يتطلب سماعات لتشغيل الصوت</span>
        </footer>
      </div>

      <div class="preview">
        <div class="phone" id="phonePreview">
          <div class="caller-photo" id="previewPhoto"><span style="opacity:.6">صورة</span></div>
          <div class="caller-name" id="previewName">محمد أحمد</div>
          <div class="caller-num" id="previewNum">+20 10 1234 5678</div>
          <div class="ringing" id="previewState">جاهز</div>

          <div style="flex:1"></div>

          <div style="width:100%;display:flex;justify-content:space-between;gap:12px">
            <button class="ghost" id="silenceBtn">كتم</button>
            <button class="ghost" id="scheduleInfoBtn">معلومات الجدولة</button>
            <button class="ghost" id="stopAll">إيقاف</button>
          </div>
        </div>
      </div>

    </div>
  </div>

  <!-- Incoming overlay -->
  <div class="overlay" id="overlay">
    <div class="incoming" role="dialog" aria-modal="true">
      <div class="big-photo" id="bigPhoto"><img id="bigPhotoImg" src="" alt="" style="width:100%;height:100%;object-fit:cover;display:none"/></div>
      <div style="text-align:center">
        <div style="font-weight:800;font-size:18px" id="incomingName">محمد أحمد</div>
        <div class="small" id="incomingNum">+20 10 1234 5678</div>
      </div>
      <div class="action-row">
        <div class="action accept" id="acceptBtn">استقبال</div>
        <div class="action reject" id="rejectBtn">رفض</div>
      </div>
      <div class="small" id="timerText">الاتصال يرن...</div>
    </div>
  </div>

  <audio id="ringAudio" loop></audio>

  <script>
    // عناصر واجهة المستخدم
    const callerName = document.getElementById('callerName');
    const callerNumber = document.getElementById('callerNumber');
    const callerPhotoInput = document.getElementById('callerPhotoInput');
    const ringtoneSelect = document.getElementById('ringtoneSelect');
    const delayInput = document.getElementById('delay');
    const startNow = document.getElementById('startNow');
    const previewBtn = document.getElementById('previewBtn');
    const previewName = document.getElementById('previewName');
    const previewNum = document.getElementById('previewNum');
    const previewPhoto = document.getElementById('previewPhoto');
    const previewState = document.getElementById('previewState');
    const overlay = document.getElementById('overlay');
    const incomingName = document.getElementById('incomingName');
    const incomingNum = document.getElementById('incomingNum');
    const bigPhotoImg = document.getElementById('bigPhotoImg');
    const ringAudio = document.getElementById('ringAudio');
    const acceptBtn = document.getElementById('acceptBtn');
    const rejectBtn = document.getElementById('rejectBtn');
    const stopAll = document.getElementById('stopAll');
    const silenceBtn = document.getElementById('silenceBtn');
    const vibrateTest = document.getElementById('vibrateTest');
    const timerText = document.getElementById('timerText');

    let photoDataUrl = null;
    let ringTimeout = null;
    let ringInterval = null;

    function updatePreview(){
      previewName.textContent = callerName.value || 'اسم غير معروف';
      previewNum.textContent = callerNumber.value || '';
      incomingName.textContent = previewName.textContent;
      incomingNum.textContent = previewNum.textContent;
      if(photoDataUrl){
        previewPhoto.innerHTML = `<img src="${photoDataUrl}" alt="photo" style="width:100%;height:100%;object-fit:cover"/>`;
        bigPhotoImg.src = photoDataUrl; bigPhotoImg.style.display='block';
      }
    }

    callerName.addEventListener('input', updatePreview);
    callerNumber.addEventListener('input', updatePreview);

    callerPhotoInput.addEventListener('change', e=>{
      const f = e.target.files && e.target.files[0];
      if(!f) return;
      const reader = new FileReader();
      reader.onload = ()=>{ photoDataUrl = reader.result; updatePreview(); };
      reader.readAsDataURL(f);
    });

    previewBtn.addEventListener('click', ()=>{ updatePreview(); alert('المعاينة محدثة على يمين الشاشة.'); });

    function getRingtoneData(name){
      // نستخدم موجات قصيرة مضمّنة لعدم الحاجة لملفات خارجية
      if(name==='beep'){
        return 'data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAAA='; // silent tiny placeholder
      }
      if(name==='phone'){
        return 'data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQAAAAA='; // placeholder
      }
      return '';
    }

    function playRing(){
      const sel = ringtoneSelect.value;
      if(sel==='none'){
        // اهتزاز فقط
        if(navigator.vibrate) navigator.vibrate([500,200,500]);
        return;
      }
      const data = getRingtoneData(sel);
      if(data){
        ringAudio.src = data;
        ringAudio.play().catch(()=>{
          // بعض المتصفحات تمنع التشغيل التلقائي، سنطلب تفاعل
          console.warn('autoplay blocked');
        });
      } else {
        // بديل: توليد نغمة بسيطة باستخدام WebAudio
        try{
          const ctx = new (window.AudioContext || window.webkitAudioContext)();
          const o = ctx.createOscillator();
          const g = ctx.createGain();
          o.type='sine';o.frequency.value=600;
          o.connect(g);g.connect(ctx.destination);
          g.gain.value=0.001; // صوت منخفض
          o.start();
          let t=0;
          ringInterval = setInterval(()=>{
            g.gain.setTargetAtTime(0.03,ctx.currentTime,0.01);
            setTimeout(()=>g.gain.setTargetAtTime(0,ctx.currentTime,0.05),400);
            t++;
            if(t>40){ clearInterval(ringInterval); o.stop(); try{ctx.close();}catch(e){} }
          },700);
        }catch(e){console.warn('no web audio',e)}
      }
    }

    function stopRing(){
      try{ ringAudio.pause(); ringAudio.currentTime=0; }catch(e){}
      if(ringInterval) { clearInterval(ringInterval); ringInterval=null; }
      try{ if(navigator.vibrate) navigator.vibrate(0);}catch(e){}
    }

    function showIncoming(){
      updatePreview();
      overlay.style.display='flex';
      previewState.textContent='يرن الآن';
      timerText.textContent='الاتصال يرن...';
      playRing();
      // محاولة تشغيل صوت إذا تعارض مع سياسة autoplay
      document.body.classList.add('ringing');
    }

    function hideIncoming(){
      overlay.style.display='none';
      previewState.textContent='جاهز';
      stopRing();
    }

    startNow.addEventListener('click', ()=>{
      const delay = Math.max(0, parseInt(delayInput.value||0));
      if(ringTimeout) clearTimeout(ringTimeout);
      if(delay===0){ showIncoming(); }
      else{
        previewState.textContent = `مجدول بعد ${delay} ثانية`;
        ringTimeout = setTimeout(()=>{ showIncoming(); ringTimeout=null; }, delay*1000);
      }
    });

    acceptBtn.addEventListener('click', ()=>{
      stopRing();
      timerText.textContent='تم الاستقبال — المحادثة متصلة';
      previewState.textContent='متصل';
      // محاكاة شاشة المحادثة
      setTimeout(()=>{
        timerText.textContent='المكالمة جارية... (اضغط رفض لإنهاء)';
      },700);
    });

    rejectBtn.addEventListener('click', ()=>{
      hideIncoming();
    });

    stopAll.addEventListener('click', ()=>{ if(ringTimeout) clearTimeout(ringTimeout); ringTimeout=null; hideIncoming(); });
    silenceBtn.addEventListener('click', ()=>{ stopRing(); previewState.textContent='مكتوم'; });
    vibrateTest.addEventListener('click', ()=>{ if(navigator.vibrate) navigator.vibrate([300,100,300]); else alert('الاهتزاز غير مدعوم في هذا المتصفح'); });

    // منع إغلاق overlay عند النقر خارجه عن طريق الخطأ
    overlay.addEventListener('click', (e)=>{ if(e.target===overlay){} });

    // initial update
    updatePreview();

    // accessibility: allow keyboard Accept (Enter) / Reject (Escape)
    document.addEventListener('keydown', (e)=>{
      if(overlay.style.display==='flex'){
        if(e.key==='Enter') acceptBtn.click();
        if(e.key==='Escape') rejectBtn.click();
      }
    });

  </script>
</body>
</html>
