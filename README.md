**Zadanie 3.**

Aplikację udało się poprawnie uruchomić z użyciem serwisu Render. Endpint /predict również działa poprawnie 

![](zad3v1.png)
![](zad3v2.png)

**Zadanie 4.**

Wdrożenie aplikacji w modelu serverless, jest wygodne, bo nie trzeba samodzielnie konfigurować całego serwera. Aplikację można szybko opublikować, łatwo połączyć z repozytorium i uruchomić. Jest to duża zaleta, szczególnie przy prostych projektach. Wadą takiego rozwiązania jest mniejsza kontrola nad środowiskiem i zależność od platformy. 
Wdrożenie na własnym serwerze daje większą kontrolę nad konfiguracją i całym środowiskiem, ale wymaga więcej pracy. Trzeba samodzielnie zadbać o instalację, bezpieczeństwo, aktualizacje i utrzymanie aplikacji. Jest to bardziej elastyczne rozwiązanie, ale też trudniejsze i bardziej czasochłonne. 

**Zadanie 5.**

W aplikacji dodałam obsługę zmiennej środowiskowej MODEL_VERSION. Następnie w panelu Render zdefiniowałam wartość tej zmiennej jako v1.  Endpoint /info zwrócił zdefiniowana wartość, co potwierdza poprawne działanie zmiennej.

![](zad5v1.png)
![](zad5v2.png)