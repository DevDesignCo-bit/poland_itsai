from pathlib import Path
from html import escape as esc

site=Path(__file__).resolve().parent
news=site/'news';news.mkdir(exist_ok=True)
photos={
 'city':'https://images.unsplash.com/photo-1657644026503-b5f5dc28f78b?auto=format&fit=crop&w=1200&q=85',
 'desk':'https://images.unsplash.com/photo-1497366811353-6870744d04b2?auto=format&fit=crop&w=1100&q=85',
 'work':'https://images.unsplash.com/photo-1519389950473-47ba0277781c?auto=format&fit=crop&w=1100&q=85',
 'forest':'https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1100&q=85',
 'culture':'https://images.unsplash.com/photo-1513364776144-60967b0f800f?auto=format&fit=crop&w=1100&q=85',
 'laptop':'https://images.unsplash.com/photo-1486312338219-ce68d2c6f44d?auto=format&fit=crop&w=1100&q=85'
}
articles=[
 {'slug':'miasto','category':'polska','label':'Polska / Miasto','image':'city','title':'Miasto z innej perspektywy. Warszawa poza utartym szlakiem','description':'Zamiast kolejnej listy miejsc do odhaczenia — uważne spojrzenie na ulice, architekturę i codzienne życie stolicy.','time':'4 min czytania','body':[
 ('Zwolnij, żeby zobaczyć więcej','Spacer po mieście nie musi mieć rozpisanego planu. Czasem wystarczy wybrać inną ulicę, wysiąść przystanek wcześniej i przyjrzeć się detalom, które zwykle mijamy w pośpiechu. Odbicie w szybie, rytm fasad czy światło na torach potrafią zmienić zwykłą trasę w małą fotograficzną opowieść.'),
 ('Codzienność też jest tematem','Najciekawsze kadry nie zawsze powstają przy rozpoznawalnym zabytku. Przystanek, osiedlowy skwer albo sąsiedzka księgarnia pokazują, jak naprawdę żyje okolica. Warto zostawić telefon w kieszeni na kilka minut, a dopiero potem zdecydować, co chcemy zapamiętać.'),
 ('Własna mapa miasta','Zapisz trzy rzeczy, które zwróciły Twoją uwagę: miejsce, kolor i dźwięk. To prosty początek osobistego przewodnika. Nie chodzi o liczbę odwiedzonych punktów, ale o własny sposób patrzenia na przestrzeń.') ]},
 {'slug':'pomysl','category':'technologia','label':'Technologia','image':'work','title':'Od pomysłu do prezentacji. Jak uporządkować cyfrową pracę','description':'Dobry materiał zaczyna się przed otwarciem edytora. Przyglądamy się prostemu procesowi pracy z treścią.','time':'3 min czytania','body':[
 ('Najpierw jedno zdanie','Zanim wybierzesz motyw slajdów, zapisz w jednym zdaniu, co ma zapamiętać odbiorca. Ta decyzja ułatwia wybór przykładów, usuwa zbędne dygresje i pozwala uporządkować cały materiał wokół jednej myśli.'),
 ('Nadaj treści strukturę','Podziel pomysł na trzy części: punkt wyjścia, rozwinięcie i wniosek. Do każdej dodaj najważniejszy przykład. Narzędzia cyfrowe mogą pomóc w przygotowaniu szkicu, ale decyzja o tym, co naprawdę jest ważne, pozostaje po stronie autora.'),
 ('Przeczytaj przed wysłaniem','Zostaw czas na redakcję. Sprawdź nazwy, liczby, źródła i czytelność zdań. Dobrze przygotowana prezentacja nie musi być długa — powinna prowadzić odbiorcę od pytania do zrozumiałej odpowiedzi.') ]},
 {'slug':'biurko','category':'lifestyle','label':'Lifestyle','image':'desk','title':'Mniej rzeczy, więcej miejsca. Biurko, przy którym chce się pracować','description':'Światło, porządek i kilka świadomych wyborów. Mała zmiana przestrzeni może ułatwić rozpoczęcie dnia.','time':'3 min czytania','body':[
 ('Zacznij od pustego blatu','Zdejmij z biurka wszystko i odłóż tylko rzeczy, z których korzystasz przy konkretnym zadaniu. Reszta może trafić do szuflady albo na półkę. Nie trzeba kupować nowych organizerów, żeby odzyskać miejsce.'),
 ('Pod ręką, a nie na widoku','Notatnik i długopis warto mieć blisko. Dokumenty, których dziś nie potrzebujesz, nie muszą zajmować centralnego miejsca. Własny system powinien być prosty do utrzymania również wtedy, gdy dzień staje się intensywny.'),
 ('Zostaw miejsce na przerwę','Wygodna przestrzeń nie jest katalogową fotografią. Powinna pasować do sposobu, w jaki pracujesz, i zostawiać trochę swobody na zmianę planu. Roślina, ulubiony kubek czy niewielka lampka mogą nadać jej osobisty charakter.') ]},
 {'slug':'zielony-weekend','category':'polska','label':'Polska / Czas wolny','image':'forest','title':'Zielony weekend zaczyna się blisko domu','description':'Czasem najlepszy pomysł na wolne popołudnie znajduje się zaledwie kilka ulic dalej.','time':'2 min czytania','body':[
 ('Nie każdy wyjazd wymaga walizki','Park, ścieżka wzdłuż rzeki albo osiedlowy ogród mogą stać się miejscem krótkiej zmiany otoczenia. Wystarczy znaleźć odcinek trasy, którego jeszcze dobrze nie znasz.'),
 ('Zaplanuj mniej','Wybierz jeden cel zamiast długiej listy atrakcji. Sprawdź pogodę, zabierz to, czego potrzebujesz, i zostaw czas na spontaniczne zatrzymanie. Wolne popołudnie nie musi być kolejnym zadaniem do wykonania.'),
 ('Zapisz swoją trasę','Po powrocie zaznacz miejsce, do którego chcesz wrócić. Tak powstaje prywatna mapa krótkich wypraw — przydatna szczególnie wtedy, gdy kolejny weekend pojawia się szybciej, niż się spodziewasz.') ]},
 {'slug':'kultura','category':'kultura','label':'Kultura','image':'culture','title':'Kolor ma znaczenie. Twórczy czas bez wielkich przygotowań','description':'Szkicownik, kilka barw i własny temat. Kreatywność nie potrzebuje skomplikowanej oprawy.','time':'3 min czytania','body':[
 ('Wybierz mały format','Kartka, fragment zdjęcia lub krótki akapit to wystarczający początek. Mała forma pozwala skupić się na jednym pomyśle i zobaczyć efekt bez rozbudowanego planu.'),
 ('Ograniczenie może pomóc','Wybierz trzy kolory albo jeden temat i potraktuj go jako ramę. Zamiast szukać idealnego zestawu narzędzi, sprawdź, co można zrobić z tym, co już masz pod ręką.'),
 ('Zachowaj pierwszą wersję','Nie wszystko trzeba od razu poprawiać. Pierwszy szkic pokazuje kierunek myślenia i może przydać się przy następnym projekcie. Twórczy notes to miejsce na próby, a nie tylko na gotowe prace.') ]},
 {'slug':'cyfrowy-porzadek','category':'technologia','label':'Technologia / Poradnik','image':'laptop','title':'Cyfrowy porządek: co zrobić z dziesiątkami otwartych kart','description':'Kilka zasad, które pomagają oddzielić rzeczy ważne teraz od tych, do których można wrócić później.','time':'2 min czytania','body':[
 ('Jedno zadanie, jedno okno','Rozdzielenie zadań na osobne okna ułatwia odnalezienie potrzebnego materiału. Nazwij foldery i zakładki tak, by ich sens był jasny również za tydzień.'),
 ('Zapisz zamiast trzymać otwarte','Artykuł do przeczytania później nie musi stale zajmować miejsca wśród kart. Warto stworzyć krótką listę materiałów i co jakiś czas usuwać z niej te, które przestały być potrzebne.'),
 ('Zamknij dzień krótką notatką','Zapisz, na czym skończyła się praca i od czego chcesz zacząć następnym razem. Taka notatka bywa bardziej przydatna niż zachowanie całego ekranu w niezmienionym stanie.') ]}
]
sections=[('all','Wszystkie'),('polska','Polska'),('technologia','Technologia'),('kultura','Kultura'),('lifestyle','Lifestyle')]
def head(title):return f'''<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{esc(title)} | Radar Dnia</title><link rel="stylesheet" href="../news.css"><script src="../news.js" defer></script></head>'''
def logo():return '<a class="news-logo" href="../index.html">RADAR<b>DNIA</b></a>'
def header():return f'''<header><div class="utility"><time datetime="2026-11-30">Poniedziałek, 30 listopada 2026</time><span>Wydanie pokazowe</span></div><div class="masthead"><div>{logo()}<p class="brand-note">BLISKO SPRAW, KTÓRE MAJĄ ZNACZENIE</p></div><button class="search-toggle" type="button" data-search-toggle aria-label="Szukaj w portalu" aria-expanded="false" aria-controls="news-search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="m15.5 15.5 5 5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg></button></div><nav class="news-nav" aria-label="Działy portalu">{''.join(f'<a href="../index.html?section={key}" data-section="{key}">{label}</a>' for key,label in sections)}</nav><div class="search-panel" id="news-search" hidden><form action="../index.html" method="get"><label for="search-query" hidden>Szukaj artykułów</label><input type="search" id="search-query" name="q" placeholder="Czego szukasz?" aria-label="Szukaj artykułów"><button type="submit">Szukaj</button></form></div></header>'''
def footer():return f'''<footer class="news-footer"><div class="news-footer-top">{logo()}<nav aria-label="Informacje o portalu"><a href="about.html">O redakcji</a><a href="about.html#zasady">Zasady serwisu</a><a href="about.html#prywatnosc">Prywatność</a></nav></div><p>Radar Dnia — autorska makieta polskiego portalu do prezentacji reklamy. Materiały redakcyjne są poglądowe. Zdjęcia: <a href="https://unsplash.com/">Unsplash</a>. Reklama ItsAI prowadzi do odrębnej oferty subskrypcyjnej.</p></footer>'''
def ad(mobile=False):
 if mobile:return '''<aside class="mobile-ad" aria-label="Reklama ItsAI"><p class="ad-caption">Reklama</p><a href="../landing.html" aria-label="ItsAI – twórca treści AI. Subskrypcja 18,44 zł co 7 dni. Zobacz ofertę"><img src="../assets/banner-square.png" width="300" height="300" alt="ItsAI: twórca treści AI – Utwórz. 18,44 zł za tydzień" loading="lazy"></a></aside>'''
 return '''<aside class="ad-column" aria-label="Reklama i polecane artykuły"><div class="ad-frame"><p class="ad-caption">Reklama</p><a class="tall-banner" href="../landing.html" aria-label="ItsAI – twórca treści AI. Subskrypcja 18,44 zł co 7 dni. Zobacz ofertę"><img src="../assets/banner-tall.png" width="120" height="600" alt="ItsAI: twórca treści AI – Utwórz. 18,44 zł za tydzień"></a></div><section class="most-read"><h2>Warto przeczytać</h2><ol>'''+''.join(f'<li><a href="{a["slug"]}.html">{esc(a["title"])}</a></li>' for a in articles[1:4])+'''</ol></section></aside>'''
def card(a,i):return f'''<article class="story{' lead' if i==0 else ''}" data-story data-category="{a['category']}"><a class="story-media" href="{a['slug']}.html"><img class="story-image" src="{photos[a['image']]}" width="1000" height="600" alt="{'Warszawski tramwaj i architektura miasta' if a['image']=='city' else 'Fotografia ilustracyjna do artykułu'}" {'fetchpriority="high"' if i==0 else 'loading="lazy"'}></a><p class="category">{a['label']}</p><a href="{a['slug']}.html"><h2>{esc(a['title'])}</h2></a><p class="story-description">{esc(a['description'])}</p><p class="story-meta">Redakcja Radaru Dnia &nbsp;·&nbsp; {a['time']}</p></article>'''
cards=''
for i,a in enumerate(articles):
 cards+=card(a,i)
 if i==2:cards+=ad(True)
html=head('Miasto, technologia, kultura')+f'<body><div class="news-shell">{header()}<h1 class="section-heading" data-results-heading>Wybrane dla Ciebie</h1><div class="news-layout"><main class="stories">{cards}<p class="no-results" data-empty role="status" hidden>Nie znaleziono artykułów. Spróbuj innego hasła.</p></main>{ad()}</div>{footer()}</div></body></html>'
(news/'index.html').write_text(html,encoding='utf-8')
for a in articles:
 paragraphs=''
 for i,(h,p) in enumerate(a['body']):
  paragraphs+=f'<h2>{esc(h)}</h2><p>{esc(p)}</p>'
  if i==0:paragraphs+=ad(True)
 html=head(a['title'])+f'''<body><div class="news-shell">{header()}<div class="article-layout"><main><header class="article-head"><p class="category">{a['label']}</p><h1>{esc(a['title'])}</h1><p class="article-lead">{esc(a['description'])}</p><p class="story-meta">Redakcja Radaru Dnia · {a['time']} · Materiał poglądowy</p></header><img class="article-photo" src="{photos[a['image']]}" width="1000" height="600" alt="Fotografia ilustracyjna do artykułu"><p class="photo-credit">Fotografia ilustracyjna / Unsplash</p><article class="article-body">{paragraphs}<a class="article-back" href="../index.html">← Wróć do wszystkich artykułów</a></article></main>{ad()}</div>{footer()}</div></body></html>'''
 (news/(a['slug']+'.html')).write_text(html,encoding='utf-8')
about='''<h1>O Radarze Dnia</h1><p>Radar Dnia to autorska makieta polskiego portalu informacyjno-magazynowego. Powstała, aby pokazać reklamę ItsAI w naturalnym otoczeniu redakcyjnym: na stronie głównej i przy artykułach.</p><p>Nazwa i redakcja są fikcyjne. Teksty są materiałami poglądowymi, nie depeszami o aktualnych wydarzeniach. Portal nie podszywa się pod istniejącą redakcję.</p><h2 id="zasady">Zasady serwisu</h2><p>Reklamy oznaczono jako „Reklama”. Kliknięcie kreacji ItsAI otwiera odrębną stronę oferty z ceną, wymaganymi zgodami i dokumentami. Samo czytanie artykułu lub kliknięcie reklamy nie jest potwierdzeniem zakupu.</p><h2 id="prywatnosc">Prywatność</h2><p>Wyszukiwanie i filtrowanie działają w przeglądarce. Portal nie zawiera formularza zapisu na newsletter ani narzędzi analitycznych. Zdjęcia redakcyjne są ładowane z serwisu Unsplash; połączenie z tym serwisem może ujawniać jego operatorowi dane techniczne, takie jak adres IP. Zdjęcia mają charakter ilustracyjny.</p><p><a href="../privacy.html">Informacje o danych w usłudze ItsAI</a></p>'''
(news/'about.html').write_text(head('O redakcji')+f'<body><div class="news-shell">{header()}<main class="about">{about}</main>{footer()}</div></body></html>',encoding='utf-8')
print('Built Radar Dnia: news homepage, six articles, search/categories and responsive ad placements.')

# Root news homepage. Keep news/index.html as a working compatibility copy.
home=(news/'index.html').read_text(encoding='utf-8')
home=home.replace('href="../news.css"','href="news.css"').replace('src="../news.js"','src="news.js"')
home=home.replace('href="../index.html','href="index.html').replace('action="../index.html','action="index.html')
home=home.replace('href="../landing.html"','href="landing.html"').replace('src="../assets/','src="assets/')
for a in articles:
 home=home.replace('href="'+a['slug']+'.html"','href="news/'+a['slug']+'.html"')
home=home.replace('href="about.html','href="news/about.html')
(site/'index.html').write_text(home,encoding='utf-8')
print('News is the root index; banners lead to landing.html, then PIN and ItsAI.')
