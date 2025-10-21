# check_gpu.py
import torch

print(f"PyTorch version: {torch.__version__}")

# 1. Доступна ли CUDA?
if torch.cuda.is_available():
    print("✅ CUDA доступна!")

    # 2. Сколько GPU?
    print(f"📊 Найдено GPU: {torch.cuda.device_count()}")

    # 3. Какая видеокарта текущая?
    print(f"🎮 Текущая видеокарта: {torch.cuda.get_device_name(0)}")

    # 4. Проверим, можем ли мы создать тензор на GPU
    try:
        x = torch.rand(3, 3).to("cuda")
        print("✅ Успешно создан тензор на GPU!")
        print("   Его тип устройства:", x.device)
    except Exception as e:
        print(f"❌ Ошибка при создании тензора на GPU: {e}")
else:
    print("❌ CUDA НЕ доступна. PyTorch будет использовать CPU.")
    print("   Возможные причины:")
    print("   - Не установлены драйверы NVIDIA")
    print("   - Установлена CPU-версия PyTorch")
    print("   - Проблемы с совместимостью CUDA Toolkit")
