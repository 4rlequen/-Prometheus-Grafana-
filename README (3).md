# Monitoring Lab: Prometheus и Grafana

Учебный стенд: Python + Prometheus + Grafana. Ровно три сервиса Compose.
Источник данных и дашборд из шести панелей настраиваются автоматически.

## Запуск
Установите и запустите Docker с поддержкой Docker Compose (например, Docker Desktop).
Откройте терминал в каталоге проекта:

```sh
docker --version
docker compose version
docker compose config
docker compose up -d --build
docker compose ps
```

Откройте в браузере:
- Метрики: http://localhost:8000/metrics
- Prometheus: http://localhost:9090
- Targets: http://localhost:9090/targets
- Grafana: http://localhost:3000 — admin / admin (только локальный стенд).
- Дашборд: http://localhost:3000/d/monitoring-lab

Подождите 1–5 минут для накопления данных. В Grafana откройте Dashboards → Labs → Monitoring Lab.
Источник Prometheus уже создан; для скриншота откройте Connections → Data sources → Prometheus → Save & test.
Порты опубликованы только на 127.0.0.1. Не публикуйте стенд в интернете с учебным паролем.

## Самостоятельное задание: сравнение до/после
В готовом app.py диапазон нагрузки изменён с 5–95% на 40–99%.
Чтобы реально провести эксперимент:
1. Временно замените `random.uniform(40.0, 99.0)` на `random.uniform(5.0, 95.0)`.
2. Выполните `docker compose up -d --build app`, подождите 2 минуты, сохраните скриншот.
3. Верните `random.uniform(40.0, 99.0)` и повторите команду.
4. Подождите 2 минуты и сохраните графики/значения после изменения.

Для истории нагрузки можно временно сменить тип панели на Time series или выполнить запрос
`lab_load_percent` в графическом режиме Prometheus.
Дополнительная шестая панель показывает среднюю длительность операции.

## Диагностика
```sh
docker compose logs --tail=100 app prometheus grafana
```
Если занят порт — остановите конфликтующий процесс или поменяйте только левую часть проброса порта.
Статус контейнера Running не равен готовности приложения; проверьте Targets и метрики.
Если Grafana была запущена раньше с другим паролем, пароль хранится в её томе.
Не удаляйте тома до сохранения материалов отчёта.

## Завершение
```sh
docker compose down
```
`docker compose down -v` дополнительно удаляет данные Prometheus и Grafana.

## Сдача и GitHub
Заполните REPORT.md своими данными и реальными результатами. Добавьте скриншоты в screenshots/.
В новом пустом репозитории GitHub можно выбрать Add file → Upload files и загрузить
распакованные файлы, сохраняя каталоги. Сам ZIP загружать вместо исходников не нужно.

Из терминала при установленном Git:
```sh
git init
git add .
git commit -m "Add monitoring lab with Prometheus and Grafana"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```
Замените YOUR_USERNAME и YOUR_REPOSITORY. Создайте удалённый репозиторий пустым.

## Проверки и ограничения
Архив содержит подготовленные конфигурации, но Docker-стенд автором архива не запускался.
Успешный запуск и реальные значения необходимо проверить на вашем компьютере.
REPORT.md — заготовка отчёта без вымышленных результатов и скриншотов.
