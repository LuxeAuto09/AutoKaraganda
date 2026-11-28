<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>LUXE AUTO 09 — Караганда</title>
  <style>
    :root { --bg:#09090b; --card:#141418; --gold:#d4af37; --text:#f4f4f6; --muted:#a1a1aa; --line:rgba(255,255,255,.12); }
    * { box-sizing:border-box; margin:0; padding:0; }
    body { background:var(--bg); color:var(--text); font-family:system-ui,-apple-system,sans-serif; line-height:1.5; }
    a { color:inherit; text-decoration:none; }
    button,input,select,textarea { font-family:inherit; color:var(--text); }
    button { cursor:pointer; }
    .wrap { max-width:1160px; margin:0 auto; padding:0 18px; }
    .hidden { display:none !important; }
    header { position:sticky; top:0; z-index:20; background:rgba(9,9,11,.95); border-bottom:1px solid var(--line); }
    .nav-bar { display:flex; align-items:center; justify-content:space-between; gap:12px; min-height:64px; flex-wrap:wrap; }
    .brand { font-weight:800; letter-spacing:.08em; color:var(--gold); font-size:18px; }
    nav { display:flex; gap:14px; flex-wrap:wrap; }
    nav button { background:none; border:none; font-size:14px; color:var(--muted); padding:6px 4px; }
    nav button.active, nav button:hover { color:var(--gold); }
    .btn { display:inline-flex; align-items:center; justify-content:center; padding:10px 16px; border-radius:10px; font-weight:700; font-size:14px; border:1px solid transparent; }
    .btn-gold { background:var(--gold); color:#09090b; }
    .btn-dark { background:#1c1c22; border-color:var(--line); color:var(--text); }
    section { padding:48px 0; border-bottom:1px solid var(--line); }
    h1 { font-size:clamp(30px,5vw,48px); line-height:1.1; margin:12px 0; }
    h2 { font-size:clamp(24px,3.5vw,34px); margin-bottom:16px; }
    p.muted { color:var(--muted); }
    .grid-2 { display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:18px; }
    .grid-4 { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:16px; }
    .card { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:20px; }
    .price { color:var(--gold); font-size:22px; font-weight:800; margin:10px 0; }
    .filters { display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:10px; margin-bottom:20px; }
    input,select,textarea { width:100%; padding:10px 12px; border-radius:10px; background:#0e0e12; border:1px solid var(--line); }
    .row { display:flex; gap:10px; flex-wrap:wrap; margin-top:16px; }
    iframe { width:100%; height:300px; border:0; border-radius:12px; }
    footer { padding:28px 0; color:var(--muted); font-size:13px; }
    .wa-float { position:fixed; right:18px; bottom:18px; z-index:30; border-radius:999px; box-shadow:0 10px 24px rgba(0,0,0,.5); }
    .modal { position:fixed; inset:0; z-index:40; background:rgba(0,0,0,.75); display:flex; align-items:center; justify-content:center; padding:16px; }
    .modal-card { width:100%; max-width:420px; }
  </style>
</head>
<body>
  <header>
    <div class="wrap nav-bar">
      <a href="#home" class="brand" data-go="home">LUXE AUTO 09</a>
      <nav>
        <button type="button" data-go="home" class="active">Главная</button>
        <button type="button" data-go="catalog">Каталог</button>
        <button type="button" data-go="about">О нас</button>
        <button type="button" data-go="services">Услуги</button>
        <button type="button" data-go="contacts">Контакты</button>
      </nav>
      <a id="top-wa" href="#" target="_blank" rel="noopener noreferrer" class="btn btn-gold">+7 778 989 98 89</a>
    </div>
  </header>

  <main>
    <!-- ГЛАВНАЯ -->
    <div id="page-home" class="page">
      <section>
        <div class="wrap">
          <p class="muted">Караганда • ул. Таттимбета, 709 • Ежедневно 09:00–20:00</p>
          <h1>Автомобили, которые выбирают <span style="color:var(--gold)">с уверенностью</span></h1>
          <p class="muted" style="max-width:620px;">Продажа автомобилей в Караганде, честный Trade-in, выкуп и автокредит.</p>
          <div class="row">
            <button type="button" class="btn btn-gold" data-go="catalog">Смотреть каталог</button>
            <a id="hero-wa" href="#" target="_blank" rel="noopener noreferrer" class="btn btn-dark">Написать в WhatsApp</a>
          </div>
        </div>
      </section>

      <section>
        <div class="wrap">
          <h2>Преимущества</h2>
          <div class="grid-4">
            <div class="card"><h3>Проверка авто</h3><p class="muted">Юридическая чистота и прозрачные условия сделки.</p></div>
            <div class="card"><h3>Trade-in и выкуп</h3><p class="muted">Честная оценка вашего автомобиля в Караганде.</p></div>
            <div class="card"><h3>Автокредит</h3><p class="muted">Подбор удобных вариантов покупки в кредит.</p></div>
            <div class="card"><h3>График 09:00–20:00</h3><p class="muted">Работаем ежедневно без выходных.</p></div>
          </div>
        </div>
      </section>

      <section>
        <div class="wrap">
          <h2>Популярные автомобили</h2>
          <div id="home-cars"></div>
        </div>
      </section>

      <section>
        <div class="wrap grid-2">
          <div class="card">
            <h3>Trade-in и выкуп</h3>
            <p class="muted" style="margin-top:8px;">Обменяйте ваш автомобиль или продайте его по справедливой оценке.</p>
            <div class="row">
              <a href="#" data-msg="Здравствуйте! Интересует Trade-in / выкуп автомобиля в LUXE AUTO 09." class="btn btn-gold">Рассчитать в WhatsApp</a>
            </div>
          </div>
          <div class="card">
            <h3>Автокредит</h3>
            <p class="muted" style="margin-top:8px;">Оформление автокредита на выбранный автомобиль с подсказками менеджера.</p>
            <div class="row">
              <a href="#" data-msg="Здравствуйте! Подскажите условия автокредита в LUXE AUTO 09." class="btn btn-dark">Узнать об автокредите</a>
            </div>
          </div>
        </div>
      </section>
    </div>

    <!-- КАТАЛОГ -->
    <div id="page-catalog" class="page hidden">
      <section>
        <div class="wrap">
          <h2>Каталог автомобилей</h2>
          <div class="filters">
            <input id="f-search" type="text" placeholder="Поиск по названию" />
            <select id="f-brand"><option value="">Все марки</option></select>
            <input id="f-min" type="number" placeholder="Цена от, ₸" />
            <input id="f-max" type="number" placeholder="Цена до, ₸" />
            <select id="f-year"><option value="">Любой год</option></select>
            <select id="f-body"><option value="">Любой кузов</option></select>
            <select id="f-trans"><option value="">Любая КПП</option></select>
            <select id="f-sort">
              <option value="default">Сортировка</option>
              <option value="price-asc">Цена: дешевле</option>
              <option value="price-desc">Цена: дороже</option>
              <option value="year-desc">Год: новее</option>
            </select>
          </div>
          <div id="catalog-cars"></div>
        </div>
      </section>
    </div>

    <!-- СТРАНИЦА АВТО -->
    <div id="page-car" class="page hidden">
      <section>
        <div class="wrap">
          <button type="button" class="btn btn-dark" data-go="catalog" style="margin-bottom:16px;">← Назад в каталог</button>
          <div id="car-detail"></div>
        </div>
      </section>
    </div>

    <!-- О НАС -->
    <div id="page-about" class="page hidden">
      <section>
        <div class="wrap card">
          <h2>О LUXE AUTO 09</h2>
          <p class="muted">Автомобили, которые выбирают с уверенностью. Салон находится в Караганде по адресу: ул. Таттимбета, 709. График работы: ежедневно с 09:00 до 20:00. Instagram: @luxeauto09.</p>
        </div>
      </section>
    </div>

    <!-- УСЛУГИ -->
    <div id="page-services" class="page hidden">
      <section>
        <div class="wrap grid-2">
          <div class="card"><h3>Продажа автомобилей</h3><p class="muted">Подбор и продажа автомобилей в Караганде.</p></div>
          <div class="card"><h3>Выкуп автомобилей</h3><p class="muted">Быстрый выкуп и оценка автомобиля.</p></div>
          <div class="card"><h3>Trade-in</h3><p class="muted">Обмен вашего авто на другой автомобиль.</p></div>
          <div class="card"><h3>Автокредит</h3><p class="muted">Помощь в подборе условий кредитования.</p></div>
        </div>
      </section>
    </div>

    <!-- КОНТАКТЫ -->
    <div id="page-contacts" class="page hidden">
      <section>
        <div class="wrap grid-2">
          <div class="card">
            <h2>Контакты</h2>
            <p style="margin-top:8px;"><strong>Адрес:</strong> Казахстан, г. Караганда, ул. Таттимбета, 709</p>
            <p style="margin-top:8px;"><strong>График:</strong> Ежедневно с 09:00 до 20:00</p>
            <p style="margin-top:8px;"><strong>WhatsApp:</strong> <a id="c-wa" href="#" target="_blank" rel="noopener noreferrer" style="color:var(--gold);">+7 778 989 98 89</a></p>
            <div class="row">
              <a id="c-wa-btn" href="#" target="_blank" rel="noopener noreferrer" class="btn btn-gold">Написать в WhatsApp</a>
              <a href="https://www.instagram.com/luxeauto09/" target="_blank" rel="noopener noreferrer" class="btn btn-dark">Instagram @luxeauto09</a>
            </div>
          </div>
          <div class="card">
            <iframe title="Карта LUXE AUTO 09" src="https://www.openstreetmap.org/export/embed.html?bbox=73.0650%2C49.7850%2C73.1350%2C49.8250&amp;layer=mapnik&amp;marker=49.8047%2C73.1025"></iframe>
          </div>
        </div>
      </section>
    </div>
  </main>

  <footer>
    <div class="wrap">LUXE AUTO 09 • Караганда, ул. Таттимбета, 709 • Ежедневно 09:00–20:00</div>
  </footer>

  <a id="float-wa" href="#" target="_blank" rel="noopener noreferrer" class="btn btn-gold wa-float">WhatsApp</a>

  <div id="modal" class="modal hidden">
    <div class="card modal-card">
      <h3 id="modal-car-title">Оставить заявку</h3>
      <form id="modal-form" style="margin-top:12px;display:grid;gap:10px;">
        <input id="m-name" type="text" required placeholder="Ваше имя" />
        <textarea id="m-note" rows="3" placeholder="Комментарий"></textarea>
        <div class="row">
          <button type="submit" class="btn btn-gold">Отправить в WhatsApp</button>
          <button type="button" id="m-close" class="btn btn-dark">Закрыть</button>
        </div>
      </form>
    </div>
  </div>

  <script>
    const WA_PHONE = '77789899889';
    const IG_URL = 'https://www.instagram.com/luxeauto09/';
    // Добавляйте реальные авто сюда: { id, brand, model, year, price, mileage, engine, trans, body, desc }
    const CARS = [];
    let currentCar = null;

    const waLink = msg => `https://wa.me/${WA_PHONE}?text=${encodeURIComponent(msg)}`;
    const money = n => `${Number(n).toLocaleString('ru-RU')} ₸`;
    const carMsg = c => `Здравствуйте! Меня интересует автомобиль ${c.brand} ${c.model} ${c.year} года стоимостью ${money(c.price)}. Хотел бы узнать подробнее о покупке.`;

    function emptyBox() {
      return `<div class="card"><h3>Каталог обновляется</h3><p class="muted" style="margin:8px 0 14px;">Актуальные машины уточняйте в WhatsApp или Instagram @luxeauto09.</p><div class="row"><a href="${waLink('Здравствуйте! Подскажите актуальное наличие машин в LUXE AUTO 09.')}" target="_blank" rel="noopener noreferrer" class="btn btn-gold">WhatsApp</a><a href="${IG_URL}" target="_blank" rel="noopener noreferrer" class="btn btn-dark">Instagram</a></div></div>`;
    }

    function carCard(c) {
      return `<div class="card"><h3>${c.brand} ${c.model} (${c.year})</h3><div class="price">${money(c.price)}</div><p class="muted">${c.mileage.toLocaleString('ru-RU')} км • ${c.engine} • ${c.trans}</p><div class="row"><button type="button" class="btn btn-dark" onclick="openCar('${c.id}')">Подробнее</button><a href="${waLink(carMsg(c))}" target="_blank" rel="noopener noreferrer" class="btn btn-gold">Узнать о покупке</a></div></div>`;
    }

    function openCar(id) {
      currentCar = CARS.find(x => x.id === id);
      if (!currentCar) return;
      document.getElementById('car-detail').innerHTML = `<div class="card"><h2>${currentCar.brand} ${currentCar.model} (${currentCar.year})</h2><div class="price">${money(currentCar.price)}</div><p>Пробег: ${currentCar.mileage.toLocaleString('ru-RU')} км • Двигатель: ${currentCar.engine} • КПП: ${currentCar.trans} • Кузов: ${currentCar.body}</p><p class="muted" style="margin-top:12px;">${currentCar.desc || ''}</p><div class="row"><button type="button" class="btn btn-gold" onclick="openModal()">Оставить заявку</button><a href="${waLink(carMsg(currentCar))}" target="_blank" rel="noopener noreferrer" class="btn btn-dark">WhatsApp</a></div></div>`;
      go('car');
    }

    function renderCars() {
      document.getElementById('home-cars').innerHTML = CARS.length ? `<div class="grid-2">${CARS.slice(0,2).map(carCard).join('')}</div>` : emptyBox();
      if (!CARS.length) { document.getElementById('catalog-cars').innerHTML = emptyBox(); return; }
      const q = f('f-search').toLowerCase(), br = f('f-brand'), min = +f('f-min')||0, max = +f('f-max')||Infinity, yr = f('f-year'), bd = f('f-body'), tr = f('f-trans'), so = f('f-sort');
      let list = CARS.filter(c => (!q || `${c.brand} ${c.model}`.toLowerCase().includes(q)) && (!br || c.brand===br) && c.price>=min && c.price<=max && (!yr || String(c.year)===yr) && (!bd || c.body===bd) && (!tr || c.trans===tr));
      if (so==='price-asc') list.sort((a,b)=>a.price-b.price);
      if (so==='price-desc') list.sort((a,b)=>b.price-a.price);
      if (so==='year-desc') list.sort((a,b)=>b.year-a.year);
      document.getElementById('catalog-cars').innerHTML = list.length ? `<div class="grid-2">${list.map(carCard).join('')}</div>` : '<div class="card"><p class="muted">Машин по этим фильтрам нет.</p></div>';
    }

    function f(id) { return document.getElementById(id).value.trim(); }
    function fillSelect(id, vals) {
      const el = document.getElementById(id);
      const first = el.options[0].outerHTML;
      el.innerHTML = first + [...new Set(vals)].map(v => `<option value="${v}">${v}</option>`).join('');
    }
    function openModal() {
      document.getElementById('modal-car-title').textContent = currentCar ? `${currentCar.brand} ${currentCar.model}` : 'Оставить заявку';
      document.getElementById('modal').classList.remove('hidden');
    }
    function go(page) {
      document.querySelectorAll('.page').forEach(p => p.classList.toggle('hidden', p.id !== `page-${page}`));
      document.querySelectorAll('nav button').forEach(b => b.classList.toggle('active', b.dataset.go === page));
      window.scrollTo(0,0);
    }

    const baseWa = waLink('Здравствуйте! Обращаюсь в автосалон LUXE AUTO 09 в Караганде.');
    ['top-wa','hero-wa','c-wa','c-wa-btn','float-wa'].forEach(id => document.getElementById(id).href = baseWa);
    document.querySelectorAll('[data-go]').forEach(el => el.addEventListener('click', () => go(el.dataset.go)));
    document.querySelectorAll('[data-msg]').forEach(el => el.addEventListener('click', e => { e.preventDefault(); window.open(waLink(el.dataset.msg), '_blank', 'noopener,noreferrer'); }));
    ['f-search','f-min','f-max'].forEach(id => document.getElementById(id).addEventListener('input', renderCars));
    ['f-brand','f-year','f-body','f-trans','f-sort'].forEach(id => document.getElementById(id).addEventListener('change', renderCars));
    document.getElementById('m-close').addEventListener('click', () => document.getElementById('modal').classList.add('hidden'));
    document.getElementById('modal-form').addEventListener('submit', e => {
      e.preventDefault();
      const name = document.getElementById('m-name').value.trim(), note = document.getElementById('m-note').value.trim();
      const msg = `${currentCar ? carMsg(currentCar) : 'Здравствуйте! Заявка в LUXE AUTO 09.'} Имя: ${name}.${note ? ' Комментарий: ' + note : ''}`;
      document.getElementById('modal').classList.add('hidden');
      e.target.reset();
      window.open(waLink(msg), '_blank', 'noopener,noreferrer');
    });

    fillSelect('f-brand', CARS.map(c=>c.brand));
    fillSelect('f-year', CARS.map(c=>c.year));
    fillSelect('f-body', CARS.map(c=>c.body));
    fillSelect('f-trans', CARS.map(c=>c.trans));
    renderCars();
  </script>
</body>
</html>
