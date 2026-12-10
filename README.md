# 🛠️ Installation

Follow these steps to set up the project locally:

1. Clone the Repository

    - git clone https://github.com/shabnamadil/PolarisAcademyTechnicalTask.git

2. Create a Virtual Environment (Recommended)

    - python3 -m venv venv <br>
    - .\venv\Scripts\activate(Windows) <br>
    - source venv/bin/activate(MacOs, Ubuntu)
    - pip install -r requirements.txt

3. Make migrations

    - cd src
    - python3 manage.py makemigrations
    - python3 manage.py migrate
    - python3 manage.py runserver


## Endpoints

### Create an event
`POST /events`

```json
{
  "name": "Python Conference",
  "event_date": "2027-02-15",
  "capacity": 100
}
```
Returns `201 Created`.

### Register for an event
`POST /events/{id}/registrations`

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```
Returns `201 Created`. Email is normalized to lowercase. Duplicate email registrations for the same event and registrations after capacity is reached return `409 Conflict`. Unknown event IDs return `404 Not Found`.

### Get event details
`GET /events/{id}`

Example response:
```json
{
  "id": 1,
  "name": "Python Conference",
  "event_date": "2027-02-15",
  "capacity": 100,
  "registrations_count": 1,
  "remaining_capacity": 99
}
```

## HTTP status codes
- `201 Created` — event or registration created.
- `200 OK` — event details returned.
- `400 Bad Request` — missing/invalid fields or invalid values.
- `404 Not Found` — event does not exist.
- `409 Conflict` — event is full or the email is already registered for that event.

# Questions

1. İki nəfər tədbirin son boş yerinə eyni anda qeydiyyatdan keçməyə çalışarsa, nə baş verər?

Kodda transaction.atomic() və select_for_update() istifadə etmişəm. PostgreSQL-də ilk sorğu tədbir sətrini kilidləyir, ikinci sorğu isə gözləyir. Birinci istifadəçi qeydiyyatdan keçdikdən sonra ikinci sorğu yenilənmiş iştirakçı sayını yoxlayır və yer qalmadığı üçün 409 Conflict xətası qaytarır. Beləliklə, tədbirin tutumunun aşılmasının qarşısı alınır.

2. 100 000 nəfər bir dəqiqə ərzində qeydiyyatdan keçməyə çalışarsa, ilk hansı problem yarana bilər və necə həll edərdiniz?

İlk növbədə database yüklənməsi, eyni tədbir üçün lock contention və connection limit problemləri yarana bilər. Çünki saniyədə təxminən 1667 sorğu database-ə ciddi yük yaradacaq. Bunun üçün bir neçə Django serveri ilə horizontal scaling, Load Balancer, Redis və RabbitMQ tətbiq edərdim. Həmçinin PostgreSQL sorğularını optimallaşdırar və connection pooling istifadə edərdim. Məqsəd yüksək trafik zamanı belə qeydiyyatların düzgün aparılmasını və tədbir tutumunun aşılmamasını təmin etməkdir.