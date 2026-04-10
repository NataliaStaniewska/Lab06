
## Instrukcja uruchomienia apliakcji


### Uruchomienie aplikacji lokalnie
Wymagania:\
Python 3.9 lub nowszy
pip

Kroki
1. Przejdź do katalogu projektu.
2. Utwórz i aktywuj środowisko wirtualne.
3. Zainstaluj wymagane biblioteki:
pip install -r requirements.txt
4. Uruchom aplikację:
uvicorn app:app --host 0.0.0.0 --port 8000


### Uruchomienie aplikacji za pomocą Dockera
Wymagania:\
Docker Desktop lub Docker Engine


Kroki\
1.Zbuduj obraz Dockera:\
docker build -t fastapi-ml-app .\
2.Uruchom kontener:\
docker run -p 8000:8000 fastapi-ml-app


### Uruchomienie aplikacji za pomocą Docker Compose
Wymagania:\
Docker\
Docker Compose

Kroki\
1.Uruchom usługi z pliku docker-compose.yml:
docker compose up --build



### Konfiguracja aplikacji
Obecna wersja aplikacji nie wymaga podawania dodatkowych parametrów konfiguracyjnych, ponieważ:
dane treningowe są zapisane bezpośrednio w kodzie,
model trenowany jest automatycznie przy starcie aplikacji.

Aplikację można konfigurować przy użyciu:
zmiennych środowiskowych,\
parametrów przekazywanych przy uruchomieniu kontenera,\
plików konfiguracyjnych.

### Test działania aplikacji
Przykładowe wywołanie endpointu /predict przy użyciu curl:\
curl -X POST "http://localhost:8000/predict" \
-H "Content-Type: application/json" \
-d '{"x": 7}'

Przykładowa odpowiedź:\
{
  "x": 7.0,
  "prediction": 14.000000000000002
}
### Wymagane zasoby
1. Python 3.9+ lub środowisko Docker
2. plik requirements.txt
3. wolny port 8000

W przypadku uruchamiania przez Docker Compose wymagany jest również drugi serwis zdefiniowany w pliku docker-compose.yml.

------------------------------------------------------

Podczas Laboratorium udało mi się poprawnie uruchomić aplikację i przetestować jej działanie.

![](screen.png)