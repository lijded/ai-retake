import random
import csv

positive_templates = [
    "Отличный товар, {detail}",
    "Очень доволен покупкой, {detail}",
    "Качество на высоте, {detail}",
    "Лучший товар в своей категории, {detail}",
    "Рад, что купил, {detail}",
    "Советую всем, {detail}",
    "Очень понравилось, {detail}",
    "Работает идеально, {detail}",
    "Просто супер, {detail}",
    "Покупкой доволен на 100%, {detail}"
]

negative_templates = [
    "Ужасный товар, {detail}",
    "Очень разочарован, {detail}",
    "Не рекомендую, {detail}",
    "Зря потратил деньги, {detail}",
    "Качество отвратительное, {detail}",
    "Товар сломался, {detail}",
    "Полный провал, {detail}",
    "Деньги на ветер, {detail}",
    "Худшее, что я покупал, {detail}",
    "Больше никогда не куплю, {detail}"
]

neutral_templates = [
    "Обычный товар, {detail}",
    "В целом нормально, {detail}",
    "Среднее качество, {detail}",
    "Ничего особенного, {detail}",
    "Товар как товар, {detail}",
    "Можно пользоваться, {detail}",
    "Нормально за свою цену, {detail}",
    "Неплохо, {detail}",
    "Без особых плюсов и минусов, {detail}",
    "Сойдёт, {detail}"
]

details = [
    "но ожидал большего",
    "ничего сверхъестественного",
    "пока работает стабильно",
    "посмотрим как будет дальше",
    "на первый взгляд нормально",
    "пока всё устраивает",
    "надеюсь прослужит долго",
    "есть мелкие минусы",
    "могло быть лучше",
    "пользуюсь уже неделю"
]

def generate(label, templates, count):
    rows = []
    for _ in range(count):
        template = random.choice(templates)
        detail = random.choice(details)
        text = template.format(detail=detail)
        rows.append([text, label])
    return rows

positive = generate("positive", positive_templates, 700)
negative = generate("negative", negative_templates, 700)
neutral = generate("neutral", neutral_templates, 600)

all_reviews = positive + negative + neutral
random.shuffle(all_reviews)

with open("reviews.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["text", "label"])
    writer.writerows(all_reviews)

print("Файл reviews.csv создан. Количество строк:", len(all_reviews))
