from ultralytics import YOLO
import os

# Создаем структуру папок
os.makedirs('C:\\Raspoz\\Pig_obooch\\train\\images', exist_ok=True)
os.makedirs('C:\\Raspoz\\Pig_obooch\\train\\labels', exist_ok=True)
os.makedirs('C:\\Raspoz\\Pig_obooch\\valid\\images', exist_ok=True)
os.makedirs('C:\\Raspoz\\Pig_obooch\\valid\\labels', exist_ok=True)

# СОЗДАЕМ ФАЙЛ data.yaml (этого не было в вашем коде)
with open('C:\\Raspoz\\Pig_obooch\\data.yaml', 'w') as f:
    f.write('''path: C:\\Raspoz\\Pig_obooch
train: train/images
val: valid/images

nc: 1
names: ['Pig']
''')

# Загружаем модель
model = YOLO('C:\\Raspoz\\Bolotnik\\Bolotnik.pt')

# Обучаем
model.train(
    data='C:\\Raspoz\\Pig_obooch\\data.yaml',
    epochs=75,
    imgsz=640
)

model.save('C:\\Raspoz\\Bolotnik\\Bolotnik.pt')